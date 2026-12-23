#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["lxml", "mitsuba", "networkx", "numpy", "open3d", "pillow", "scipy", "trimesh", "typer"]
# ///
"""Picture of the finished figure: front three-quarter beside the back, soft white on light grey. Saves FOLDER/NAME.png."""

from pathlib import Path
from typing import Any

import mitsuba
import numpy as np
import typer
from PIL import Image

from figure_lib import Array, load_figure, load_mesh, sheet

mi: Any = mitsuba
WIDTH, HEIGHT = 1000, 1100


def grey(value: float) -> dict[str, Any]:
    return {"type": "rgb", "value": value}


def look_at(origin: Array, target: Array) -> Any:
    return mi.ScalarTransform4f().look_at(
        origin=origin.tolist(), target=target.tolist(), up=[0, 0, 1]
    )


def lamp(origin: Array, target: Array, size: float, power: float) -> dict[str, Any]:
    scale = mi.ScalarTransform4f().scale(size)
    return {
        "type": "rectangle",
        "to_world": look_at(origin, target) @ scale,
        "emitter": {"type": "area", "radiance": grey(power)},
    }


def shoot(ply: Path, extents: Array, azimuth: float, samples: int) -> Image.Image:
    # 10 degrees down with a 15 degree lens keeps the horizon out of the picture.
    a, e = np.radians(azimuth), np.radians(10.0)
    towards = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right, up = np.array([-np.sin(a), np.cos(a), 0.0]), np.array([0.0, 0.0, 1.0])
    size = float(np.linalg.norm(extents) / 2)
    middle = up * float(extents[2]) * 0.465
    key = middle + (-1.25 * right + 0.45 * towards + 1.1 * up) * 3.2 * size
    fill = middle + (1.3 * right + 0.8 * towards + 0.3 * up) * 3.2 * size
    scene = {
        "type": "scene",
        "integrator": {"type": "path", "max_depth": 5},
        "camera": {
            "type": "perspective",
            "fov": 15.0,
            "to_world": look_at(middle + towards * 5.6 * size, middle),
            "film": {
                "type": "hdrfilm",
                "width": WIDTH,
                "height": HEIGHT,
                "rfilter": {"type": "gaussian"},
            },
            "sampler": {"type": "multijitter", "sample_count": samples},
        },
        "figure": {
            "type": "ply",
            "filename": str(ply),
            "face_normals": True,
            "bsdf": {"type": "diffuse", "reflectance": grey(0.785)},
        },
        "floor": {
            "type": "rectangle",
            "to_world": mi.ScalarTransform4f().scale(4000),
            "bsdf": {"type": "diffuse", "reflectance": grey(0.8)},
        },
        "key": lamp(key, middle, 0.55 * size, 44.0),
        "fill": lamp(fill, middle, 0.9 * size, 1.6),
        "sky": {"type": "constant", "radiance": grey(0.5)},
    }
    light = np.array(mi.render(mi.load_dict(scene)))[..., :3].clip(0) * 1.12
    light = np.where(light < 0.7, light, 0.7 + 0.3 * (1 - np.exp((0.7 - light) / 0.3)))
    srgb = np.where(
        light > 0.0031308, 1.055 * light ** (1 / 2.4) - 0.055, 12.92 * light
    )
    return Image.fromarray((srgb.clip(0, 1) * 255).astype(np.uint8))


def main(folder: Path, config: str = "figure.toml", samples: int = 100) -> None:
    mi.set_variant("scalar_rgb")
    figure = load_figure(folder, config)
    mesh = load_mesh(figure.output(".stl"))
    ply = figure.work / "render.ply"
    mesh.export(ply)
    shots = [
        shoot(ply, mesh.extents, azimuth, samples) for azimuth in figure.config.render
    ]
    out = figure.output(".png")
    sheet(shots, 2).save(out)
    print("saved", out)


if __name__ == "__main__":
    typer.run(main)
