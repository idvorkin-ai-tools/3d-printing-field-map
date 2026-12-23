# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["networkx", "numpy", "open3d", "pillow", "scipy", "trimesh"]
# ///
"""Shared parts of the print-figure tools: the config, mesh loading, pictures and the distance grid.

Every coordinate is in millimetres on the figure as it stands on the bed: Z up, front facing -Y, centred on
x = y = 0, feet of the base at z = 0.
"""

import itertools
import os
import time
import tomllib
from dataclasses import dataclass, field, fields
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
import open3d as o3d
import scipy.ndimage as ndi
import trimesh
from PIL import Image, ImageDraw

Array = npt.NDArray[Any]
Point = list[float]
Box = tuple[Point, Point]
Slices = tuple[slice, slice, slice]

VOXEL = 0.15  # mm; coarser than this blurs knitted stitches
THREADS = int(os.environ.get("OMP_NUM_THREADS", "4"))
START = time.time()


def tick(what: str) -> None:
    print(f"[{time.time() - START:.0f}s] {what}", flush=True)


# ---------------------------------------------------------------- config


@dataclass
class Tube:
    """A hidden bar through `points`, to stiffen something thin."""

    points: list[Point]
    radius: float


@dataclass
class Gap:
    """Inside the box, fill space narrower than `max` between two solids, measured along `axis`."""

    axis: str
    low: Point
    high: Point
    max: float


@dataclass
class Rims:
    """Thicken round glasses rims and wall them to the face. Each lens is a rough [x, z, radius]."""

    lenses: list[Point]
    tube: float = 1.1  # radius of the new rim
    depth: float = 1.15  # its centre, this far behind the front of the old rim
    wall: float = 0.75  # half the thickness of the wall behind it
    # The wall is full below this height on the rim and gone above that one (-1 bottom, 0 middle, 1 top).
    wall_full: float = -0.65
    wall_none: float = -0.1


@dataclass
class Strap:
    """A band round the back of the head to remove, copying stitches from just above and below it."""

    z: Point  # the band lies between these heights, all the way round
    centre_y: float  # y of the middle of the head at that height; x is 0
    fade: Point  # degrees from straight back where the band starts and finishes coming back as a temple
    radius: float = 26.0  # rough head radius there


@dataclass
class Config:
    source: str  # the .glb, in the figure's folder
    name: str  # output name, without .stl or .3mf
    ground: Point  # carry the outline at the 2nd height down to the 1st, joining feet to base
    y_up: bool = True
    height: float = 100.0
    bottom_cut: float = 0.45  # trims the rounded bottom edge
    base_side: float = 2.2  # a height where the side of the base plate is straight
    min_wall: float = 1.2
    faces: int = 900_000
    render: Point = field(
        default_factory=lambda: [-112.0, 65.0]
    )  # camera angles; -90 is the front
    keep: list[Box] = field(default_factory=list)  # never thicken in here
    tubes: list[Tube] = field(default_factory=list)
    gaps: list[Gap] = field(default_factory=list)
    rims: Rims | None = None
    strap: Strap | None = None


@dataclass
class Figure:
    folder: Path
    config: Config

    @property
    def work(self) -> Path:
        path = self.folder / "work"
        path.mkdir(exist_ok=True)
        return path

    def output(self, suffix: str) -> Path:
        return self.folder / f"{self.config.name}{suffix}"


def load_figure(folder: Path, config: str = "figure.toml") -> Figure:
    raw = tomllib.loads((folder / config).read_text())
    unknown = raw.keys() - {f.name for f in fields(Config)}
    if unknown:
        raise SystemExit(f"{config}: unknown settings {sorted(unknown)}")
    raw["tubes"] = [Tube(**t) for t in raw.get("tubes", [])]
    raw["gaps"] = [Gap(**g) for g in raw.get("gaps", [])]
    raw["keep"] = [(low, high) for low, high in raw.get("keep", [])]
    if "rims" in raw:
        raw["rims"] = Rims(**raw["rims"])
    if "strap" in raw:
        raw["strap"] = Strap(**raw["strap"])
    return Figure(folder, Config(**raw))


