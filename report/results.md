# TIC 212359879 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The four shallow windows span 18 September to 7 November 2025. A joint fit gives **2.38 ± 0.26 ppt** and 3.50 ± 0.31 hours. A fixed-template comparison gives 2.36 ± 0.34 ppt. Odd and even estimates are 2.65 ± 0.51 and 2.13 ± 0.47 ppt, just two events each. A faint binary with a 33.2-day orbit fits as well under some extractions.

The proposed 2018 and 2026 shallow events missed the detection criteria when their expected times were withheld. In Sector 30 the projected event has no clean central measurements. The 2018 and 2025 **deep** losses near 1.1% occur at other phases. Sector 97 has a one-sided baseline at the deep loss. Fitting or masking that event allows the short spacing to persist. There is no secure second orbit.

The four fitted positions fall on the side of the target toward the brighter TIC 212359877, each within its individual scatter scale. A registration or profile error shared by a single sector can create that pattern. The central pixel nearest TIC 212359879 has the larger mean shallow dip, but each pixel contains light from both sources. A blended binary remains possible.

[All 11 tests](../results/tables/all_tests.csv) · [Fixed-aperture results](fixed-apertures.md) · [Four position fits](../figures/positions.png)

## Does the result survive a different search?

| Test | Result |
|---|---|
| [Four equally spaced dips](../results/tables/four_event_search.csv) | With the deep event left in, the highest minimum score across four events occurred in this field at 16.5972 days. The trial width was 5 hours. |
| [Box search on the fitted target flux](../results/tables/box_search.csv) | The strongest period was 20.5225 days with the deep dip untreated. Fitting that dip or excluding it gave 16.605 days. |
| [Quick-Look Pipeline photometry](../results/tables/qlp_search.csv) | The default detrended light curve favored 14.4525 days. None of 18 combinations of star, aperture and cleaning method put the four-event sequence first. |
| [Single events with the times withheld](../results/tables/withheld_times.csv) | The proposed shallow events ranked 56th in Sector 3 and second in Sector 108. Their scores of 1.71 and 4.65 fell below the required 6. The previously reported deep event in Sector 3 passed. |

The Sector 108 match is suggestive. The Sector 3 search had little sensitivity to shallow signals. These tests reuse the same observations, and several were designed after inspecting the four dips. They do not give a survey-wide false-alarm rate. Details are in the [methods](methods.md).

### All displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2025-09-18 | 97 | 0 | 3936.854010 | 2.03 | 0.83 |
| 2025-10-04 | 97 | 1 | 3953.453864 | 2.41 | 0.85 |
| 2025-10-21 | 97 | 2 | 3970.053718 | 2.17 | 0.56 |
| 2025-11-07 | 97 | 3 | 3986.653572 | 2.78 | 0.63 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 4 of 4 plotted windows. Median losses are 2.20 ppt in the nearest pixel and 1.16 ppt in the 3 × 3 box. Positive loss occurs in 4 and 4 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

The comparison of the four Sector 97 events alone gives 16.60315 ± 0.00283 d. A separate six-event alignment uses BTJD 3936.85401 + 16.59985385 × cycle. It relies on two weak matches. It is supplied only to locate the original windows and cannot support a precise prediction. The two numbers describe different fits.

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 4 | 16.6089351 | 44.2 |
| 20% | 4 | 16.6062778 | 33.6 |
| 30% | 4 | 16.6036499 | 28.3 |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

A new season with independently timed events would be the most useful test. The prediction file preserves alternative shallow and deep models. These are conditional planning examples. Use fresh timing fits before allocating telescope time.

Look for a shallow loss on both stars with separate, stable apertures. Require new data to support any long-baseline timing solution.
