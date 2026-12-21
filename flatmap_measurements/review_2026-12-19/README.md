# Cortical flatmap tracing review · 19 December 2026

[Compare the tracings](index.html) · [Area changes](area_changes.csv) · [Review queue](remaining_review.csv) · [All 48 papers](papers.csv) · [All page and view thumbnails](overview/README.md)

**76 contours were redrawn, 46 regional tracings were added and one obsolete selection was retired.** The changes affect 45 views from 16 publications. Nine of the redrawn contours are Burman drafts that remain rejected. The new maps add no independent animals.

Open the comparison in a browser. Choose a view and a region to zoom to the change. Switch between the printed image, the prior line and the current line. Hold Space to hide the lines and drag to pan. The comparison uses the actual masks. [Sheet 1](revised_1.jpg) and [sheet 2](revised_2.jpg) show the affected areas in order. The retired view has no active contour.

## Scope and omissions

The review covered the active datasets from the primary, recommended and motor-cortex reference queues. It screened 1,057 PDF pages and all 461 prior views at overview size, then examined suspect margins and additions at higher magnification. The native-resolution perimeter check included color figures and clipped tissue. Individual enlargement of every perimeter segment and independent anatomical validation remain outside the evidence of this review.

The [inventory](figure_inventory.csv) contains 723 figure or panel entries and covers 632 numbered figures across the papers. The [numbering check](number_check.csv) found no gaps. The [page index](pdf_pages.csv) lists one-based PDF pages, saved views and figure references extracted from text. A mention may refer to another publication, a supplement, or a misread caption. A complete number sequence can still omit panels and boxed illustrations. This review covers the supplied main papers. Supplements absent from those files and background bibliography entries are outside the count. Remple Figure 3 has a caption on PDF page 4 and its plate on page 5.

| Added material | Source and interpretation |
| --- | --- |
| 22 regional tracings | Luethke et al. (1988), Figures 1 and 2. The main maps accompany previously saved insets. Each uses its own 1 mm bar. Cases 85-21 and 85-43 recur in Figures 7 and 9. The unresponsive zone stays outside S-I and the combined temporal territory stays together. |
| 7 comparative tracings | Krubitzer (1995), Figure 1 and Box 3B. Two combined echidna regions, three squirrel occipitotemporal subdivisions and the marmoset VI and AI drawings. The marmoset map has a 2 mm bar. These drawings are excluded from animal means. |
| 17 nested tracings | Catania et al. (1999), Figures 3–6, 9 and 13. Four nose, six mouth and seven trunk or limb compartments fall inside the combined S1+S2 masks. Summing the parent and these subdivisions would count the same tissue twice. The dashed S1/S2 transition remains unresolved. |

The four new views are the two Luethke main maps, the echidna and the marmoset. Other additions use existing views. Of 465 saved views, 403 have regional masks and 62 preserve source images only. The 1,952 regional masks include drafts. There are also 36 separate outlines.

## Anatomical corrections

| Paper | Figures | What changed |
| --- | --- | --- |
| Beck et al. (1996) | 8, 9, 15 | Shared the printed S2/PV separator across labeling and recentered the white S2 edge on the darkfield section. In Figure 9 PV rose from 5.066 to 5.840 mm² and S2 fell from 11.404 to 10.618 mm². |
| Burman et al. (2008) | 6A–C, 9A | Followed the dashed M1 estimate and intersected the yellow face territory with it. The upper chord closes a clipped projection. Shared the V1, V2 and DM edges in the flatmap. All nine drafts remain excluded. The Figure 6 caption prints 1 μm and the Figure 9 bar has no established length. |
| Catania et al. (1999) | 3–6, 9, 13 | Followed the shaded field around recording sites and leaders. Kept space between separately drawn auditory, somatosensory and visual territories. |
| Felleman and Van Essen (1991) | 2 | Aligned the PIT/CIT junction, VOT strip, V4 and V2 edges using the measurement scan and color reference. Low-contrast boundaries remain approximate. This is a composite. |
| Frost et al. (2000) | 2, 4, 8 | Retired the [snout selection](retired.csv) with an artificial closure in case 9211. Its area was already missing. Corrected the clipped distal forelimb and vibrissae contours. |
| Huffman et al. (1999) | 11 | Followed the hatched SII/PV rim. |
| Krubitzer and Kaas (1993) | 16 | Restored the 17/18 edge while keeping the cut portions separate. |
| Krubitzer et al. (1993, 1995) | 4 (1993), 7 (1995) | Corrected the two local 3b islands and the distal bill outline. |
| Luethke et al. (1989) | 5, 6 | Aligned A-I and R across lesion symbols and successive dashes. |
| Lyon et al. (1998) | 8B, 9C | Restored the outer somatosensory arc and shared V1/V2 diagonal. |
| Remple et al. (2006) | 7A–B, 8A and 8C | Reconciled V1/V2, 3b and S2/PV margins. Retained partial fields and documented short interpolations across the face/oral septum. |
| Rosa et al. (1993) | 3C, 5A–10A, 11 | Used the Figure 5 legend to distinguish the cut edge, sulci, areal lines and tracer deposits. Repaired the V1/V2 ribbons and VIP/LIP junction. Obscured edges remain estimates. |
| Slutsky et al. (2000) | 4, 6, 11 | Followed the external PM line beyond the vibrissae pad and across printed dash gaps. |

