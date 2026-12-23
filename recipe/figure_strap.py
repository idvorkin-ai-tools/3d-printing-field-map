# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["networkx", "numpy", "open3d", "pillow", "scipy", "trimesh"]
# ///
"""Take a strap off the back of the head.

Unroll the head into a height map (angle by z), rebuild the smooth surface under the strap, then fill the
stitches by copying the best-matching patches from just above or below it.
"""

from dataclasses import dataclass

import numpy as np
import scipy.ndimage as ndi

from figure_lib import VOXEL, Array, Grid, Rays, Strap

MARGIN = 9.0  # mm of head kept above and below the strap to copy from
FAR = 60.0  # rays start this far from the head's centre


@dataclass
class Unrolled:
    """Head radius by angle (0 is straight back) and height. The strap lies from `bottom` to `top`, in rows."""

    angles: Array
    z0: float
    radius: Array
    bottom: Array
    top: Array

    @property
    def rows(self) -> Array:
        return np.arange(self.radius.shape[1])[None]

    @property
    def covered(self) -> Array:
        return (self.rows >= self.bottom[:, None]) & (self.rows <= self.top[:, None])


def unroll(rays: Rays, strap: Strap) -> Unrolled:
    widest = np.radians(strap.fade[1] + 10)
    angles = np.arange(-widest, widest, VOXEL / strap.radius)
    z0 = strap.z[0] - MARGIN
    z = np.arange(z0, strap.z[1] + MARGIN, VOXEL)
    a, zz = np.meshgrid(angles, z, indexing="ij")
    outward = np.stack([np.sin(a), np.cos(a), np.zeros_like(a)], -1)
    start = outward * FAR + np.stack(
        [np.zeros_like(a), np.full_like(a, strap.centre_y), zz], -1
    )
    radius = FAR - rays.cast(start, -outward)[0]

    # The strap is the largest ridge that a 4.6 mm window can't follow.
    ridge = radius - ndi.grey_opening(radius, (1, 31)) > 0.6
    ridge[:, : int(MARGIN / VOXEL)] = False
    ridge[:, int((strap.z[1] - z0) / VOXEL) :] = False
    labels, count = ndi.label(ridge)
    if not count:
        raise SystemExit("no strap found between those heights")
    ridge = labels == np.argmax(np.bincount(labels.ravel())[1:]) + 1
    wide = ridge.sum(1) > 8
    x = np.arange(len(angles))

    def edge(rows: Array) -> Array:
        filled = np.interp(x, x[wide], rows[wide])
        return ndi.gaussian_filter1d(ndi.median_filter(filled, 41), 6)

    bottom = edge(ridge.argmax(1).astype(float)) - 7
    top = edge(ridge.shape[1] - 1.0 - ridge[:, ::-1].argmax(1)) + 7
    print(f"strap found over {wide.mean():.0%} of the sweep")
    return Unrolled(angles, z0, radius, bottom, top)


def smooth_under(head: Unrolled) -> Array:
    """The head without stitches: a quartic in z for each angle, fitted to what the strap doesn't cover."""
    covered, count = head.covered, head.radius.shape[1]
    total = ndi.gaussian_filter(np.where(covered, 0, head.radius), (12, 0))
    weight = ndi.gaussian_filter((~covered).astype(float), (12, 0))
    mean = np.where(weight > 0.02, total / np.maximum(weight, 0.02), 0)
    smooth = np.empty_like(head.radius)
    for i in range(len(smooth)):
        t = (np.arange(count) - (head.bottom[i] + head.top[i]) / 2) / 45
        w = np.exp(-(t**2)) * (weight[i] > 0.6)
        smooth[i] = np.polyval(np.polyfit(t, mean[i], 4, w=np.sqrt(w) + 1e-6), t)
    return ndi.gaussian_filter1d(smooth, 8, axis=0)


