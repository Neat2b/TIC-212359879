# Reproduce the TIC 212359879 checks

[Overview](../README.md) · [Methods](methods.md) · [Data guide](../data/README.md)

## Local run

Start in the directory containing this target's `README.md`. Python 3.12 was tested. NumPy is sufficient for the default check. The full plotting, spatial and optional FITS tasks use the [requirements](../requirements.txt). Installation can contact the package index. The analysis itself runs offline.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B scripts/verify.py --full
python -B scripts/aperture.py
python -B scripts/retime.py
python -B scripts/plot.py
```

On Windows use the corresponding Python environment activation command. All generated files go to `build/`, which is ignored by Git. The verifier checks the SHA-256 manifest and recomputes exposure links, fixed apertures, difference maps and local timing. The default run also checks all seven barycentric times per forecast against the paired samples. Full mode checks their UTC conversion with Astropy. Run `python -B scripts/forecast.py` for just the timing check. Offline Earth orientation tables may warn about future dates. Update the timing inputs before planning observations. The rendering can differ with fonts and library versions. [Tested versions](../results/provenance/environment.json) are recorded separately.

The two-star extraction, its position analysis, the alternative searches and the original fit samples are archived inputs. Replaying the projections checks the arithmetic conditional on those inputs. The offline test remeasures the pixels at the fixed windows and fits local centers to the four displayed shallow events.

## Optional comparison with MAST

Use the exact ZIP from the [file inventory](../results/provenance/tess_file_inventory.csv), placing it in `build/archive/s0003.zip` for Sector 3. Run the first command for a local comparison. The second command requests that one cutout from the public MAST service if missing.

```sh
python -B scripts/archive.py --sector 3
python -B scripts/archive.py --sector 3 --download
```

Use `--cache PATH` for a different folder dedicated to this target. Without `--sector` the program checks all 4 products in the inventory. It preserves the native indices, TIME, QUALITY, FLUX and FLUX_ERR for samples within 2.85 durations of any listed center in each sector. A regenerated ZIP or FITS header may change its digest. The array comparison separately reports changes in the selected data.

## Limits

This is a targeted release. It includes the actual selected measurements and repeatable sensitivity tests. To reproduce the original survey from scratch one would also need the full list of observed sectors, the off-window data, original scene and calibration fits, alternative searches, survey-wide null tests and selection history. The TESS inventory here covers only the sectors contributing to this release. The plots and timings cannot be treated as an independent search. No result here is a statistical validation or a mass determination.
