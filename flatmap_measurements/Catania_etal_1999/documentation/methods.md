## Follow-up on 101 regions

Figure 11B now includes an approximate A1 stain crescent in addition to the V1 oval. The lighter seam bordering S2 is clearest in the posterior half. The fading tips are estimates. The two closed contours use the printed 1 mm bar for this section. S1 and S2 remain unmeasured. The 12 views contain 42 measured regions, including 17 nested compartments. These findings supersede earlier counts below.

## 19 December 2026 recheck

[Source and corrected contours](../../review_2026-12-19/index.html) · [Change table](../../review_2026-12-19/area_changes.csv)

The current ROI definitions, measurement rows and per-field notes supersede older counts and historical previews.

# Catania et al. (1999): figure review and calibrated drawings

Source: *Cortical Organization in Shrews: Evidence From Five Species*, Journal of Comparative Neurology 410:55–72. The checked local source is `source/paper.pdf` (SHA-256 in `source/manifest.json`). All 14 numbered figures and 23 individual figure/panel roles are listed in `figure_inventory.csv`. Ten views have 24 saved regional envelopes. Two further histological sections have source-only definitions and explicit NA rows. No view supplies a whole-neocortex denominator.

## Individual case drawings, Figures 3–10 and 13

Figures 3–7 and 9–10 panel A are individual recording maps correlated with flattened CO sections. Figure 8 is an individual visual-response map. Figure 13 reconstructs one *Sorex longirostris* case from multiple sections. The companion receptive-field body drawings are not cortex and are not extra animals. Figure 9C is a CO section of the same case as Figure 9A; it is not an independent observation. Figure 14 overlays corticospinal data from an earlier study onto a sensory map and is not an independent case.

The PDF pages were rendered at 2.5 pixels per point without stretching. Closed light-gray somatosensory envelopes (S1+S2 combined) and darker visual/auditory envelopes were initially isolated by their printed gray levels, then compared over the source at enlarged scale. Short morphological closing removed white lettering and recording-symbol holes; opening removed thin leaders and annotation spikes. Final vertices are in each `rois.json`, which is the canonical geometry. The complete *combined* somatosensory envelope is saved where drawn; dashed or short internal S1/S2 divisions do not establish two complete fields. Printed visual and auditory labels are translated to V1 and A1 with the case-specific functional/CO evidence described in the captions. Figure 10's V1/A1 shapes are CO-inferred; tactile recording sites alone did not map those fields. Figure 8's V1 polygon is a sampled response envelope, not a histological full-area boundary. Figure 13 is a measured reconstruction drawing, not a native unfolded surface.

Each calibrated map uses its own bar. Visible endpoint distances on the unscaled 2.5 px/point PDF renders are: Fig. 3 102 px; Fig. 4 93 px; Fig. 5 143 px; Fig. 6 160 px; Fig. 7 173 px; Fig. 8 113 px; Fig. 9 108 px; Fig. 10 104 px; Fig. 13 109 px. All are printed as 1 mm. Coordinates and exact crop-relative endpoints are in the corresponding JSON. Area is `area_px2 × (printed_mm / bar_px)^2`. These are dimensions of the published drawing or visible section. No tissue shrinkage, assembly distortion, or surface projection correction has been inferred. None should enter a whole-neocortex percentage or be counted twice via companion panels.

Before the December revisions, the paper's Table 1 is a useful check, not a target for moving vertices. For case 97-81, the Figure 3 drawing yields 8.333 mm² combined somatosensory, 0.538 mm² V1 and 0.825 mm² A1, versus Table 1's 8.3, 0.64 and 0.86 mm². For case 97-44, the Figure 9A drawing yields 8.071, 0.374 and 0.911 mm², versus Table 1's 6.6, 0.61 and 0.30 mm². The latter difference is unresolved; do not substitute these drawing areas for the authors' tissue measurements or tune the traced lines to force agreement.

At touching visual/auditory and somatosensory edges, the initial polygon extraction produced small raster overlaps. I compared the boundaries on the original source and trimmed the shared somatosensory edges to the visible separators. The native rebuild now reports zero field overlaps. All black dots, stars, case labels, external leaders and body sketches were excluded as anatomical borders; lettering within a field was bridged without a hole. The finished traces remain provisional pending subject-matter anatomical review.

