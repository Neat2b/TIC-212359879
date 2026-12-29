# TIC 212359879 · A tentative 16.6-day signal

**Independent archival study** · 29 December 2026 · AI-assisted · Unrefereed

[Light curves](data/photometry.csv) · [Field chart](figures/field.png) · [2027 timing ranges](results/tables/predictions.csv) · [Position fits](figures/positions.png) · [Methods](report/methods.md) · [Results](report/results.md) · [Reproduce](report/reproducibility.md)

## What the TESS images show

Four shallow dips appear about **16.6 days apart** in the field of TIC 212359879. A joint fit gives a **0.24%** loss lasting about **3.5 hours**. The signal is tentative. The available images do not establish which star dimmed or what caused the dips.

TESS observed this field during [Sector 97, an extended observing run from 15 September to 9 November 2025](https://heasarc.gsfc.nasa.gov/docs/tess/sector.html). That 55-day span allowed all four dips to fall in a single observing run. This also means all four share the same detector configuration. When we withheld the predicted times, the proposed shallow matches in 2018 and 2026 fell below our detection criteria.

![Four Sector 97 dips and the mean light curves for TIC 212359879 and TIC 212359877](figures/light-curve.png)

[Four measured events](results/tables/events.csv) · [All 11 tests, including negative results](results/tables/all_tests.csv) · [Calibrated TESS pixels](data/pixels/) · [Data guide](data/README.md)

## Question for observers

Can resolved photometry detect a shallow dip on either star during a new observing season? The brighter neighbor, **TIC 212359877**, lies 28.1″ northeast. The pair is only about 1.3 TESS pixels apart. A fixed-aperture test finds a larger mean loss in the pixel nearest TIC 212359879, but both pixels receive light from both stars. A blended eclipsing binary remains possible.

| Star | J2000 RA | J2000 Dec | V (approx.) | TESS magnitude |
|---|---|---|---:|---:|
| TIC 212359879 | 01:46:16.66 | −16:21:55.1 | 12.86 | 12.11 |
| TIC 212359877 | 01:46:17.74 | −16:21:31.9 | 11.90 | 11.58 |

Measure the two stars separately, keep both out of the comparison ensemble and check other plausible neighbors. Baseline on both sides, UTC timestamps, filter, image scale, seeing and the scatter of each light curve are especially useful. A non-detection is informative only with adequate precision and coverage of the timing uncertainty.

[Field chart](figures/field.png) · [Neighbor list within 150″](results/tables/neighbors.csv) · [Fixed-aperture comparison](report/fixed-apertures.md) · [Difference images and offsets](figures/positions.png)

## Why the timing is uncertain

| Measurement | Estimate |
|---|---|
| Four Sector 97 events alone | 16.60315 ± 0.00283 days |
| Joint depth and duration | 2.38 ± 0.26 parts per thousand, 3.50 ± 0.31 hours |
| Alignment used for the plot | BTJD 3936.85401 + 16.59985385 × cycle |

The plot uses the time reference from a separate fit that included both weak matches. Only the four Sector 97 windows contribute flux to it. BTJD means BJD on the TDB scale minus 2,457,000 days. Neither timing model has a confirmed long baseline.

The [2027 forecast table](results/tables/predictions.csv) illustrates how much the assumed model matters. Take **12 January 2027** as an example.

| Shallow signal model | Median midpoint (UTC) | Conditional 95% midpoint range (UTC) |
|---|---|---|
| Sector 97 alone, resampled trapezoids | 20:48 | 13:39 to 02:41 on 13 January |
| Sectors 97 and 108, resampled trapezoids | 18:32 | 18:01 to 19:10 |
| Six windows, low-eccentricity transit | 17:55 | 17:37 to 18:22 |
| Six windows, alternating binary eclipses | 18:27 | 17:58 to 18:53 |

The narrow ranges depend on one or both weak matches. The [timing methods](report/methods.md) explain why the Sector 97 forecast differs from simply extrapolating 16.60315 days. The table gives **midpoints only**. Allow for the event duration, time before and after the dip, and visibility at your site. No observation is scheduled here.

## Prior reports and deeper events

[Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c) supplied the starting field in a search of 411 entries. Their published Sector 3 epoch has poor coverage. The [shallow sequence and its cross-checks](report/results.md) come from the follow-up analysis. The default TESS Quick-Look Pipeline light curve favors a different period.

Two deeper losses near 1.1% occurred at other phases. The 2018 deep event was reported under the neighbor as [CTOI 212359877.01](https://exofop.ipac.caltech.edu/tess/target.php?id=212359877). The 2025 event lacks a clean baseline on one side. The evidence does not establish a second orbit. See the [source notes](report/sources.md) and [analysis history](research_notes/analysis_history.md).

## Reproduce the checks

Run `python -B scripts/verify.py` with Python 3.12 and NumPy. The verifier checks the file digests, maps the 1,383 plotted measurements to unflagged detector rows and recomputes simple aperture tests, local timing fits and all 96 forecasts from the included timing samples. These are checks at selected times. The [reproduction guide](report/reproducibility.md) explains the limits and the [MAST inventory](results/provenance/tess_file_inventory.csv) gives retrieval links for all four TESS sectors.
