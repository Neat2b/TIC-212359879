# TIC 212359879 · A tentative 16.6-day sequence in the TIC 212359879 field

**Exploratory field study** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

Four shallow losses about 16.6 days apart appear in Sector 97. They are distinct from two deeper events in this blended field. The connection to other years is weak. This is a separate exploratory case.

This field was selected from [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The published time is distinct from the shallow series. The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![Four selected shallow dips in one sector. Two proposed extensions fail a time-blind test.](figures/light-curve.png)

[Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png) · [Positions](figures/positions.png)

## Question for review

Can a search performed without the proposed times recover shallow events in another sector, and can it distinguish the two stars 28″ apart?

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 01:46:16.66 -16:21:55.1 |
| T magnitude / approximate V | 12.11 / 12.86 |
| Gaia DR3 source | `5142488145934316928` |
| Selected TESS windows | 4 across 1 sector |
| Spacing from four Sector 97 events | 16.60315 ± 0.00283 days |
| Separate six-window alignment | BTJD 3936.85401 + 16.59985385 × cycle |
| Approximate full duration | 3.50 hours |
| Fractional loss | ≈0.24% · four-event sector 97 fit |
| Interpretation | Sector 97 only · tentative |

Use the six-window line only to reconstruct the plot. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. A stellar eclipse or blended source remains possible.

## Follow-up

A new season with independently timed events would be the most useful test. The prediction file preserves alternative shallow and deep models. These are conditional planning examples. Use fresh timing fits before allocating telescope time.

[Conditional forecast table](results/tables/predictions.csv) · [Neighbor measurements to plan](results/tables/neighbors.csv) · [Full interpretation](report/results.md)

## Reproduce the checks

With Python 3.12 and NumPy installed, run `python -B scripts/verify.py` from this directory. It checks the released files, matches each plotted exposure back to the detector and repeats the aperture and timing calculations. The [reproduction guide](report/reproducibility.md) covers additional tests and the limits of what the data support.

| Directory | Contents |
|---|---|
| [data](data/) | Selected time series, calibrated TESS pixel excerpts and a data dictionary |
| [figures](figures/) | Light curves and field diagnostics |
| [report](report/) | Scientific interpretation, methods, sources and reproduction instructions |
| [research_notes](research_notes/) | Decisions, failed checks and attribution |
| [results](results/) | Measurement tables and archive provenance |
| [scripts](scripts/) | Offline tests and an optional MAST comparison |
