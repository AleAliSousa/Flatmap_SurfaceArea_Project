# Review of 322 cortical boundaries

[Interactive viewer](index.html) · [All comparisons](comparisons.pdf) · [Nine unresolved boundaries](holds.pdf) · [Decisions](decisions.csv) · [Area changes](changes.csv) · [Editable ImageJ files](imagej/)

These are sensitivity ranks 136–457 from the [original screen](../review_measurement_precision/sensitivity.csv). The unit is one traced field on one view. The 322 observations span 127 views from 16 publications. They were inputs to existing specimen means. The 34 open regions in the separate partial-tracing review are outside this set.

**The original study files, area tables and specimen means remain unchanged.** This review supplies proposed replacements alongside the originals. Match observations using `row_id`. The 85 candidates cover 47 views and 83 specimen–field groups. A view does not count as a new specimen.

## Decisions

| Decision | Fields | Interpretation |
|---|---:|---|
| New correction | 72 | A new polygon and editable ImageJ selection are provided. |
| Further correction | 2 | The proposal supersedes the earlier version for this row. |
| Earlier proposal | 11 | The previous proposal was retained after another check. The binary masks match exactly. |
| Retained | 228 | The visible contour agrees or the source cannot support a more precise local adjustment. |
| Hold | 9 | A consequential part of the existing outline cannot be placed reliably. No replacement area is given. |

The 72 new edits include 27 interrupted strokes, 18 refinements to the inner edge of ink, 13 solid borders, nine color-based outlines and five estimated borders. Use [holds.csv](holds.csv) to identify the nine measurements to set aside when defensible closure is needed. A retained or corrected field may still have an estimated segment. Consult the row's evidence and reason before using a measurement.

## Reading the figures

The viewer starts at the largest proposed change. Choose a field, open its edit or details and click a panel to zoom. Orange indicates the existing contour. Blue indicates the proposal. The area mask control shows the counted pixels. For unchanged fields the right panel already shows the counted mask. The overview below each record places its crop on the full source view. PDF pages refer to the archived source PDF, which can have different printed page numbers.

The review compared each field with the corresponding source drawing, an enlarged boundary detail, the measured mask and the paper's legend. Details included points far from a strong grayscale change, which can flag dashed lines or color transitions. Ink proximity alone misses errors where an outline follows text, tracer, electrode symbols or a different line. Field labels, shared edges, surrounding anatomy and repeated views helped distinguish those features. Coordinates were never copied between specimens. Check [papers.csv](papers.csv) for counts and source PDF hashes.

For Krubitzer and Kaas (1990), the perimeter of area 17 in tissue-clipped maps is displayed as the counted contour. This keeps the auxiliary closure outside the tissue from appearing to be a measured boundary. Multiple pieces and the unresponsive-zone exclusion are displayed separately where present. The PDF contains two records per page and starts with the new corrections. The separate three-page PDF enlarges the uncertain parts of all nine holds.

## Changes to check first

All 322 masks changed by less than 5% under the original one-pixel erosion or dilation test. That screen measures sensitivity to a uniform change in the contour. A tracing can still follow the wrong feature for a long distance. Eight of the proposed areas differ from baseline by at least 5%.

| Rank | Publication and figure | Field | Current mm² | Proposed mm² | Change |
|---:|---|---|---:|---:|---:|
| 180 | Luethke et al. 1988, 5 | R | 2.170 | 3.277 | +50.99% |
| 237 | Luethke et al. 1988, 5 | TArv + TAcv | 5.045 | 6.069 | +20.29% |
| 207 | Krubitzer et al. 1993, 16 | FV | 1.660 | 1.950 | +17.47% |
| 295 | Krubitzer et al. 1995, 23 | A | 6.494 | 5.762 | −11.28% |
| 186 | Krubitzer and Kaas 1990, 21 | MT | 11.979 | 10.850 | −9.43% |
| 274 | Krubitzer et al. 1993, 5 | SII | 6.990 | 6.554 | −6.24% |
| 258 | Catania and Remple 2002, 2 | S1 forelimb | 1.221 | 1.288 | +5.55% |
| 314 | Catania and Remple 2002, 2 | S1 trunk and tail | 1.982 | 2.087 | +5.26% |