The December review added 17 internal subdivisions in Figures 3–6, 9 and 13. Four nose loops, six mouth regions, three medial and four caudal trunk and limb components reuse the combined somatosensory outline wherever they meet it. The caudal estimates include short interpolations beside labels and tapering edges. The rough S1/S2 dashed division crosses some internal compartments and does not establish complete separate S1 and S2 fields. Each subdivision is explicitly linked to the parent in the JSON and clipped to the parent coverage during rasterization. Never add a child to its parent. Figures 11A, 11B and 12 do not gain any inferred subfields. The earlier Table 1 cross-check and November verification below describe the November geometries.

## Source-only histological sections

Figure 11A is the section adjacent to 11B from the same hemisphere. Its A1 crescent and S1/S2 stains are identifiable, but the inner A1/S2 and S1/S2 transitions blend in this scan. Its own panel has no printed bar, so no bar was borrowed from 11B. Figure 12 has its own 500 µm bar (263 px) and is a second *Sorex cinereus* specimen. The V1/A1 and S1/S2 intensity transitions are broad and continuous with neighboring stained tissue; no arbitrary complete polygons were placed. Both sections are preserved as source-only views with explicit reasons for NA. The Figure 11B V1 oval below remains the more defensible histological pilot.

## Figure 11B, V1

Figure 11A and B are adjacent CO-stained tangential sections from one hemisphere of *Sorex cinereus* (paper text, printed p. 65). Figure 12 is a second specimen. No case ID or hemisphere side is reported for Figure 11. Figure 11B appears on PDF page 14, printed page 68, and has its own 1 mm bar. The source page was rendered at 2.5 pixels per PDF point without stretching, then cropped at `[380, 980, 1300, 1640]` in rendered-page coordinates. The saved scale endpoints `[213, 634]` and `[367, 634]` are crop-relative and span 154 pixels.

The paper calls V1 a uniform CO-dark oval in the middle posterior cortex. The saved polygon follows the visible outer contrast transition around that oval, bridging the white `V1` lettering and scattered pale marks without making holes. This is a histochemical envelope rather than an inked border; placement across its diffuse edge remains provisional. A1 has an approximate visible stain component. S1 and S2 do not close. See the 101-region review for the visible edge. The section has no independently defensible whole-neocortex outline, so neocortex percentage and whole-hemisphere inclusion remain unavailable. The tracing is one view of one animal; its adjacent Figure 11A section must not be counted as an additional animal.

Area uses `area_px2 × (1 mm / 154 px)^2`; no shrinkage correction or transferred calibration. Native ImageJ ROI and mask files should be generated from the canonical `figures/fig11B_scinereus_V1/rois.json`, then read back by the paper helper. Compare `source.tif` and `tracing.png` visually at enlarged scale after each geometry change.

## Pilot review, 19 November 2026

I compared the rendered source crop, an enlarged V1 crop, and the rebuilt `tracing.png` overlaid on the original pixels. The cyan line follows the continuous outer dark-to-light transition of the V1 oval, including the lower taper; it does not wrap the label, pale recording marks, or the neighboring darker S2 region. The transition is diffuse rather than a printed anatomical stroke, so this visual check supports a provisional tracing, not an exact border. The red calibration crosses fall on the two printed scale-bar endpoints. Native ImageJ TIFF calibration, ROI, and mask read-back passed, and `--verify` checked the saved hashes and area equations.

## November verification before the component review

The saved source/tracing pairs for all measured panels were compared at enlarged scale after shared-edge correction. The 12 canonical views contain 24 measured envelopes and 64 explicit NA entries. An independent polygon check found all 24 polygons inside their crops, with no proper self-crossings among 850 segments. The final helper rebuild reported no interfield overlaps and passed native ImageJ ROI, TIFF calibration and mask read-back. `--verify` checked 82 saved files and 88 unique measurement rows; all 46 local links in the review gallery resolve. The R whole-neocortex summary has zero eligible cases, as intended by the case flags and missing independent denominator.