# ---------------------------------------------------------------- meshes


def load_mesh(path: Path) -> trimesh.Trimesh:
    loaded: Any = trimesh.load(path, force="mesh")
    mesh = trimesh.Trimesh(loaded.vertices, loaded.faces)
    mesh.merge_vertices(merge_tex=True, merge_norm=True)
    return mesh


def largest_body(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    return max(mesh.split(only_watertight=False), key=lambda body: len(body.faces))


def stand_up(mesh: trimesh.Trimesh, height: float) -> None:
    """Scale to `height`, centre in x and y, bottom at z = 0."""
    mesh.apply_scale(height / mesh.extents[2])
    low, high = mesh.bounds
    mesh.apply_translation([-(low[0] + high[0]) / 2, -(low[1] + high[1]) / 2, -low[2]])


def upright(path: Path, y_up: bool, height: float) -> trimesh.Trimesh:
    mesh = load_mesh(path)
    if y_up:
        mesh.apply_transform(
            trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0])
        )
    mesh = largest_body(mesh)
    stand_up(mesh, height)
    return mesh


def source_mesh(figure: Figure) -> trimesh.Trimesh:
    c = figure.config
    return upright(figure.folder / c.source, c.y_up, c.height)


def tensor(values: Array, kind: type[np.generic] = np.float32) -> Any:
    core: Any = o3d.core
    return core.Tensor(np.asarray(values, kind))


class Rays:
    """Ray casts and distances against one mesh."""

    def __init__(self, mesh: trimesh.Trimesh) -> None:
        self._scene: Any = o3d.t.geometry.RaycastingScene(nthreads=THREADS)
        self._scene.add_triangles(
            tensor(mesh.vertices),
            tensor(mesh.faces, np.uint32),
        )

    @staticmethod
    def _rays(origins: Array, directions: Array) -> Any:
        both = np.concatenate(
            [origins, np.broadcast_to(directions, origins.shape)], axis=-1
        )
        return tensor(both)

    def cast(self, origins: Array, directions: Array) -> tuple[Array, Array]:
        """Distance to the first hit (inf for a miss) and the surface normal there."""
        hit = self._scene.cast_rays(self._rays(origins, directions))
        return hit["t_hit"].numpy(), hit["primitive_normals"].numpy()

    def crossings(self, origins: Array, directions: Array) -> list[Array]:
        """Every distance at which each ray crosses the surface, nearest first."""
        hit = self._scene.list_intersections(self._rays(origins, directions))
        splits, t = hit["ray_splits"].numpy(), hit["t_hit"].numpy()
        return [np.sort(t[a:b]) for a, b in itertools.pairwise(splits)]

    def blocked(self, origins: Array, directions: Array, reach: float) -> Array:
        return self._scene.test_occlusions(
            self._rays(origins, directions), tfar=reach
        ).numpy()

    def signed_distance(self, points: Array) -> Array:
        """Negative inside."""
        return self._scene.compute_signed_distance(tensor(points)).numpy()

    def distance(self, points: Array) -> Array:
        return self._scene.compute_distance(tensor(points)).numpy()

    def inside(self, points: Array) -> Array:
        return self._scene.compute_occupancy(tensor(points)).numpy() > 0


# ---------------------------------------------------------------- pictures


@dataclass
class View:
    """A straight-on camera. azimuth -90 is the front, 0 the +x side, 90 the back."""

    azimuth: float
    elevation: float = 0.0
    centre: tuple[float, float, float] = (0.0, 0.0, 50.0)
    scale: float = 9.0  # pixels per mm
    width: int = 900
    height: int = 1000

    def axes(self) -> tuple[Array, Array, Array]:
        """Unit vectors towards the camera, to its right, and up."""
        a, e = np.radians(self.azimuth), np.radians(self.elevation)
        towards = np.array(
            [np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)]
        ).round(9)
        right = np.array([-np.sin(a), np.cos(a), 0.0]).round(9)
        return towards, right, np.cross(towards, right)

    def cast(self, rays: Rays) -> tuple[Array, Array, Array]:
        """Hit points, normals, and which pixels hit."""
        towards, right, up = self.axes()
        x, y = np.meshgrid(
            (np.arange(self.width) - self.width / 2) / self.scale,
            (self.height / 2 - np.arange(self.height)) / self.scale,
        )
        origins = (
            np.array(self.centre) + x[..., None] * right + y[..., None] * up
        ) + 200 * towards
        t, normals = rays.cast(origins, -towards)
        hit = np.isfinite(t)
        return (
            origins - np.where(hit, t, 0)[..., None] * towards,
            normals,
            hit,
        )