In rank 180 the old guide ran through the rostral auditory field. Visible outer strokes and the Fig. 4 description of adjacent fields support the larger contour. A short stretch by PV is obscured by tracer. Rank 237 follows the TAi interface and recovers tissue omitted along the printed letters. In rank 207 the previous contour followed a group of dots inside FV.

[Earlier proposals](earlier_proposals.csv) compares all 13 repeat observations. Use the latest MT at rank 186 with MST at rank 113 in the previous review and FST at rank 137 here. MT retains the MST correction and adds the FST correction. Rank 420 keeps the previous SII/PV forepaw fix and restores the missing outer strip beside the PV face representation and the upper tip. Its area increases relative to the original. Count each amended observation once.

## Limits for measurement

- The existing calibration, image coordinates, clipping and threefold or fourfold fractional sampling were retained. `delta_percent` compares a proposal with the original area. Proposed means retain the original sets of usable views and substitute only candidates from this review. They exclude other proposed changes from earlier passes. Columns contain NA where no replacement was supplied.
- Short breaks are joined only along visible continuations. Dashed borders remain estimates. For 18 integer-stepped outlines, local perpendicular intensity profiles followed the first transition from light interior to ink at 135 on an 8-bit grayscale scale. Unclear profiles kept the previous course. This reduces raster steps without increasing source resolution.
- In Catania and Remple Fig. 2, the eight colors mark body representations. The review recovered unassigned colored pixels next to the corresponding field, inspected the resulting outlines, and removed several false cuts along lesion stars. The text describes responses to both incisors near their boundary. The source does not uniquely divide every recording mark. The independent S1 envelope includes the internal color seams. [S1 case 4](S1_case4.csv) shows that 7,267 parent pixels (1.89%) remain unallocated, 339 pixels touch more than one subdivision and 58 subdivision pixels fall beyond the parent on rasterized edges. Use the parent directly for S1. Avoid summing or treating the subdivisions as an exact partition.
- In Beck et al. Figs. 16 and 17 the published Aud and PV outlines intersect. Both were retained independently. Shared pixels in nearby outlines can also result from rasterizing lines. Measure a union explicitly for a combined area.
- Positive anatomical identification is limited by the published reconstruction. No missing tissue was inferred from another brain and no new shrinkage correction was applied.

## Reproducibility

[Checks](checks.csv) covers all 322 rows. Each original fractional area was reproduced and each mask matched pixel for pixel. Candidate polygons were checked for proper crossings. The [contact audit](contacts.csv) checks edits against other selections on the map. Only the S1 parent with its parts retained interior contact after erosion with a 5 × 5 square. None of the 42 comparisons with [earlier neighboring proposals](previous_neighbors.csv) retained interior contact at this threshold. This test cannot rule out narrow overlaps or anatomical errors.

Each folder inside `imagej` contains a calibrated source.tif, editable RoiSet.zip, Masks.tif.zip and rois.json with original and proposed polygons. A tissue.png is included where binary clipping applies. Only the proposed selections are exported. In ImageJ, open source.tif and use its overlay or load RoiSet.zip with that overlay hidden. The mask stack follows the selection order. ImageJ 1.54p reopened all 85 selections and verified the TIFF calibration, masks and overlay pixels. Its native pixel counts use the half-coverage threshold and can differ from fractional CSV areas. In imagej_measurements.tsv, original_fractional_pixels refers to the input supplied to the exporter, which is the proposal.

To reproduce the fractional area checks, run scripts/verify.py with NumPy and Pillow 10.3 using `--engine 10`, then with NumPy and Pillow 13 using `--engine 13`. The two runs cover 68 and 17 measurements respectively. The second group includes the threefold maps and the fourfold Catania and Remple color map. Each run checks the baseline, proposed area and stored mask.
