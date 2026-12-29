"""Verify the selected detector samples against a local or downloaded MAST TESSCut file."""

from __future__ import annotations

import argparse
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def rows(filename):
    with (ROOT / filename).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def extract(filename, record, windows):
    """Preserve native TIME, quality flags, and the unaltered calibrated detector arrays."""
    from astropy.io import fits

    with ZipFile(filename) as z:
        names = [name for name in z.namelist() if name.endswith(".fits")]
        if len(names) != 1:
            raise ValueError("Expected a single TESSCut FITS member")
        content = z.read(names[0])
    sector = int(record["sector"])
    with fits.open(BytesIO(content), memmap=False) as hdus:
        primary, hdu = hdus[0].header, hdus[1]
        for key in ("sector", "camera", "ccd"):
            if int(primary[key.upper()]) != int(record[key]):
                raise ValueError(f"Unexpected {key} in {names[0]}")
        if hdu.header["TIMESYS"] != "TDB" or hdu.header["BJDREFI"] != 2457000:
            raise ValueError("Unexpected time system")
        if hdu.header["TUNIT5"].lower() != "e-/s":
            raise ValueError("Unexpected pixel units")
        time = hdu.data["TIME"].astype("f8")
        mask = np.zeros(time.size, bool)
        for win in windows:
            if int(win["sector"]) == sector:
                half_span = 2.85 * float(win["duration_h"]) / 24
                mask |= np.abs(time - float(win["center_btjd"])) <= half_span
        index = np.flatnonzero(mask)
        output = {
            "index": index.astype("i4"),
            "time": time[index],
            "quality": hdu.data["QUALITY"][index].astype("i4"),
            "flux": hdu.data["FLUX"][index].astype("f4"),
            "flux_err": hdu.data["FLUX_ERR"][index].astype("f4"),
        }
        width = int(record["width_px"])
        if output["flux"].shape != (len(index), width, width):
            raise ValueError("Cutout dimensions changed")
    return output, sha256(content).hexdigest(), names[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=ROOT / "build" / "archive")
    parser.add_argument("--sector", type=int, help="Verify one sector only")
    parser.add_argument("--download", action="store_true", help="Fetch missing ZIPs from MAST")
    args = parser.parse_args()
    inventory = rows("results/provenance/tess_file_inventory.csv")
    windows = rows("data/windows.csv")
    checked = 0
    for record in inventory:
        sector = int(record["sector"])
        if args.sector is not None and args.sector != sector:
            continue
        source = args.cache / f"s{sector:04d}.zip"
        if not source.is_file() and args.download:
            url = record["mast_url"]
            parts = urlparse(url)
            if (
                parts.scheme != "https"
                or parts.hostname != "mast.stsci.edu"
                or parts.path != "/tesscut/api/v0.1/astrocut"
            ):
                raise ValueError("Expected MAST TESSCut URL")
            source.parent.mkdir(parents=True, exist_ok=True)
            with urlopen(url, timeout=180) as response:
                raw = response.read(150_000_001)
            if len(raw) > 150_000_000:
                raise ValueError("Unexpectedly large response")
            with ZipFile(BytesIO(raw)) as z:
                if z.testzip() is not None:
                    raise ValueError("Damaged ZIP")
            source.write_bytes(raw)
        if not source.is_file():
            raise SystemExit(f"Supply {source.name} under --cache, or use --download")
        actual, digest, _ = extract(source, record, windows)
        with np.load(
            ROOT / "data" / "pixels" / f"s{sector:04d}.npz", allow_pickle=False
        ) as expected:
            for key, value in actual.items():
                np.testing.assert_array_equal(value, expected[key], err_msg=f"S{sector} {key}")
        same = digest == record["sha256_fits"]
        print(f"S{sector}  {len(actual['time'])} matching cadences  FITS byte match: {same}")
        checked += 1
    if not checked:
        raise SystemExit("Requested sector is outside this sample")


if __name__ == "__main__":
    main()
