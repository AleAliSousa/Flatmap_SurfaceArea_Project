# Boundary placement and measured area

[Compare the 16 edits](index.html) · [Changes in area and specimen means](changes.csv) · [45 visual checks](inspected.csv) · [All 1,986 sensitivity tests](sensitivity.csv)

These are proposed corrections to **already measured fields**. The source studies, project measurements, specimen means and the 34 open regional guides remain unchanged. The 16 revised contours come from 13 maps in seven papers. All 16 are inputs to existing specimen means. The area values are estimates in the coordinates of each published map.

## What to inspect first

- **Krubitzer & Kaas (1990), Fig. 13, case 87-16.** The fine lower PV/IG line is visible above the thicker lateral fissure edge. Following that arc reduces the area from 15.570 to 14.485 mm². The same map has a separate dashed correction to the tip of area 2.
- **Krubitzer et al. (1995), Fig. 23, echidna E2.** The legend places auditory cortex among the somatosensory representations. The thick boundary dashes are distinct from the round sites above them. The area changes from 6.494 to 5.762 mm². Interpolation between dashes is still needed. Treat this as an estimated envelope.
- **Krubitzer & Kaas (1990), Fig. 16, case 87-25, SII.** Hold the current 7.798 mm² value for review. The mask covers an irregular enclosed space and misses part of the dashed outline below area 3b. The Fig. 16 caption refers back to Fig. 12. Its line conventions do not identify that space as lost tissue. No alternate value was calculated. In contrast, the opening in Fig. 23 is excluded in its binary mask. The viewer shows both the guides and the pixels counted.
- **Beck et al. (1996), Fig. 16, case 93-88.** The S1 and SR edits share a single divider. Different views of S1 already disagree. This local adjustment does not establish which view best estimates its area.

## Reading the comparison

Open index.html locally. Choose a field, use the buttons for the three bends in Fig. 19 of Krubitzer et al. (1993), or click a panel to enlarge it. Source crops are grayscale and retain the original pixel grid. The colored outlines are the saved polygons. The mask option shows the actual ImageJ selections after tissue clipping. Full-map context is available for every edit. Figs. 13 and 21 of Krubitzer & Kaas (1990) and Fig. 16 of Beck et al. (1996) each have two revised fields.

The 11 solid-line changes and five changes involving estimated dashes are labeled by the edited portion. This classification says nothing about the certainty of other parts of a perimeter. Printed boundaries, recording sites and anatomical estimates have different meanings. No missing border was imported from another specimen.

## Review coverage

The screen used 465 views with 2,022 existing selections including 36 whole outlines. It tested all 1,986 other masks and compared same-map overlaps. The project source images, region definitions and masks were checked against the working copies. The 457 regional inputs to specimen means were prioritized. Visual checks covered the 24 longest runs away from local contrast among those inputs, the 20 highest one-pixel sensitivities and one additional neighbor sharing an edited line. The 45 decisions are in inspected.csv. Other entries labeled Screened had automated tests only in this pass.

At fixed scale, one cross-shaped erosion or dilation uses the mask pixel and the four horizontal and vertical neighbors. The mask is padded with zeroes. Growth can extend past the crop or tissue, so the test is a geometric stress test. The denominator is the current binary pixel count. Use the larger of the inward and outward percentages. The median was 3.395% among the 457. Of these, 135 reached 5% and 20 reached 10%. High sensitivity is common for narrow or small areas. It does not imply a tracing error. Uncalibrated fields have pixel counts and percentages only. Baseline fractional area is retained separately from native binary area. These shifts are not confidence intervals.

## Measurement and verification

- changes.csv retains the project row ID, case, view, calibration and unrounded areas. The hypothetical mean replaces the indicated view within the same paper, species, specimen and label. The list of usable views and denominator are fixed. All 16 original means were independently reproduced. No individual map or animal was added. Cross-publication identifications remain as in the project.
- Original per-study conventions were preserved. The two 1990 maps use 3× sampling and the original binary tissue mask. The other maps use 4× sampling, with fractional outline clipping where specified. Fractional pixel counts are multiplied by the squared millimeters per pixel. All original binary masks matched pixel for pixel before editing. Baseline fractional counts reproduced to within 0.001 pixel². The package includes a second calculation in scripts/verify.py. Run with --sample 4 under Pillow 10.3 and --sample 3 under Pillow 13. Library versions can affect subpixel rounding.
- checks.csv uses the original scan grid. For each rectangle it counts binary contour samples more than five pixels from local contrast. Contrast is a 3 × 3 morphological gradient of at least 28 in any RGB channel after a 3 × 3 Gaussian blur with sigma 0.6. The 11 solid edits reduced this count from 229 of 6,617 to 0 of 6,627. The five involving dashes went from 196 of 2,009 to 75 of 1,928. The counts include other portions of the same outline in the review rectangle. Dashes naturally leave gaps. This diagnostic cannot distinguish anatomical boundaries from text or dots.
- No revised polygon had a proper self-crossing. contacts.csv reports nonzero contacts for the revised fields against their neighbors before and after editing. Thin shared raster edges can count in both masks. No intersection survived a 5 × 5 square erosion for the revised fields. Do not sum adjacent measurements as a union without resolving boundary pixels. overlap_audit.csv records all nonzero original pair contacts between inputs to means. Ten retained interior overlaps involve either S1 and its subdivisions in Catania & Remple (2002) or PV and Aud in Beck et al. (1996), Figs. 16–17. These were preserved.

## ImageJ and Fiji

Open imagej, then the study and map folder. Load source.tif in Fiji. It contains only the proposed selections in its overlay. Use Overlay to ROI Manager for editing, or open RoiSet.zip against the same unmodified image with the overlay hidden. Masks.tif.zip has one binary plane per proposal. The JSON contains original and proposed polygons, clipping information, calibration and hashes of the project inputs. The original project files are separate. Avoid replacing a complete map folder with this subset.

ImageJ 1.54p reopened the TIFF, overlay, ROI ZIP and mask stack. The source pixels, calibration and all 16 binary selections were checked. imagej_measurements.tsv compares the binary areas with the proposed fractional areas. Its original_fractional_pixels column is the fractional input to the ImageJ exporter, which is the proposed area. See changes.csv for the original and proposed study values. The threshold for including a native mask pixel is at least 50% coverage.
