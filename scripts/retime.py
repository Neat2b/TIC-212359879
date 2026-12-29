"""Measure local centers in the detrended windows and check the *assigned* cycles.

The search is local. It cannot select the cycle count, find missing events,
recover a blind period, or establish the host or nature of a companion.
"""

import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def fit_event(t, flux, duration_h, cadence_s, ingress):
    # A nominal trapezoid averaged over eleven equal substeps per exposure.
    shifts = np.linspace(-0.35, 0.35, 351)
    offsets = (np.arange(11) - 5) * cadence_s / (3600 * 11 * duration_h)
    x = t / duration_h
    model = np.zeros((len(shifts), len(x)))
    for step in offsets:
        model += np.clip((0.5 - np.abs(x[None, :] + step - shifts[:, None])) / ingress, 0, 1) / 11
    # Project out a constant and a linear trend at the actual reading times.
    q = np.linalg.qr(np.column_stack([np.ones_like(x), x]), mode="reduced")[0]
    m = model - (model @ q) @ q.T
    y = flux - q @ (q.T @ flux)
    dot = -(m @ y)
    den = np.maximum(np.sum(m * m, axis=1), 1e-14)
    depth = np.maximum(dot / den, 0)
    score = depth * dot
    j = int(np.argmax(score))
    return shifts[j] * duration_h, depth[j], (j == 0 or j == len(shifts) - 1)


def run(root=ROOT):
    meta = json.loads((root / "results/provenance/analysis_manifest.json").read_text())
    duration_h = float(meta["fit_duration_hours"])
    template = read(root / "results/tables/events.csv")
    phot = read(root / "data/photometry.csv")
    details, fits = [], []
    for ingress in (0.10, 0.20, 0.30):
        group = []
        for event in template:
            cycle = int(event["trial_cycle"])
            pts = [p for p in phot if int(p["trial_cycle"]) == cycle]
            t = np.array([float(p["hours_from_alignment"]) for p in pts])
            flux = np.array([float(p["change_ppt"]) for p in pts])
            center = float(pts[0]["alignment_BTJD"])
            shift, depth, edge = fit_event(
                t, flux, duration_h, int(event["nominal_cadence_s"]), ingress
            )
            row = dict(
                ingress_fraction=ingress,
                sector=event["sector"],
                cycle=cycle,
                alignment_btjd=center,
                shift_min=shift * 60,
                center_btjd=center + shift / 24,
                depth_ppt=depth,
                at_boundary=int(edge),
            )
            group.append(row)
        details.extend(group)
        good = [r for r in group if not r["at_boundary"] and r["depth_ppt"] > 0]
        k = np.array([r["cycle"] for r in good])
        t = np.array([r["center_btjd"] for r in good])
        if len(good) < 2:
            raise ValueError("Too few interior local centers")
        design = np.column_stack([np.ones_like(k), k])
        epoch, spacing = np.linalg.lstsq(design, t, rcond=None)[0]
        minutes = 1440 * (t - epoch - k * spacing)
        fits.append(
            dict(
                ingress_fraction=ingress,
                used=len(good),
                total=len(group),
                epoch_btjd=epoch,
                spacing_days=spacing,
                rms_min=np.mean(minutes**2) ** 0.5 if len(good) > 2 else "",
            )
        )
    return details, fits


def write(path, records):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    individual, combined = run()
    write(out / "local_timing.csv", individual)
    write(out / "timing_summary.csv", combined)
    for result in combined:
        print(
            "Assumed ingress fraction",
            result["ingress_fraction"],
            "conditional spacing (days)",
            round(result["spacing_days"], 7),
            "centers used",
            result["used"],
        )