def borrow_stitches(head: Unrolled, relief: Array) -> Array:
    """Fill the covered relief window by window, each from the nearby patch that best matches its edges."""
    covered = head.covered
    na, nz = relief.shape
    half, rim, tall = 22, 11, int((head.top - head.bottom).max()) + 2
    total, weight = np.zeros_like(relief), np.full_like(relief, 1e-9)
    fade = np.sin(np.pi * (np.arange(2 * half) + 0.5) / (2 * half))[:, None] ** 6
    last: tuple[int, int] | None = None
    for c in range(half, na - half, half):
        middle = int((head.bottom[c] + head.top[c]) / 2)
        j0, j1 = middle - tall // 2 - rim, middle + tall // 2 + rim + 1
        here = (slice(c - half, c + half), slice(j0, j1))
        target, known = relief[here], ~covered[here]
        best, choice = np.inf, None
        for dj in range(-62, 63):
            if abs(dj) < tall // 2 + 2 or j0 + dj < 0 or j1 + dj > nz:
                continue
            for di in range(-16, 17):
                if c - half + di < 0 or c + half + di > na:
                    continue
                there = (
                    slice(c - half + di, c + half + di),
                    slice(j0 + dj, j1 + dj),
                )
                if (covered[there] & ~known).any():
                    continue
                both = known & ~covered[there]
                miss = ((relief[there] - target)[both] ** 2).mean()
                score = float(miss / (target[both].var() + 1e-4))
                if last:  # stay near the last window's choice so columns run on
                    score += 0.0006 * (
                        (di - last[1]) ** 2 + (0.5 * (dj - last[0])) ** 2
                    )
                if score < best:
                    best, choice = score, (dj, di, there)
        if choice:
            last = choice[:2]
            total[here] += fade * relief[choice[2]]
            weight[here] += fade
    return total / weight


def rebuilt(head: Unrolled, strap: Strap) -> Array:
    smooth = smooth_under(head)
    relief = np.clip(np.where(head.covered, 0, head.radius - smooth), -1.2, 1.2)
    new = smooth + borrow_stitches(head, relief)

    # Meet the surface on both sides without a step.
    rows, bottom, top = head.rows, head.bottom[:, None], head.top[:, None]

    def gap(edge: Array) -> Array:
        """Average step to the real surface, over these rows."""
        step = ((head.radius - new) * edge).sum(1) / edge.sum(1)
        return ndi.gaussian_filter1d(step, 9)[:, None]

    up = np.clip((rows - bottom) / (top - bottom), 0, 1)
    below = gap((rows < bottom) & (rows > bottom - 9))
    above = gap((rows > top) & (rows < top + 9))
    new = new + below * (1 - up) + above * up
    blend = np.clip(np.minimum(rows - bottom, top - rows) / 4, 0, 1)
    new = head.radius * (1 - blend) + new * blend

    # The temple sinks into the fur over the fade angles.
    t = np.clip(
        (np.degrees(np.abs(head.angles)) - strap.fade[0])
        / (strap.fade[1] - strap.fade[0]),
        0,
        1,
    )
    t = (t * t * (3 - 2 * t))[:, None]
    return new * (1 - t) + head.radius * t


def remove_strap(grid: Grid, rays: Rays, strap: Strap) -> None:
    head = unroll(rays, strap)
    new = rebuilt(head, strap)
    x, y = np.meshgrid(
        grid.low[0] + np.arange(grid.d.shape[0]) * VOXEL,
        grid.low[1] + np.arange(grid.d.shape[1]) * VOXEL - strap.centre_y,
        indexing="ij",
    )
    angle, r = np.arctan2(x, y), np.hypot(x, y)
    column = (angle - head.angles[0]) / (head.angles[1] - head.angles[0])
    nearest = np.clip(column, 0, len(head.angles) - 1).astype(int)
    reach = (np.abs(angle) < np.radians(strap.fade[1])) & (r > strap.radius * 0.45)
    for k, z in enumerate(grid.heights()):
        row = (z - head.z0) / VOXEL
        here = (
            reach & (row >= head.bottom[nearest] - 1) & (row <= head.top[nearest] + 1)
        )
        if here.any():
            at = [column[here], np.full(int(here.sum()), row)]
            surface = ndi.map_coordinates(new, at, order=1)
            # A radial distance slightly overstates the true one.
            grid.d[:, :, k][here] = (r[here] - surface) * 0.95
