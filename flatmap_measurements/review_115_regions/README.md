# Review of 115 cortical boundaries

[Interactive comparisons](index.html) · [Printable comparisons](comparisons.pdf) · [115 decisions](decisions.csv) · [Area changes](changes.csv) · [Seven holds](holds.csv) · [ImageJ files](imagej/)

These 115 observations are the regional inputs to specimen means at ranks 21–135 of the previous sensitivity review. One observation is one label on one map. All had an area response of 5% to less than 10% to one step of erosion or dilation of the original binary mask. The selection criterion was the larger percentage change at fixed scale, using the four nearest horizontal and vertical neighbors. A large response is common in narrow fields and does not diagnose an error.

## Decisions

Each source and its overlay were inspected at enlargement, using the printed legend, surrounding regions and the measured mask. The review covers 21 views from four papers. Krubitzer & Kaas (1990) supplied 91 observations, Krubitzer & Kaas (1993) supplied 19, Krubitzer et al. (1997) supplied one and Luethke et al. (1988) supplied four. Each row in decisions.csv gives the study, source page, case, region, calibration, legend conventions, decision and reason. Open index.html locally to search or filter. Click the image to enlarge it, toggle the overlay or see its location on the full map. The PDF begins with the new edits, followed by the linked MT edge, the previous proposals, the holds and the retained fields.

| Decision | Count | Interpretation |
|---|---:|---|
| New correction | 23 | A revised polygon and an editable selection are provided. |
| Earlier proposal | 2 | Ranks 66 and 95 are the same DM and DI proposals already recorded for Fig. 21. Their masks were matched pixel for pixel. Count each once across reviews. |
| Retained | 83 | The existing geometry was supported or no more exact local path could be defended. Short gaps can remain uncertain. |
| Hold | 7 | Review the original area before using it as an isolated or complete field. No substitute value was assigned. |

**The source datasets, project measurements and analysis tables remain unchanged.** The separate review contains no new closures of the 34 open regions. The earlier SII concern in Fig. 16 of Krubitzer & Kaas (1990) was in the top 20 and remains a separate issue.

## Priorities

- **Rank 35.** In galago 88-11, Fig. 24 of Krubitzer & Kaas (1990), the former SII guide followed a dashed line crossing SII and PV. The dashed field margin continues toward 3b. The proposed area changes from 3.469 to 5.110 mm². The thin dashes still indicate an estimate. Review this case with adjacent PV at rank 75.
- **Rank 38.** In owl monkey 89-58, Fig. 6 of Krubitzer & Kaas (1993), the former DM contour excluded much of the injection. The new line follows the margin with 18 and the lower contact with DI. The proposed area changes from 20.257 to 26.741 mm². Short obscured stretches are interpolated along the visible approach and exit.
- **Rank 113.** The new MST contour in Fig. 21 of Krubitzer & Kaas (1990) follows the visible MT rim between patches of tracer. MT has the same revised edge in reverse. This companion observation at rank 186 falls outside the 115. Open it from rank 113. Consider the two together to avoid double counting tissue.
- **Holds.** All seven come from Krubitzer & Kaas (1990). In Fig. 14 the upper DI limit and part of the FEF rim are missing. In Fig. 16 an internal 3b loop has uncertain meaning and the ventral return of area 18 cannot be followed. Label interrupts the upper MST arc in Fig. 17. In Fig. 22 the upper FV edge is absent and the compartment marked M has no partition separating UZ. The holds list identifies each case. The status is a recommendation within this review.

## Limits and measurements

Of the 23 new edits, 12 involve estimated lines, three involve interrupted strokes, three follow solid edges and five refine the inner edge of thin strokes. Ten new edits change the measured area by at least 5%. This count uses the difference between the current and revised contours. The 12 estimated borders preserve the uncertainty between printed dashes. No geometry was transferred between animals. A local correction does not certify the entire surrounding field.

For the five inner-edge adjustments in the 1993 study, the saved integer paths were slightly inside the fine stroke. The adjustment uses local profiles sampled normal to the contour from white field interior toward the nearest ink. The first transition below 135 on an 8-bit grayscale image was interpolated in the 0.05-pixel profile samples, with displacements limited to the neighborhood of the old path. Unclear profiles kept the old route. A small interruption on rank 135 was followed along the adjacent curve. The reported precision is computational. It cannot increase the resolution of the source.

The original clipping, scale and fractional coverage rules are retained. The 1990 figure polygons are clipped to the binary tissue mask. Other maps with outlines use fractional clipping. ImageJ counts native pixels at half coverage or greater, so ImageJ areas can differ slightly from the supersampled CSV areas. Proposed means keep all existing usable views and replace only the indicated measurements in this review. Earlier proposals on other views remain separate. The current means and areas are retained as reference values. A missing proposal appears as NA. No animal or view was added to the analysis.

## Verification and files

- checks.csv contains all 115 observations and the companion. The fractional baselines were reproduced and every original binary mask matched. The candidate polygons were checked for proper self-crossings. contacts.csv reports pairwise raster contacts involving proposed areas. No revised intersection survived erosion with a 5 × 5 square. Thin shared pixel edges can remain. Measure a union directly if combining adjacent fields.
- changes.csv contains 26 proposals on 13 maps including the two earlier proposals and the companion. Use the row identifier to reconcile them with the study tables. The review is a subset. Keep the complete original map folders.
- Each subfolder under imagej contains a calibrated source.tif with only the candidate overlay, RoiSet.zip with editable selections, Masks.tif.zip in the same order, and rois.json with both versions and original file hashes. The 1990 maps also include tissue.png. Open source.tif in ImageJ and copy the overlay to the ROI Manager, or use the selection ZIP with the overlay hidden.
- ImageJ 1.54p reopened the calibrated images and verified overlay, selection and mask pixels for all 26 cases. The original_fractional_pixels column in imagej_measurements.tsv refers to the proposed fractional input to the exporter. The changes table gives the baseline and proposed measurement side by side.
- scripts/verify.py reproduces both fractional areas and checks the exported masks. Use --sample 3 under Pillow 13 and --sample 4 under Pillow 10.3 with NumPy to reproduce the study rasterizers. Minor rounding differences are possible between library versions. The ImageJ export and read-back code is in scripts/ImageJIO.java.
