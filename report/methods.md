# TIC 212359879 · Methods

[Results](results.md) · [Data guide](../data/README.md) · [Reproduction](reproducibility.md)

## Sample and main measurement

This field was selected during a follow-up of the 411 single events in [Roth et al. (2026)](https://doi.org/10.3847/1538-4365/ae5b6c). Selection used the original event times and subsequent inspections. The released excerpts are conditional on that work. Counting apparent detections in these excerpts cannot estimate completeness or the rate of false positives in the parent sample.

Calibrated 15 × 15 TESSCut images were fit over the clean segment nearest each event within ±0.40 days. The pixel model uses an exposure-integrated 3.504-hour trapezoid, a linear trend and two external pixel modes. Two stellar profiles and a sky plane are fitted simultaneously. The two light curves have correlated errors. The plotted series includes only the four shallow Sector 97 events.

The data come from calibrated NASA TESS full-frame image cutouts. The TESSCut TIME column carries the archive's original barycentric correction. The main reduction uses target-specific timing. The [cadence index](../results/tables/cadence_index.csv) links the two clocks. Pixel indices are zero-based inside the cutout. Reusing the same TESS observations across extractions tests systematics but adds no new observations.

## Simple pixel check

[aperture.py](../scripts/aperture.py) rounds the nominal target to the nearest pixel, forms both that pixel and a centered 3 × 3 sum, and uses native timestamps for a check requiring no spacecraft ephemeris. Keep unflagged, finite frames within 1.5 durations. Fit the baseline in the flanks beyond 0.70 durations and a box inside 0.38 durations. Require at least two exposures and 60% of nominal sampling in each region. Estimate background at each time from the faintest quartile of outer pixels at least three pixels from the rounded center, ranked by the baseline median. Fit a constant, slope and core indicator to each pixel, with the same temporal weights.

Divide the total fitted loss in an aperture by its baseline intercept. Report positive values for dimming. These are direct aperture contrasts. Different masks, contamination and background estimates change the fractional loss. The saved detector maps use electrons per second, without motion corrections.

The [fixed-aperture comparison](fixed-apertures.md) uses a separately defined sky mask and longer time series. It provides an additional check on blending.

## Local timing check

[retime.py](../scripts/retime.py) uses the detrended, displayed photometry. For fixed total duration it tests ingress fractions of 0.1, 0.2 and 0.3, with symmetric egress. Each exposure averages 11 substeps. At 351 possible shifts across ±0.35 durations, fit a constant, a slope and a nonnegative eclipse depth. Omit maxima at the boundary and zero-depth cases from an unweighted straight-line fit of center against adopted integer cycle. This tests the effect of profile choice inside a chosen window. The original measurements already used information about the interval and profile.

## Neighbor checks

The [field list](../results/tables/neighbors.csv) uses the approximate 150″ planning radius in the [TFOP SG1 guidance](https://astrodennis.com/TFOP_SG1_Guidelines_Latest.pdf#page=11). For a presumed target loss D and a T-magnitude difference ΔT, the comparison depth is approximately D × 10^(0.4 ΔT). The planning allowance subtracts 0.5 mag from ΔT. These values are first-pass estimates for equal throughput. Filter, detector response, unresolved light and the actual aperture change the calculation. A highlighted star has not been cleared.

For resolved follow-up, measure the nominal source and plausible neighbors separately with independent comparison stars. Document the clock convention, cadence, filter, image scale, seeing, aperture, baseline and per-star sensitivity. A flat neighbor with inadequate precision is inconclusive. Resolving the source still leaves stellar and substellar interpretations to test.

## Alternative searches

The [four-event search](../results/tables/four_event_search.csv) compared this field (H32) with 32 other fields on a 20-minute grid in starting phase and period. The grid started at 1.5 days. Each of the four centers required 217 consecutive quality-zero samples. Local linear trends and exposure-integrated trapezoids with widths of 2, 3.5 and 5 hours were tested. The score is the smallest of four depths scaled to empirical scatter for that field and width. Maximizing it limits the influence of a single large dip. Sign +1 searches for losses and −1 for brightenings. The trial width and spacing optimize that statistic. The separate profile fit gives the quoted duration.

For the [target box search](../results/tables/box_search.csv), compare the positive-sign rows with clipping held fixed. `none` leaves the deep dip untouched, `mask` excludes it and `forward_free` fits it. The default [MIT Quick-Look Pipeline](https://archive.stsci.edu/hlsp/qlp) comparison uses DET_FLUX. The [QLP record](../results/provenance/qlp.json) lists retrieval URLs, checksums and the search grid.

In the [single-event test](../results/tables/withheld_times.csv), each source was searched separately in Sectors 3 and 108. The retained lists were ranked before comparison with the trial ephemeris. We matched within ±0.073 days of each predicted center. Where no peak fell inside, the table reports the nearest peak and sets `primary` to false. `ranks` denotes losses and `inverted` the opposite sign. A score of at least 6, coverage of the signal and both flanks, consistent signs in the core and blended aperture, and artifact checks were required. Scores were rescaled for local residuals and observed scatter by template. They have no direct interpretation as planetary probabilities. The tables report results of the original searches. The supplied scripts do not repeat those searches.

## Timing projections

The [forecast script](../scripts/forecast.py) propagates paired epoch, spacing, odd-cycle offset and contact times from [21,872 saved samples](../data/timing_samples.npz). The draws preserve correlations within each fit. Models are kept separate and have no assigned probabilities.

* The two trapezoid solutions each use 1,536 resamples of the selected windows. One uses only Sector 97, the other also includes the weak Sector 108 match. The Sector 97 resampled periods have a median of about 16.60437 days. The 16.60315 ± 0.00283 days in the overview comes from a different review of the four events.
* The low-eccentricity transit and alternating-eclipse models each use 2,400 joint draws and assume both weak extensions are real. For the binary, consecutive events are separated by half the orbital period with a timing offset added on odd cycles. Both models use contact offsets from the projected orbit.
* The deep-event fit uses 14,000 samples with 55 cycles assumed between the two losses. Other cycle counts remain possible. The first shallow cycle is anchored to Sector 97 and the first deep cycle to Sector 3, both indexed from zero.

Within each row the projected center is epoch + cycle × step + (cycle modulo 2) × odd offset. Add the corresponding contact offsets before taking percentiles. The [table](../results/tables/predictions.csv) uses medians and marginal 2.5th and 97.5th percentiles. These conditional ranges omit model choice, false matches and unforeseen timing variations. Combining marginal contact bounds does not give a joint coverage guarantee.

The conversion from BTJD to UTC used the JPL DE440s ephemeris and La Silla as a reference point (longitude −70.73°, latitude −29.25667°, elevation 2,347 m). The offline check uses Astropy’s built-in ephemeris and approximate 2027 coordinates. The reference position is a convention for the light-travel correction. No altitude, darkness, weather or access requirement is tested by this table. Refresh Earth orientation and leap-second information before observing.
