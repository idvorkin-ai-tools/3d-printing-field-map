#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["lxml", "manifold3d", "networkx", "numpy", "open3d", "pillow", "scipy", "trimesh", "typer"]
# ///
"""Reload the finished .stl and .3mf, check them, and estimate the weight. Exits 1 if anything fails."""

import re
import zipfile
from pathlib import Path
from typing import Annotated

import manifold3d
import numpy as np
import scipy.ndimage as ndi
import trimesh
import typer

from figure_lib import Array, Rays, load_figure, load_mesh

PLA = 1.24  # g/cm3
WALLS = 0.84  # mm: two walls of 0.42
SKIN = 0.9  # mm of solid top and bottom


def unit(path: Path) -> str:
    with zipfile.ZipFile(path) as archive:
        model = next(n for n in archive.namelist() if n.endswith(".model"))
        found = re.search(rb'unit="(\w+)"', archive.read(model)[:2000])
    return found.group(1).decode() if found else "missing"


def check(path: Path, height: float) -> tuple[trimesh.Trimesh, bool]:
    mesh = load_mesh(path)
    solid = manifold3d.Manifold(
        manifold3d.Mesh(
            np.asarray(mesh.vertices, np.float32), np.asarray(mesh.faces, np.uint32)
        )
    )
    flat = (mesh.face_normals[:, 2] < -0.999) & (mesh.triangles_center[:, 2] < 0.05)
    tests = {
        "watertight": mesh.is_watertight,
        "one body": len(mesh.split(only_watertight=False)) == 1,
        "outward faces": mesh.is_winding_consistent and mesh.volume > 0,
        "clean solid": solid.status() == manifold3d.Error.NoError,
        f"{height:g} mm tall": abs(mesh.extents[2] - height) < 0.05,
        "on the bed": abs(mesh.bounds[0][2]) < 0.01,
    }
    if path.suffix == ".3mf":
        tests["in millimetres"] = unit(path) == "millimeter"
    size = " x ".join(f"{v:.1f}" for v in mesh.extents)
    print(f"{path.name}: {path.stat().st_size / 1e6:.0f} MB, {size} mm")
    print(f"  {len(mesh.faces)} faces, {mesh.volume / 1000:.1f} cm3")
    print(f"  {mesh.area_faces[flat].sum() / 100:.0f} cm2 on the bed")
    print("  " + ", ".join(f"{k}: {'ok' if v else 'FAIL'}" for k, v in tests.items()))
    return mesh, all(tests.values())


def print_grams(mesh: trimesh.Trimesh) -> None:
    step = 0.2
    rays = Rays(mesh)
    x, y, z = (np.arange(a + step / 2, b, step) for a, b in mesh.bounds.T)
    xx, yy = np.meshgrid(x, y, indexing="ij")
    layers = [rays.inside(np.stack([xx, yy, np.full_like(xx, h)], -1)) for h in z]
    solid: Array = np.stack(layers, -1)
    core = ndi.binary_erosion(solid, np.ones((1, 1, 3)), iterations=round(SKIN / step))
    shell = 0
    for k in range(len(z)):
        here = np.pad(solid[:, :, k], 1)
        depth = ndi.distance_transform_edt(here)[1:-1, 1:-1] * step
        wall = (depth <= WALLS + step / 2) | ~core[:, :, k]
        shell += int((solid[:, :, k] & wall).sum())
    cm3 = step**3 / 1000
    rest = (int(solid.sum()) - shell) * cm3
    grams = [f"{(shell * cm3 + rest * i) * PLA:.0f} g at {i:.0%}" for i in (0.05, 0.1)]
    print("  about " + ", ".join(grams) + " infill, 2 walls, without supports")


def compare(mesh: trimesh.Trimesh, other: Path) -> None:
    before = load_mesh(other)
    print(f"against {other}")
    print(f"  size difference {(mesh.extents - before.extents).round(2).tolist()} mm")
    print(f"  volume difference {(mesh.volume - before.volume) / 1000:+.2f} cm3")
    pairs = {"new to old": (mesh, before), "old to new": (before, mesh)}
    for name, (a, b) in pairs.items():
        points = np.asarray(a.vertices)
        off = Rays(b).distance(points)
        worst = points[np.argmax(off)].round(1).tolist()
        parts = ", ".join(f"{q}% {np.percentile(off, q):.3f}" for q in (50, 99, 99.9))
        print(f"  {name}, mm: {parts}, most {off.max():.2f} at {worst}")


def main(
    folder: Path,
    config: str = "figure.toml",
    against: Annotated[
        Path | None, typer.Option(help="an older version to compare with")
    ] = None,
) -> None:
    figure = load_figure(folder, config)
    height = figure.config.height
    _, good_3mf = check(figure.output(".3mf"), height)
    mesh, good_stl = check(figure.output(".stl"), height)
    print_grams(mesh)
    if against:
        compare(mesh, against)
    if not (good_3mf and good_stl):
        raise typer.Exit(1)


if __name__ == "__main__":
    typer.run(main)