def draw(rays: Rays, view: View) -> Image.Image:
    """Shaded picture. Straight views get a 10 mm ruler labelled with the real coordinates."""
    points, normals, hit = view.cast(rays)
    towards, right, up = view.axes()
    light = -0.55 * right + 0.65 * up + 0.55 * towards
    p, n = points[hit], normals[hit]
    n = n * np.sign(n @ towards)[:, None]
    shade = 0.30 + 0.62 * np.clip(n @ light / np.linalg.norm(light), 0, 1)
    rng, open_sky, samples = np.random.default_rng(0), np.zeros(len(p)), 12
    for _ in range(samples):
        d = rng.normal(size=n.shape)
        d = d / np.linalg.norm(d, axis=1)[:, None] + n
        open_sky += ~rays.blocked(
            p + n * 0.05, d / np.linalg.norm(d, axis=1)[:, None], 12.0
        )
    pixels = np.full(hit.shape, 0.97)
    pixels[hit] = np.clip(shade * (0.35 + 0.65 * open_sky / samples) * 1.05, 0, 1)
    picture = Image.fromarray((pixels * 255).astype(np.uint8)).convert("RGB")
    if view.elevation == 0 and view.azimuth % 90 == 0:
        axis = int(np.argmax(np.abs(right)))
        origin = (
            view.width / 2 - view.centre[axis] * right[axis] * view.scale,
            view.height / 2 + view.centre[2] * view.scale,
        )
        ruler(picture, origin, (float(right[axis]) * view.scale, -view.scale))
    return picture


def ruler(
    picture: Image.Image, origin: tuple[float, float], step: tuple[float, float]
) -> None:
    """Lines every 10 mm. `origin` is the pixel of coordinate 0, 0 and `step` the pixels per mm."""
    pen, red, pink = ImageDraw.Draw(picture), (190, 0, 0), (255, 170, 170)
    for mm in range(-100, 301, 10):
        x, y = origin[0] + mm * step[0], origin[1] + mm * step[1]
        pen.line([(x, 0), (x, picture.height)], fill=pink)
        pen.line([(0, y), (picture.width, y)], fill=pink)
        pen.text((x + 2, 0), str(mm), fill=red)
        pen.text((0, y + 1), str(mm), fill=red)


