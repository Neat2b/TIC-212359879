"""Check the release, link cadences and replay the photometry and timing checks."""

import argparse
import json
from hashlib import sha256
from pathlib import Path

import aperture
import numpy as np
import retime

ROOT = Path(__file__).resolve().parents[1]
load = aperture.load_csv


def require(value, message):
    if not value:
        raise ValueError(message)


def check_files():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        code, name = line.split("  ", 1)
        path = ROOT / name
        require(path.resolve().is_relative_to(ROOT), "Unexpected path")
        require(code == sha256(path.read_bytes()).hexdigest(), f"Digest mismatch in {name}")


def pair_cadences(root=ROOT):
    """Identify each exposure in native detector coordinates, retaining time differences."""
    meta = json.loads((root / "results/provenance/analysis_manifest.json").read_text())
    events = load(root / "results/tables/events.csv")
    series = load(root / "data/photometry.csv")
    require(len(events) == meta["n_display_events"], "Unexpected event count")
    require(len(series) == meta["n_display_samples"], "Unexpected sample count")
    native = 0
    links = []
    for r in load(root / "results/provenance/tess_file_inventory.csv"):
        s = int(r["sector"])
        with np.load(root / "data/pixels" / f"s{s:04}.npz", allow_pickle=False) as pix:
            t = pix["time"]
            require(len(t) == int(r["excerpt_rows"]) and np.all(np.diff(t) > 0), "Pixel times")
            native += len(t)
            require(
                np.all(np.diff(pix["index"]) > 0) and max(pix["index"]) < int(r["native_rows"]),
                "Row index",
            )
            shape = (len(t), int(r["width_px"]), int(r["width_px"]))
            require(pix["flux"].shape == pix["flux_err"].shape == shape, "Pixel shapes")
            used = set()
            for event in [e for e in events if int(e["sector"]) == s]:
                data = [
                    p
                    for p in series
                    if p["sector"] == event["sector"] and p["trial_cycle"] == event["trial_cycle"]
                ]
                require(len(data) == int(event["n_selected"]), "Event counts")
                for p in data:
                    require(p["TIC"] == meta["tic"], "Unexpected TIC")
                    time = float(p["BTJD_TDB"])
                    require(
                        abs(
                            24 * (time - float(p["alignment_BTJD"]))
                            - float(p["hours_from_alignment"])
                        )
                        < 1e-7,
                        "Hour conversion",
                    )
                    require(
                        abs(1 + float(p["change_ppt"]) / 1000 - float(p["norm_flux"])) < 1e-8,
                        "Flux convention",
                    )
                    i = int(np.searchsorted(t, time))
                    j = min((max(0, i - 1), min(i, len(t) - 1)), key=lambda k: abs(t[k] - time))
                    offset = (time - t[j]) * 86400
                    require(
                        abs(offset) < min(60, int(r["cadence_s"]) / 2), "Ambiguous exposure match"
                    )
                    require(
                        j not in used and pix["quality"][j] == 0, "Repeated or flagged exposure"
                    )
                    used.add(j)
                    links.append(
                        dict(
                            sector=s,
                            trial_cycle=p["trial_cycle"],
                            btjd_tdb=p["BTJD_TDB"],
                            fits_row=int(pix["index"][j]),
                            npz_row=j,
                            offset_s=f"{offset:.6f}",
                        )
                    )
    require(len(links) == len(series), "Unmatched plotted cadence")
    require(native == meta["n_pixel_samples"], "Incorrect pixel count")
    return links


def compare(records, name, tolerance=1e-6):
    expected = load(ROOT / "results/tables" / name)
    require(len(expected) == len(records), f"Row count in {name}")
    for i, (a, b) in enumerate(zip(records, expected)):
        require(set(a) == set(b), f"Column mismatch in {name}")
        for key, value in a.items():
            want = b[key]
            if str(value) == want:
                continue
            if key in (
                "winner",
                "event",
                "tic",
                "dr3",
                "sector",
                "cycle",
                "trial_cycle",
                "model",
                "rank",
                "status",
            ):
                raise ValueError(f"{name}, row {i + 1}, {key} changed")
            if (
                value == ""
                or want == ""
                or not np.isclose(float(value), float(want), rtol=1e-7, atol=tolerance)
            ):
                raise ValueError(f"{name}, row {i + 1}, {key} differs ({value} versus {want})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="Also check the conversion of barycentric times to UTC with Astropy",
    )
    args = parser.parse_args()
    check_files()
    links = pair_cadences()
    compare(links, "cadence_index.csv")
    measurements, maps = aperture.remeasure()
    compare(measurements, "aperture_check.csv")
    with np.load(ROOT / "results/tables/loss_maps.npz", allow_pickle=False) as ref:
        require(set(maps) == set(ref.files), "Map keys changed")
        for key, value in maps.items():
            np.testing.assert_allclose(value, ref[key], atol=1e-7, rtol=1e-6)
    events, fits = retime.run()
    compare(events, "local_timing.csv")
    compare(fits, "timing_summary.csv")
    print(
        f"{ROOT.name}: hashes, {len(links)} matched exposures, {len(maps)} aperture maps and local timing checks passed"
    )
    import forecast

    forecast.check(utc=args.full)
    if args.full and (ROOT / "scripts/localize.py").exists():
        import localize

        scores, _ = localize.run()
        compare(scores, "position_refits.csv", tolerance=0.005)
        print(f"  {len(scores)} position fits checked")
    if args.full and (ROOT / "scripts/ground.py").exists():
        import ground

        tests, cycles = ground.run()
        compare(tests, "ground_scores.csv")
        compare(cycles, "ground_cycles.csv")
        print(f"  {len(tests)} ASAS-SN comparisons checked")


if __name__ == "__main__":
    main()
