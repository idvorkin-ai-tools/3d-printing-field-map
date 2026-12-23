#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["lxml", "networkx", "numpy", "open3d", "pillow", "scipy", "trimesh", "typer"]
# ///
"""Look at a figure and measure it, to fill in figure.toml. Pictures go to FOLDER/work/."""

from pathlib import Path
from typing import Annotated

import numpy as np
import typer
from PIL import Image

from figure_lib import (
    Rays,
    View,
    build_grid,
    draw,
    fit_lens,
    load_figure,
    load_mesh,
    print_overhangs,
    print_spots,
    ruler,
    sheet,
    source_mesh,
    thin_masks,
    upright,
)

app = typer.Typer(help=__doc__, add_completion=False)
Folder = Annotated[Path, typer.Argument(help="the figure's folder")]
ConfigName = Annotated[str, typer.Option(help="config file in that folder")]


@app.command()
def look(shape: Path, out: Path, y_up: bool = True) -> None:
    """Six views of a raw shape file. Needs no config."""
    rays = Rays(upright(shape, y_up, 100))
    angles = [(-90, 8), (-50, 12), (0, 8), (90, 8), (180, 8), (-70, -50)]
    views = [View(a, e, scale=5.6, width=640, height=760) for a, e in angles]
    sheet([draw(rays, v) for v in views], 3).save(out)
    print("saved", out)


@app.command()
def views(folder: Folder, config: ConfigName = "figure.toml") -> None:
    """Front, back and both sides with a ruler in millimetres."""
    figure = load_figure(folder, config)
    rays = Rays(source_mesh(figure))
    middle = figure.config.height / 2
    for name, pair in {"front-back": (-90, 90), "sides": (180, 0)}.items():
        pictures = [
            draw(rays, View(a, centre=(0, 0, middle), scale=900 / (2 * middle)))
            for a in pair
        ]
        out = figure.work / f"{name}.png"
        sheet(pictures, 2).save(out)
        print("saved", out)


@app.command()
def zoom(
    folder: Folder,
    at: Annotated[str, typer.Option(help="x,y,z to centre on")],
    angle: Annotated[str, typer.Option(help="azimuth,elevation; -90,0 is front")],
    scale: Annotated[float, typer.Option(help="pixels per mm")] = 25,
    result: Annotated[bool, typer.Option(help="look at the finished file")] = False,
    config: ConfigName = "figure.toml",
) -> None:
    """A close-up from any side."""
    figure = load_figure(folder, config)
    mesh = load_mesh(figure.output(".stl")) if result else source_mesh(figure)
    x, y, z = (float(v) for v in at.split(","))
    azimuth, elevation = (float(v) for v in angle.split(","))
    out = figure.work / "zoom.png"
    draw(Rays(mesh), View(azimuth, elevation, (x, y, z), scale)).save(out)
    print("saved", out)


@app.command()
def cut(
    folder: Folder,
    planes: Annotated[list[str], typer.Argument(help="such as x=-6 z=72")],
    config: ConfigName = "figure.toml",
) -> None:
    """Cross sections with a ruler. Black is within 0.6 mm of a surface: all-black parts are thin."""
    figure = load_figure(folder, config)
    mesh = source_mesh(figure)
    rays, step = Rays(mesh), 0.15
    low, high = mesh.bounds[0] - 2, mesh.bounds[1] + 2
    pictures = []
    for plane in planes:
        name, _, value = plane.partition("=")
        fixed = "xyz".index(name)
        i, j = (k for k in range(3) if k != fixed)
        a, b = np.meshgrid(
            np.arange(low[i], high[i], step), np.arange(high[j], low[j], -step)
        )
        points = np.zeros((*a.shape, 3))
        points[..., fixed], points[..., i], points[..., j] = float(value), a, b
        d = rays.signed_distance(points)
        grey = np.select([d < -0.6, d < 0, d < 0.6], [120, 30, 215], 250)
        picture = Image.fromarray(grey.astype(np.uint8)).convert("RGB")
        ruler(picture, (-low[i] / step, high[j] / step), (1 / step, -1 / step))
        pictures.append(picture)
    out = figure.work / "cut.png"
    sheet(pictures, 3).save(out)
    print("saved", out)


@app.command()
def rims(folder: Folder, config: ConfigName = "figure.toml") -> None:
    """Fit the glasses rims in the config and print their thickness and the gap to the face."""
    figure = load_figure(folder, config)
    if not figure.config.rims:
        raise SystemExit("no [rims] in the config")
    rays = Rays(source_mesh(figure))
    degrees = np.arange(0, 360, 30)
    for guess in figure.config.rims.lenses:
        lens = fit_lens(rays, guess)
        print(f"rim at {lens.centre.round(1).tolist()}, radius {lens.radius:.1f}")
        print("  angle (0 is +x, 90 is up), rim thickness, gap to the face")
        starts = lens.ring(np.radians(degrees)) - lens.into * 3
        for angle, t in zip(degrees, rays.crossings(starts, lens.into)):
            thick = f"{t[1] - t[0]:.1f}" if len(t) > 1 else "-"
            gap = f"{t[2] - t[1]:.1f}" if len(t) > 2 else "touching"
            print(f"  {angle:4d}  {thick:>4}  {gap}")


@app.command()
def thin(folder: Folder, config: ConfigName = "figure.toml") -> None:
    """List thin spots and overhangs in the source shape. Heavy: 2 GB of memory."""
    figure = load_figure(folder, config)
    mesh = source_mesh(figure)
    grid = build_grid(mesh, Rays(mesh))
    limit = figure.config.min_wall
    (mask,) = thin_masks(grid, limit, [0.12])
    for low, high in figure.config.keep:
        mask[grid.box(low, high)] = False
    print_spots(mask, grid.low, f"under {limit} mm", 25)
    del mask
    print_overhangs(grid)


if __name__ == "__main__":
    app()
