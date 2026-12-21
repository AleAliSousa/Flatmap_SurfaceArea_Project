## 19 December 2026 recheck

[Source and corrected contours](../../review_2026-12-19/index.html) · [Change table](../../review_2026-12-19/area_changes.csv)

The thick cut margins, sulcal contours and thin areal borders follow the conventions in the Figure 5 legend. Tracer-obscured V2, VIP and LIP estimates remain approximate. The current ROI definitions, measurement rows and per-field notes supersede older counts and historical previews.

# Measurement method and limits

The source PDF is retained with a SHA-256 manifest. Source figures were rendered at four pixels per PDF point. Each crop, printed calibration and editable polygon is recorded in `figures/<map_id>/rois.json`; these saved coordinates are the authoritative measurement inputs.

External leaders were followed to their tissue endpoints. Lettering, numerals, recording circles, tracer deposits and internal shading were retained within anatomical envelopes. Source-guided curves used dense points and local smoothing at approximately one rendered pixel. Nearby dark ink could refine a guide within a bounded normal search; it could not choose an anatomical identity. Dark filled regions were traced at their external boundary rather than treating a white letter as the field. Color separation rejected white background and used local palette/shade information. Short gaps were bridged only where the visible neighboring border supported continuation. Approximate and partial observations retain those extent labels.

Adjacent manual guides were checked for overlap. Only narrow conflicts were reconciled to a common edge; broad conflicts required source review and a corrected perimeter. Exclusion polygons reuse inspected neighboring borders where needed. Explicit parent/subregion overlaps are allowed and non-additive; undeclared interior overlap fails validation. Thin shared-edge raster slivers are reported separately. Neither a successful geometry test nor dense vertices establish anatomical certainty.

Area is computed from the saved geometry at fourfold supersampling. Millimetres squared require an applicable printed bar; unscaled results remain pixels squared with NA physical area. Native ImageJ TIFF calibration, editable ROI ZIPs and saved masks were reopened and checked. Source-toggle reviews display both outer and dashed exclusion boundaries. Complete-field absolute summaries exclude partial/approximate, illustrative and unresolved observations. No view in this batch establishes a certified whole-neocortex denominator; no workbook numeric estimates were used.

## Source-specific assessment

Six right-hemisphere case maps (figures 5A–10A) and two composite schematics (3C, 11) are measured. Case-map bars are 10 mm, without shrinkage correction; schematics remain pixel-only. Source taxonomy is Cebus apella. Thick tissue/sulcal outlines and black/striped tracer deposits are not substituted for thin areal boundaries. V1 envelopes include their internal sulcal and tracer marks. External POm leaders identify medial compartments in cases 2/3. LIP and MST are combined where subdivisions are not separately traced. Twenty-one separate case-field boundaries remain needs_anatomical_review with NA area; other absent or non-independent outlines have explicit reasons. These are defensible provisional contours, not a completed anatomical parcellation.

[Field-by-field inventory](field_inventory.csv) · [All numbered figures](figure_inventory.csv) · [Source-toggle review](../review/precision_review.html)


## 101-region follow-up

The text on printed pages 834–835 and 840, the case illustrations, the Figure 5 conventions and the topology in Figure 3C distinguish a shared V3/DM territory from the surrounding fields. V3 and DM could not be separated by myeloarchitecture in this study. Each of the six case maps now has a single V3+DM contour with both constituent areas missing. Dashed subdivisions from the summary drawing were never transferred to an individual.

DI and V4 have approximate contours in all six cases. Short crossings of hatching or letters are estimates. The junction with V4t uses revised shared segments in Figures 5 and 6. The DI junction was also adjusted with LIP in Figures 7, 8 and 10 and PIP in Figure 8. Figure 8 has a visible medial POm component and an updated V2 contact. The temporal sulcal loops do not enclose TVP. The prostriata deposit in Figure 10 locates a projection without establishing a field area. Open segments are shown in the [individual review](../../review_101_regions/index.html). These additions are excluded from complete-field means.


## Cross-check of 43 open regions

Figure 9A has a revised V2 arm and PO arch. In Figure 10A the fine line oblique to POmS and the thin line crossing POS delimit POd against 7m and PO. PIP supplies the opposite border. The Figure 10A sulcal inset identifies the folds independently. The tissue cut closes a short part of the drawing. The PO component is explicitly limited at the POS fold because its extent toward POm is obscured. This limit is a crop of the visible component. Only provisional measurements have been saved. The [43-region review](../../review_43_regions/index.html) shows the open edges and supporting literature.
