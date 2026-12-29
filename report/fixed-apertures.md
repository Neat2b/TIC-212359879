# Fixed-aperture cross-check    /    TIC 212359879
29 December 2026    /    AI-assisted reanalysis of public TESSCut exposures

These measurements use the same TESS exposures as the source-profile fits. The selected event times were already known. This is a sensitivity test of extraction, with no refit of the period or times. It is not new observational evidence or a blind recovery.

For the four Sector 97 windows, the nearest pixel to 879 loses 2.12 ppt on average, the one nearest 877 loses 0.77 ppt and a 3 × 3 box centered at 879 loses 1.15 ppt. The target pixel dims in each selected window. The larger box contains both central pixels in Sector 97. The stronger dip in the 879 pixel favors that side of the blend. The nearest pixel to 877 also contains some of 879’s light. Neither single pixel isolates one star.

I also included the two tentative times in Sectors 3 and 108, and the gap at the predicted time in Sector 30. They have no weight in the Sector 97 summary. The Sector 108 target pixel loses 0.90 ppt with 0.79 ppt scatter. No attempt to promote either tentative event is based on this check.

How to audit the measurements
------------------------------
[Aperture file inventory](../results/provenance/aperture_sources.csv) lists the original file names and SHA-256 values of uncompressed FITS products. For independent retrieval, the name gives sector, camera, CCD, stamp center and size. The TESSCut service is at https://mast.stsci.edu/tesscut/. Reprocessed products may differ. The files are excerpts of public observations, and the derived series are supplied here for review.

apertures.csv records each mask in zero-based cutout column/row and in physical FITS column/row. At local (0, 0), physical coordinates are (1CRV5P, 2CRV5P) in the PIXELS extension. For these files 1CRP5P and 2CRP5P both equal 1, with unit increments. Check the displayed field alignment before using these coordinates in any other package or newer stamp. A sky mask is not part of the flux aperture.

aperture_sums.csv contains the clean cadences of the listed sectors, in electrons per second after sky subtraction. fits_row_zero_based indexes rows of the PIXELS binary table. Times are the target-corrected barycentric exposure midpoints in TDB minus 2457000. Keep quality zero and finite calibrated fluxes. Sector sets 7, 33 and 87 additionally require positive error estimates. For the sky estimate use a fixed set of the faintest quartile by time-median count rate of pixels at least 3 pixels from the target and, for 879, the bright neighbor. Subtract the median across those sky pixels at each exposure before summing.

fixed_checks.csv contains retrospective box depths for preselected times. For each aperture regress the sky-subtracted count rate against a constant, time and a central box, using only samples within 0.38 duration of the center and baseline samples 0.70–1.50 durations away. Use 3.504 h as one duration. Require at least 60% of expected samples and at least two per region. The loss in ppt is −1000 times the box coefficient divided by the fitted baseline at the center. Blanks mean insufficient coverage. No brightness clipping was used.

control_boxes.csv repeats that calculation every half-duration, excluding centers within 2.1 durations of the selected events in that sector. The scatter in fixed_checks.csv is 1.4826 times the median absolute deviation of the valid control depths. These controls overlap. No p-value or survey false-positive rate follows from their count.

For TRICERATOPS, choose one matching aperture in each sector and make a folded light curve from those sums with an explicit detrending and noise model. Cross-check the neighbor list and coordinate convention in every sector. Account for competing periods and exclude other eclipse families consistently. The main photometry.csv is a separate reduction. Assigning the 3 × 3 mask to that file would misrepresent its dilution.
[TRICERATOPS example](https://triceratops.readthedocs.io/en/latest/tutorials/example.html)