def sheet(pictures: list[Image.Image], columns: int) -> Image.Image:
    w, h = max(p.width for p in pictures), max(p.height for p in pictures)
    rows = -(-len(pictures) // columns)
    out = Image.new("RGB", (w * min(columns, len(pictures)), h * rows), "white")
    for i, p in enumerate(pictures):
        out.paste(p, (w * (i % columns), h * (i // columns)))
    return out


# ---------------------------------------------------------------- the distance grid


@dataclass
class Grid:
    """Distance to the surface at every voxel, negative inside. `low` is the first voxel's position."""

    d: Array
    low: Array

    def layer(self, z: float) -> int:
        return int((z - self.low[2]) / VOXEL)

    def heights(self) -> Array:
        return self.low[2] + np.arange(self.d.shape[2]) * VOXEL

    def box(self, low: Point | Array, high: Point | Array) -> Slices:
        a = np.maximum(((np.asarray(low) - self.low) / VOXEL).astype(int), 0)
        b = np.minimum(
            ((np.asarray(high) - self.low) / VOXEL).astype(int) + 1, self.d.shape
        )
        return (
            slice(int(a[0]), int(b[0])),
            slice(int(a[1]), int(b[1])),
            slice(int(a[2]), int(b[2])),
        )

    def points(self, where: Slices) -> Array:
        axes = [
            self.low[k] + np.arange(s.start, s.stop) * VOXEL
            for k, s in enumerate(where)
        ]
        return np.stack(np.meshgrid(*axes, indexing="ij"), -1).astype(np.float32)


def build_grid(mesh: trimesh.Trimesh, rays: Rays) -> Grid:
    """Exact near the surface, interpolated from a coarse grid elsewhere. About 0.9 GB for a 100 mm figure."""
    pad, coarse = 2.1, 6
    low = mesh.bounds[0] - pad
    shape = np.ceil((mesh.extents + 2 * pad) / VOXEL).astype(int) + 1
    axes = [
        low[i] + np.arange((shape[i] - 1) // coarse + 2) * coarse * VOXEL
        for i in range(3)
    ]
    rough = rays.signed_distance(np.stack(np.meshgrid(*axes, indexing="ij"), -1))
    d = np.empty(shape, np.float32)
    j, k = np.meshgrid(
        np.arange(shape[1]) / coarse, np.arange(shape[2]) / coarse, indexing="ij"
    )
    y, z = low[1] + j * coarse * VOXEL, low[2] + k * coarse * VOXEL
    for i in range(shape[0]):
        u = i / coarse
        i0 = int(u)
        plane = rough[i0] * (1 - u + i0) + rough[i0 + 1] * (u - i0)
        a = ndi.map_coordinates(plane, [j, k], order=1)
        near = np.abs(a) < 2.0
        if near.any():
            x = np.full(int(near.sum()), low[0] + i * VOXEL)
            a[near] = rays.signed_distance(np.stack([x, y[near], z[near]], -1))
        d[i] = a
    return Grid(d, low)


def thin_masks(grid: Grid, thickness: float, margins: list[float]) -> list[Array]:
    """For each margin: solid sticking out more than that beyond every ball of this diameter that fits inside."""
    masks = [np.zeros(grid.d.shape, bool) for _ in margins]
    block, pad = 110, int(np.ceil(thickness / VOXEL)) + 3
    for i in range(0, grid.d.shape[0], block):
        a = max(0, i - pad)
        solid = grid.d[a : i + block + pad] < 0
        core = ndi.distance_transform_edt(solid) * VOXEL >= thickness / 2 + VOXEL * 0.25
        reach = ndi.distance_transform_edt(~core).astype(np.float32) * VOXEL
        for mask, margin in zip(masks, margins):
            found = solid & (reach > thickness / 2 + margin)
            mask[i : i + block] = found[i - a : i - a + block]
    return masks


def print_spots(mask: Array, low: Array, title: str, most: int = 15) -> None:
    labels, count = ndi.label(mask, np.ones((3, 3, 3)))
    volumes = np.bincount(labels.ravel(), minlength=count + 1)[1:] * VOXEL**3
    print(f"{title}: {volumes.sum():.1f} mm3 in all; largest [mm3, from, to]")
    where = ndi.find_objects(labels)
    for i in np.argsort(-volumes)[:most]:
        if volumes[i] >= 0.1:
            a = np.array([s.start for s in where[i]]) * VOXEL + low
            b = np.array([s.stop for s in where[i]]) * VOXEL + low
            print(f"  {volumes[i]:6.2f} {a.round(1).tolist()} {b.round(1).tolist()}")


def print_overhangs(grid: Grid) -> None:
    """Where supports go: solid that starts in mid-air, and undersides more than about 52 degrees off vertical."""
    step = 3
    solid = grid.d < 0
    steep = np.zeros(solid.shape, bool)
    print("starts in mid-air [x, y, z, mm2]:")
    for k in range(step, solid.shape[2], step):
        below, here = solid[:, :, k - step], solid[:, :, k]
        if not below.any():
            continue
        labels, count = ndi.label(here)
        carried = np.zeros(count + 1, bool)
        carried[np.unique(labels[below & here])] = True
        areas = np.bincount(labels.ravel(), minlength=count + 1) * VOXEL**2
        for i in range(1, count + 1):
            if not carried[i] and areas[i] > 1:
                x, y = np.argwhere(labels == i).mean(0) * VOXEL + grid.low[:2]
                z = grid.low[2] + k * VOXEL
                print(f"  {x:6.1f} {y:6.1f} {z:6.1f} {areas[i]:6.1f}")
        steep[:, :, k] = here & (
            ndi.distance_transform_edt(~below) * VOXEL > 1.3 * step * VOXEL
        )
    thinned = steep[::3, ::3]
    labels, count = ndi.label(ndi.binary_dilation(thinned, iterations=2))
    areas = np.bincount(labels[thinned], minlength=count + 1)[1:] * (step * VOXEL) ** 2
    where, scale = ndi.find_objects(labels), np.array([3, 3, 1]) * VOXEL
    print("steep undersides [mm2, from, to]:")
    for i in np.argsort(-areas)[:18]:
        if areas[i] > 5:
            a = np.array([s.start for s in where[i]]) * scale + grid.low
            b = np.array([s.stop for s in where[i]]) * scale + grid.low
            print(f"  {areas[i]:6.0f} {a.round().tolist()} {b.round().tolist()}")


# ---------------------------------------------------------------- glasses rims


@dataclass
class Lens:
    """A glasses rim: its centre on the front face of the rim, radius, and the direction into the head."""

    centre: Array
    radius: float
    into: Array

    def frame(self) -> tuple[Array, Array]:
        """Unit vectors across (+x) and up, lying in the rim's plane."""
        across = np.cross(self.into, [0.0, 0.0, 1.0])
        across = across / np.linalg.norm(across) * np.sign(across[0])
        up = np.cross(across, self.into)
        return across, up * np.sign(up[2])

    def ring(self, angles: Array, out: float = 0.0) -> Array:
        across, up = self.frame()
        r = self.radius + out
        return self.centre + r * (
            np.cos(angles)[:, None] * across + np.sin(angles)[:, None] * up
        )


def fit_lens(rays: Rays, guess: Point) -> Lens:
    """Fit a tilted circle to the front of a rim, from a rough x, z and radius read off the front view."""
    cx, cz, radius = guess
    points, _, hit = View(
        -90, centre=(cx, 0, cz), scale=25, width=1000, height=1000
    ).cast(rays)
    q = points[hit]
    plane = np.zeros(3)
    for _ in range(4):
        r = np.hypot(q[:, 0] - cx, q[:, 2] - cz)
        angle = np.arctan2(q[:, 2] - cz, q[:, 0] - cx)
        found: list[list[float]] = []
        for t in np.linspace(-np.pi, np.pi, 120, endpoint=False):
            near = q[(np.abs(angle - t) < 0.03) & (np.abs(r - radius) < 1.2)]
            if len(near):
                front = float(np.percentile(near[:, 1], 5))
                rim = near[near[:, 1] < front + 0.6]
                mid = float(np.median(np.hypot(rim[:, 0] - cx, rim[:, 2] - cz)))
                found.append([cx + np.cos(t) * mid, front, cz + np.sin(t) * mid])
        if len(found) < 40:
            raise SystemExit(f"no rim near x, z, radius = {guess}")
        p = np.array(found)
        a, keep = np.c_[p[:, 0], p[:, 2], np.ones(len(p))], np.ones(len(p), bool)
        for _ in range(6):  # drop whatever crosses in front of the rim
            plane = np.linalg.lstsq(a[keep], p[keep, 1], rcond=None)[0]
            off = p[:, 1] - a @ plane
            keep = np.abs(off) < max(0.5, 1.5 * float(np.std(off[keep])))
        xz = p[keep][:, [0, 2]]
        circle = np.linalg.lstsq(
            np.c_[2 * xz, np.ones(len(xz))], (xz**2).sum(1), rcond=None
        )[0]
        cx, cz = float(circle[0]), float(circle[1])
        radius = float(np.sqrt(circle[2] + cx**2 + cz**2))
    into = np.array([-plane[0], 1.0, -plane[1]])
    centre = np.array([cx, plane @ [cx, cz, 1.0], cz])
    return Lens(centre, radius, into / np.linalg.norm(into))
