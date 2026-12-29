"""An offline, fixed-window test of the TESS pixels. No model of the target's flux is assumed."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load_csv(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def fit_one(win, arrays):
    """Measure loss on native TIME with a linear background trend and a box in the core."""
    x, y = (int(np.rint(float(win[k]))) for k in ("x_px", "y_px"))
    time = arrays["time"]
    position = (time - float(win["center_btjd"])) * 24 / float(win["duration_h"])
    cube = arrays["flux"].astype("f8")
    yy, xx = np.indices(cube.shape[1:])
    aperture = (np.abs(xx - x) <= 1) & (np.abs(yy - y) <= 1)
    if aperture.sum() != 9:
        raise ValueError("3 by 3 aperture is off the cutout")
    far = np.hypot(xx - x, yy - y) >= 3
    valid = (arrays["quality"] == 0) & (np.abs(position) <= 1.5)
    valid &= np.isfinite(cube).all(axis=(1, 2))
    p, values = position[valid], cube[valid]
    left = p <= -0.70
    core = np.abs(p) <= 0.38
    right = p >= 0.70
    counts = [int(a.sum()) for a in (left, core, right)]
    step = float(win["cadence_s"]) / 3600
    expected = np.array([0.80, 0.76, 0.80]) * float(win["duration_h"]) / step
    output = {
        "event": win["event"],
        "sector": win["sector"],
        "role": win["role"],
        "n_before": counts[0],
        "n_core": counts[1],
        "n_after": counts[2],
        "status": "insufficient coverage",
        "single_ppt": "",
        "box_ppt": "",
        "single_base_e_s": "",
        "box_base_e_s": "",
    }
    if np.any(counts < np.maximum(2, 0.60 * expected)):
        return output, None
    candidates = np.flatnonzero(far)
    rank = np.argsort(np.median(values[left | right], axis=0).ravel()[candidates], kind="stable")
    sky = candidates[rank[: max(4, len(candidates) // 4)]]
    sky_rate = np.median(values.reshape(len(p), -1)[:, sky], axis=1)
    corrected = values - sky_rate[:, None, None]
    select = left | core | right
    design = np.column_stack([np.ones(len(p)), p, core.astype(float)])
    coefficients = np.linalg.lstsq(
        design[select], corrected[select].reshape(select.sum(), -1), rcond=None
    )[0]
    base = coefficients[0].reshape(yy.shape)
    loss = -coefficients[2].reshape(yy.shape)
    output["status"] = "measured"
    for key, mask in [("single", (xx == x) & (yy == y)), ("box", aperture)]:
        flux = base[mask].sum()
        output[key + "_base_e_s"] = f"{flux:.7f}"
        if flux > 0:
            output[key + "_ppt"] = f"{1000 * loss[mask].sum() / flux:.7f}"
        else:
            output["status"] = "nonpositive baseline"
    return output, loss


def remeasure(root=ROOT):
    rows = []
    images = {}
    windows = load_csv(root / "data" / "windows.csv")
    for sector in sorted({int(w["sector"]) for w in windows}):
        with np.load(root / "data" / "pixels" / f"s{sector:04d}.npz", allow_pickle=False) as arrays:
            for win in windows:
                if int(win["sector"]) == sector:
                    row, image = fit_one(win, arrays)
                    rows.append(row)
                    if image is not None:
                        images[win["event"]] = image
    return rows, images


def save(out, rows, images):
    out.mkdir(exist_ok=True, parents=True)
    with (out / "aperture_check.csv").open("w", newline="", encoding="utf-8") as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    np.savez_compressed(out / "loss_maps.npz", **images)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    rows, images = remeasure()
    save(args.out, rows, images)
    print(f"{len(rows)} windows, {len(images)} with sufficient coverage")
    for key in ("single_ppt", "box_ppt"):
        values = [float(r[key]) for r in rows if r["role"] == "display" and r[key]]
        if values:
            print(f"{key}: median {np.median(values):.3f} ppt in {len(values)} display windows")


if __name__ == "__main__":
    main()
