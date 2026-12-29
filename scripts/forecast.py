"""Replay timing projections for TIC 212359879 from joint draws. No network access."""

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    "Shallow · S97 alone": "s97",
    "Shallow · S97 + 108": "s97_108",
    "Shallow · 16.5999 d": "low",
    "Shallow · 33.2 d binary": "binary",
    "Deep · 46.2597 d": "deep",
}
COLUMNS = ("start_p025", "start", "mid_p025", "mid", "mid_p975", "end", "end_p975")


def project(draws, cycle):
    """Project paired rows to BTJD. Odd timing shifts apply only to the binary."""
    epoch, step, offset, first0, last0, first1, last1 = draws.T
    center = epoch + cycle * step + (cycle % 2) * offset
    left, right = (first1, last1) if cycle % 2 else (first0, last0)
    return np.concatenate(
        [
            np.quantile(center + left, [0.025, 0.5]),
            np.quantile(center, [0.025, 0.5, 0.975]),
            np.quantile(center + right, [0.5, 0.975]),
        ]
    )


def verify_utc(times, rows):
    """Independently invert barycentric time with Astropy's built-in ephemeris."""
    import astropy.units as u
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time
    from astropy.utils import iers

    site = EarthLocation.from_geodetic(-70.73 * u.deg, -29.25666666667 * u.deg, 2347 * u.m)
    star = SkyCoord(26.56968616 * u.deg, -16.36525599 * u.deg)
    with iers.conf.set_temp("auto_download", False), iers.conf.set_temp("auto_max_age", None):
        bary = Time(2457000.0, times.ravel(), format="jd", scale="tdb", location=site)
        utc = bary.utc
        for _ in range(3):
            utc = (bary - utc.light_travel_time(star, kind="barycentric", ephemeris="builtin")).utc
        labels = [r[c + "_UTC"].removesuffix("Z") + ":00" for r in rows for c in COLUMNS]
        delta = np.abs((utc - Time(labels, format="isot", scale="utc")).sec)
        if delta.max() > 30.1:
            i, j = divmod(int(np.argmax(delta)), len(COLUMNS))
            raise ValueError(
                f"Check row {rows[i]['forecast_id']} {COLUMNS[j]} and the leap-second table"
            )
        print(
            f"  {len(labels)} UTC times agree within rounding. Largest difference {delta.max():.2f} s"
        )


def check(utc=False):
    with (ROOT / "results/tables/predictions.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    expected = {
        (k, c) for k in MODELS.values() for c in (range(65, 73) if k == "deep" else range(29, 51))
    }
    actual = []
    with np.load(ROOT / "data/timing_samples.npz", allow_pickle=False) as draws:
        samples = {key: draws[key] for key in MODELS.values()}
    for r in rows:
        key = MODELS[r["model"]]
        cycle = int(r["cycle"])
        if samples[key].shape != (int(r["draws"]), 7):
            raise ValueError(f"Unexpected sample count for {key}")
        expected.remove((key, cycle))
        actual.append(project(samples[key], cycle))
    if expected:
        raise ValueError("Missing forecast rows")
    calculated = np.asarray(actual)
    published = np.asarray([[float(r[c + "_BTJD"]) for c in COLUMNS] for r in rows])
    np.testing.assert_allclose(calculated, published, rtol=0, atol=1.0e-8)
    print(
        f"  {len(rows)} conditional forecasts checked in BTJD using {sum(map(len, samples.values())):,} joint samples"
    )
    if utc:
        verify_utc(calculated, rows)
    return rows, calculated


if __name__ == "__main__":
    check(utc=True)