## What still needs judgment

[Remaining review](remaining_review.csv) lists 45 undigitized entries, 35 unresolved anatomical boundaries and 21 rejected drafts. The 45 comprise 41 additional Burman atlas labels, three diffuse Catania Figure 11B fields and one Felleman and Van Essen subdivision group. The 35 are Rosa fields with insufficient evidence for a reliable perimeter. All 21 rejected drafts are from Burman. The [full missing-area table](unmeasured.csv) also includes absent anatomy, partial maps, duplicate representations and regions that cannot be closed. A missing value is never zero.

Areal lines, figure limits, injection patches, response footprints and anatomical transition zones have different meanings. The tracing notes record the drawing convention and any short interpolations. No scale was inferred from expected anatomy. Printed areas can include projection, flattening and shrinkage effects. A closed path and successful file check alone cannot establish anatomical validity.

## Verification and reuse

- The [previous](line_screen_before.csv) and [current](line_screen.csv) screens sample native mask perimeters. An image edge is a 3 × 3 local intensity range of at least 28 in any channel after slight blurring. Across the same 76 redrawn contours, the sample-weighted share over five pixels from an edge fell from 10.22% to 2.25%. The number of regional masks with a flagged run over 100 native pixels fell from 35 to 14 across the full set. [Close-ups](long_gaps.jpg) and [interpretations](long_gaps.csv) document the remaining runs. This screen also detects labels, recording sites and tissue texture. It prioritizes visual checks and cannot score anatomical accuracy.
- [Mask intersections](overlap.csv) include edge contacts. Of 975 intersections, 123 survive a 5 × 5 erosion and 118 of those cover at least 90% of the smaller mask. The other five reflect the overlapping Beck auditory/PV regions and mixed Bergeron motor-response grids. All 17 new Catania subdivisions and three Burman face drafts lie within their respective parents.
- All 48 [paper verifications](technical_verification.csv) and 465 [ImageJ readbacks](imagej_readback.csv) passed. The 1,988 selections in the ROI archives and TIFF overlays reproduce the native masks pixel for pixel. The underlying images in revised views were preserved. Five [fractional area changes](raster_changes.csv) of 0.0625 px² arose from rasterization with unchanged vertices. Huffman Figure 3 A also lost one binary pixel on rebuild with no change in fractional area. None of these counts as a redraw.
- The active per-view rois.json records are the editable definitions. ImageJ source.tif contains the overlays, RoiSet.zip contains editable selections and Masks.tif.zip contains the binary stack. Fractional areas can differ from binary pixel counts. The analysis rebuild matched 3,572 unique paper, view and label rows to the paper tables. Of these, 1,621 have mm² values. Only 13 of the 46 additions enter existing within-specimen groups. Use the inclusion flags and exclusion reasons in surface_area_analysis/data/02_measurements_flagged.csv.
- In the full project, scripts/verify_all.py runs the paper checks. scripts/pages.py takes the measurements root and writes page indices to the working directory. scripts/screen.py takes the measurements root and an output directory. Compile scripts/VerifyArchives.java against the ImageJ jar and pass the measurements root and jobs.tsv. The review used Python 3.9, Java 17 and ImageJ 1.54p. The Krubitzer and Kaas 1990 geometry check omits the unused report-generation import. Earlier reviews remain historical records.
