#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = [
#     "fast-simplification", "lxml", "networkx", "numpy", "open3d", "pillow", "pymeshfix", "scikit-image",
#     "scipy", "trimesh", "typer",
# ]
# ///
"""Turn a figure's 3D shape into one solid, printable body: FOLDER/NAME.stl and .3mf.

Works on a 0.15 mm distance grid, so it needs about 3 GB of memory. Run one at a time.
"""

import itertools
from pathlib import Path

import fast_simplification
import numpy as np
import pymeshfix
import scipy.ndimage as ndi
import trimesh
import typer
from scipy.spatial import KDTree
from skimage.measure import marching_cubes

from figure_lib import (
    THREADS,
    VOXEL,
    Array,
    Config,
    Gap,
    Grid,
    Rays,
    Rims,
    Tube,
    build_grid,
    fit_lens,
    largest_body,
    load_figure,
    print_overhangs,
    print_spots,
    source_mesh,
    stand_up,
    thin_masks,
    tick,
)
from figure_strap import remove_strap


def join(a: Array, b: Array, soft: float = 0.25) -> Array:
    """Union of two solids with a small fillet."""
    h = np.clip(0.5 + 0.5 * (b - a) / soft, 0, 1)
    return (b * (1 - h) + a * h - soft * h * (1 - h)).astype(np.float32)


def join_to_base(grid: Grid, config: Config) -> None:
    """Carry the outline of the feet, tail and numbers straight down into the base."""
    low, high = (grid.layer(z) for z in config.ground)
    outline = grid.d[:, :, high].copy()
    labels, count = ndi.label(outline < 0)
    areas = np.bincount(labels.ravel(), minlength=count + 1) * VOXEL**2
    outline[(labels > 0) & (areas[labels] < 1)] = 1  # specks would become spikes
    grid.d[:, :, low:high] = np.minimum(grid.d[:, :, low:high], outline[:, :, None])
    print(f"joined to the base over {(outline < 0).sum() * VOXEL**2:.0f} mm2")


def square_base(grid: Grid, config: Config) -> None:
    """Straight sides down to the cut, with a 0.45 mm chamfer against elephant's foot."""
    k = grid.layer(config.base_side)
    chamfer = np.clip(config.bottom_cut + 0.45 - grid.heights()[:k], 0, None)
    side = grid.d[:, :, k][:, :, None] + chamfer.astype(np.float32)
    grid.d[:, :, :k] = np.minimum(grid.d[:, :, :k], side)


def add_tube(grid: Grid, tube: Tube) -> None:
    points = np.array(tube.points, float)
    line = np.concatenate(
        [np.linspace(a, b, 40) for a, b in itertools.pairwise(points)]
    )
    where = grid.box(line.min(0) - tube.radius - 1, line.max(0) + tube.radius + 1)
    p = grid.points(where)
    away = KDTree(line).query(p.reshape(-1, 3), workers=THREADS)[0]
    grid.d[where] = join(grid.d[where], away.reshape(p.shape[:3]) - tube.radius)


def add_rims(grid: Grid, rays: Rays, rims: Rims) -> None:
    angles = np.linspace(-np.pi, np.pi, 180, endpoint=False)
    past_rim = 2.4
    for guess in rims.lenses:
        lens = fit_lens(rays, guess)
        start = lens.ring(angles) + lens.into * past_rim
        to_face = rays.cast(start, lens.into)[0] + past_rim
        share = (rims.wall_none - np.sin(angles)) / (rims.wall_none - rims.wall_full)
        depth = np.where(to_face < 7.5, to_face + 0.8, 0)
        depth = ndi.maximum_filter1d(depth, 5, mode="wrap")
        depth = ndi.gaussian_filter1d(depth, 2, mode="wrap") * np.clip(share, 0, 1)

        where = grid.box(lens.centre - lens.radius - 9, lens.centre + lens.radius + 9)
        q = grid.points(where) - lens.centre.astype(np.float32)
        across, up = lens.frame()
        u, v, w = (q @ axis.astype(np.float32) for axis in (across, up, lens.into))
        out = np.hypot(u, v) - lens.radius
        ring = np.hypot(out, w - rims.depth) - rims.tube
        back = np.interp(np.arctan2(v, u), np.r_[angles, np.pi], np.r_[depth, depth[0]])
        wall = np.maximum(np.abs(out) - rims.wall, np.maximum(rims.depth - w, w - back))
        grid.d[where] = join(grid.d[where], np.minimum(ring, wall))
        print(f"rim at {lens.centre.round(1).tolist()}, radius {lens.radius:.1f}")


def fill_gap(grid: Grid, gap: Gap) -> None:
    where = grid.box(gap.low, gap.high)
    d = np.moveaxis(grid.d[where], "xyz".index(gap.axis), -1)  # a view
    solid, index = d < 0, np.arange(d.shape[-1])
    before = np.maximum.accumulate(np.where(solid, index, -9999), -1)
    flipped = np.where(solid, index, 9999)[..., ::-1]
    after = np.minimum.accumulate(flipped, -1)[..., ::-1]
    fill = ~solid & ((after - before) * VOXEL <= gap.max)
    soft = ndi.gaussian_filter(np.where(fill, -0.15, np.clip(d, -0.3, 0.3)), 2.0)
    d[fill] = np.minimum(soft[fill], -0.02)
    edge = ndi.binary_dilation(fill) & ~solid & ~fill
    d[edge] = np.minimum(d[edge], np.maximum(soft[edge], 0.01))
    print(f"gap filled: {fill.sum() * VOXEL**3:.0f} mm3")


