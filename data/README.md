# Data guide · TIC 212359879

[Overview](../README.md) · [Methods](../report/methods.md) · [Archive products](../results/provenance/tess_file_inventory.csv)

## Photometry

[photometry.csv](photometry.csv) contains 1,383 selected exposures in 4 windows. `BTJD_TDB` is barycentric Julian date on TDB minus 2,457,000 days. `alignment_BTJD` is the adopted center. `hours_from_alignment` measures the difference in hours. `trial_cycle` depends on the assumed spacing. `norm_flux = 1 + change_ppt / 1000`. A dimming has negative change. Estimated loss in the results tables is positive for dimming. One ppt is 0.1%. Preserve all long identifiers as strings.

[windows.csv](windows.csv) lists 11 extraction windows, their roles and nominal center coordinates in zero-based cutout pixels. The [pixel excerpts](pixels/) have 3,351 native exposures in 4 sectors, including flags and original backgrounds. `sNNNN.npz` contains `index` (zero-based row in the FITS table), `time` (native TIME in BTJD), `quality`, `flux` and `flux_err`. Both cubes are indexed as exposure, row, column. Units are electrons/s. Overlapping windows share exposures. No pickle deserialization is needed.

[aperture_sums.csv](aperture_sums.csv) gives the full clean-sector aperture sums in electrons/s for the masks in the [fixed-aperture note](../report/fixed-apertures.md). These reductions share the TESS exposures.

[all_tests_photometry.csv](all_tests_photometry.csv) includes available overlapping light curves for the broader set of tests. The column tagged other refers to TIC 212359877. Stellar estimates are correlated.

## Results tables

| File | Interpretation |
|---|---|
| [all_tests.csv](../results/tables/all_tests.csv) | Full record of the 11 tested timings including poor coverage, mismatches and deep events. Local depth divided by its error is conditional on the chosen time. |
| [aperture_check.csv](../results/tables/aperture_check.csv) | Native-cadence, local-sky check. Sample counts, coverage status and fixed-window losses in ppt with baseline fluxes in electrons/s. Empty values indicate failed coverage or nonpositive baseline. |
| [apertures.csv](../results/tables/apertures.csv) | Fixed-aperture and sky masks in detector and cutout coordinates. See the fixed-aperture note. |
| [cadence_index.csv](../results/tables/cadence_index.csv) | Link from plotted BTJD to zero-based TESSCut FITS row and NPZ row. offset_s equals target-corrected time minus the archive time in seconds. |
| [control_boxes.csv](../results/tables/control_boxes.csv) | Fixed sums in translated windows. Reference time in BTJD, losses in ppt. |
| [difference_maps.csv](../results/tables/difference_maps.csv) | Original contrast at each native detector pixel divided by its scatter scale. Sky offsets in arcseconds. Positive scaled loss indicates dimming. |
| [events.csv](../results/tables/events.csv) | Per-window times, selected cadence count, nominal cadence in seconds, signed depth and local scatter scale in ppt. The measurement column identifies the estimator. |
| [fixed_checks.csv](../results/tables/fixed_checks.csv) | Longer-series fixed-aperture test by sector and aperture, with coverage and scatter estimates. Uses a different background selection from aperture_check.csv. |
| [local_timing.csv](../results/tables/local_timing.csv) | Local, fixed-duration trapezoid comparison by ingress fraction. Contains the initial center, shift in minutes, fitted BTJD, loss in ppt and boundary flag. |
| [loss_maps.npz](../results/tables/loss_maps.npz) | One array per usable simple aperture test. Keys are event names. Values are fitted missing light in electrons/s, in detector order. |
| [neighbors.csv](../results/tables/neighbors.csv) | TIC field list within approximately 150″. J2000 and approximate 2027 positions are in degrees. The RMS and disposition fields are blank or unmeasured planning fields. No neighbor is cleared. |
| [positions.csv](../results/tables/positions.csv) | Sky offsets of the fitted deficit and the marked neighbor relative to the target. Values in arcseconds. The scatter definition is specific to this reduction. |
| [predictions.csv](../results/tables/predictions.csv) | Selected conditional forecasts through 2027. Start, center and end are UTC rounded to minutes. The underlying barycentric midpoint preserves more digits for calculation. Cycle labels are model-specific. Reference model is a planning flag. |
| [timing_summary.csv](../results/tables/timing_summary.csv) | Equal-weight regression of local centers against assumed integer cycles. Residual RMS is omitted for exactly two centers. |

The [analysis manifest](../results/provenance/analysis_manifest.json) records the published starting event, working parameters, counts and coordinate conventions. The [archive inventory](../results/provenance/tess_file_inventory.csv) supplies public MAST requests and the original ZIP and FITS checksums. Look up each sector within its own target directory.

## Forecasts and search checks

[timing_samples.npz](timing_samples.npz) contains five numeric arrays, `s97`, `s97_108`, `low`, `binary` and `deep`. Each row is a joint sample. The seven columns give epoch (BTJD), event step (days), odd-cycle offset (days), then signed first and last contact offsets for even cycles and for odd cycles (days). Read with `numpy.load(..., allow_pickle=False)`. [forecast.py](../scripts/forecast.py) maps these keys to the table.

[predictions.csv](../results/tables/predictions.csv) has 22 successive shallow cycles under four hypotheses plus eight trial deep events. Each unqualified start, mid or end is a median. Suffixes `p025` and `p975` give marginal percentiles 2.5 and 97.5. UTC values are rounded to a minute. BTJD values preserve precision for numerical checks. `draws` counts the samples reused across cycles within each model. `reference_model` marks an example for planning only. See the [timing methods](../report/methods.md).

The [withheld-time matches](../results/tables/withheld_times.csv), [four-event grid](../results/tables/four_event_search.csv), [target box search](../results/tables/box_search.csv) and [QLP comparison](../results/tables/qlp_search.csv) record additional search results. Epochs and centers are BTJD, periods are in days, and durations are in days unless labeled in hours. In the four-event table `t0` through `t3` locate the four centers and `z0` through `z3` give the four individual scores. The [methods](../report/methods.md) explain the selection, units and limits.
