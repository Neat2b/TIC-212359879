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