def thicken(grid: Grid, config: Config) -> int:
    """Grow thin parts to `min_wall`, at most 0.32 mm outwards. Returns how many."""
    thin, proud = thin_masks(grid, config.min_wall, [0.12, 0.42])
    for low, high in config.keep:
        thin[grid.box(low, high)] = False
    labels, count = ndi.label(thin, np.ones((3, 3, 3)))
    volumes = np.bincount(labels.ravel(), minlength=count + 1) * VOXEL**3
    # Skip stitch ridges: only parts that stand well clear of something thicker.
    chosen = [i for i in np.unique(labels[proud & thin]) if volumes[i] > 0.4]
    boxes, pad = ndi.find_objects(labels), 8
    for i in chosen:
        x, y, z = (slice(max(0, s.start - pad), s.stop + pad) for s in boxes[i - 1])
        d = grid.d[x, y, z]
        depth = ndi.distance_transform_edt(d < 0)
        spine = (labels[x, y, z] == i) & (depth >= ndi.maximum_filter(depth, 3) - 1e-6)
        ball = ndi.distance_transform_edt(~spine) * VOXEL
        ball = ball - (config.min_wall / 2 + 0.08)
        d[...] = np.minimum(d, np.maximum(ball, d - 0.32))
    print(f"thickened {len(chosen)} spots")
    return len(chosen)


def one_body(grid: Grid) -> None:
    solid = grid.d < 0
    labels, count = ndi.label(solid)
    sizes = np.bincount(labels.ravel())
    main = int(np.argmax(sizes[1:])) + 1
    loose = (sizes[1:].sum() - sizes[main]) * VOXEL**3
    print(f"dropped {count - 1} loose bits, {loose:.2f} mm3")
    if loose > 5:
        print("!! that is a real piece: something isn't joined on")
    grid.d[solid & (labels != main)] = 0.05
    labels, count = ndi.label(grid.d >= 0)
    sealed = (grid.d >= 0) & (labels != labels[0, 0, 0])
    print(f"filled {count - 1} sealed hollows, {sealed.sum() * VOXEL**3:.2f} mm3")
    grid.d[sealed] = -0.05


def surface(grid: Grid, faces: int) -> trimesh.Trimesh:
    points, triangles, _, _ = marching_cubes(
        grid.d, 0, spacing=(VOXEL,) * 3, allow_degenerate=False
    )
    points = (points + grid.low).astype(np.float32)
    triangles = triangles.astype(np.int32)
    while (before := len(triangles)) > faces * 1.03:
        points, triangles = fast_simplification.simplify(
            points, triangles, target_count=faces, agg=7
        )
        if len(triangles) > 0.97 * before:
            break
    mesh = trimesh.Trimesh(points, triangles, process=False)
    mesh.merge_vertices()
    mesh.update_faces(mesh.nondegenerate_faces())
    if mesh.volume < 0:
        mesh.invert()
    return mesh


def closed(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    """Open up edges where two sheets touch, then close the holes, until every edge has two faces."""
    for _ in range(12):
        edges, uses = np.unique(mesh.edges_sorted, axis=0, return_counts=True)
        if (uses == 2).all():
            return largest_body(mesh)
        bad = np.zeros(len(mesh.vertices), bool)
        bad[edges[uses != 2].ravel()] = True
        mesh.update_faces(~bad[mesh.faces].any(1))
        mesh.remove_unreferenced_vertices()
        mesh = largest_body(mesh)
        fix = pymeshfix.MeshFix(np.asarray(mesh.vertices), np.asarray(mesh.faces))
        fix.repair()
        mesh = trimesh.Trimesh(fix.points, fix.faces, process=False)
        mesh.merge_vertices()
    raise SystemExit("could not close the mesh")


def main(folder: Path, config: str = "figure.toml") -> None:
    figure = load_figure(folder, config)
    c = figure.config
    mesh = source_mesh(figure)
    rays = Rays(mesh)
    grid = build_grid(mesh, rays)
    tick(f"grid {grid.d.shape}")

    join_to_base(grid, c)
    if c.strap:
        remove_strap(grid, rays, c.strap)
    square_base(grid, c)
    if c.rims:
        add_rims(grid, rays, c.rims)
    for tube in c.tubes:
        add_tube(grid, tube)
    for gap in c.gaps:
        fill_gap(grid, gap)
    tick("parts joined")
    if thicken(grid, c):
        thicken(grid, c)
    tick("thickened")

    below = (c.bottom_cut - grid.heights()).astype(np.float32)
    np.maximum(grid.d, below, out=grid.d)
    one_body(grid)
    (thin,) = thin_masks(grid, c.min_wall, [0.3])
    for low, high in c.keep:
        thin[grid.box(low, high)] = False
    print_spots(thin, grid.low, f"still under {c.min_wall} mm")
    del thin
    print_overhangs(grid)
    tick("checked")

    solid = closed(surface(grid, c.faces))
    off = rays.distance(np.asarray(solid.vertices))
    print(
        f"distance from the source, mm: half within {np.median(off):.3f}, "
        f"90% within {np.percentile(off, 90):.3f}"
    )
    stand_up(solid, c.height)
    for suffix in (".stl", ".3mf"):
        solid.export(figure.output(suffix))
        print("saved", figure.output(suffix))
    tick("done")


if __name__ == "__main__":
    typer.run(main)
