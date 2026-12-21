## 19 December 2026 recheck

[Source and corrected contours](../../review_2026-12-19/index.html) · [Change table](../../review_2026-12-19/area_changes.csv)

The current ROI definitions, measurement rows and per-field notes supersede older counts and historical previews.

<!-- missing-region-actions-2026-10-20 -->
[20 October correction and field-specific decisions](missing_region_actions_2026-10-20.md) supersede earlier generic exclusions for the affected views.

<!-- full-dataset-recheck -->
## 16 October 2026 source recheck

The [full-dataset recheck note](full_dataset_recheck.md) and current canonical JSON/CSV supersede earlier contour counts or blanket exclusions of repeated/illustrative maps. [Review all source pages](../review/full_dataset_audit.html). Prior geometry is archived.

# Krubitzer_1995 — methods and source limits

All seven numbered figures and both views in Box 3 are inventoried. Figures 1 and 2 include comparative illustrations. The December recheck added two combined sensory territories on the echidna, three occipitotemporal subdivisions on the squirrel and the VI and AI drawings in Box 3B. These are drawing areas only. No animal, hemisphere total or separate component was inferred from a combined fill. The left panel in Box 3A is a projection. Ten photographs in Figures 3A–F and 4A–D retain source views with missing field areas because saturated fills merge. The quoll, the unresolved MT complex, modules, network diagrams and phylogeny provide no additional closed and separately identifiable fields.

Canonical geometry is in `figures/<map_id>/rois.json`, in crop coordinates at 4 pixels per PDF point. No image is stretched. Dense contours follow the source ink; closed white compartments and filled silhouettes are used only after visual inspection. Internal labels, recording sites and tracer deposits stay inside their anatomical envelopes. Short symbol-obscured continuations are recorded per ROI; open total fields remain NA. Source resolution and anatomical interpretation limit accuracy despite dense vertices. All manual measurements remain provisional pending anatomical review.

Own printed scale strokes are measured between their visible endpoints. Areas use fractional supersampled coverage and `area_mm2 = area_px2 * (scale_length_mm / scale_length_px)^2`. Unlabeled bars are not assigned lengths. Short bars in the monotreme source are particularly sensitive to endpoint placement. No shrinkage correction is applied. Sensitivity columns are NA; they are not confidence intervals.

No independently certified complete-neocortex outline was established. Whole-neocortex percentages and species percentage summaries remain unavailable. Repeated views are not extra animals; unresolved specimens are not pooled across maps or papers. Complete-field absolute-area summaries select one supported view per explicitly identified specimen and literal field label; main maps take priority, with repeated-view fallback only where the main map is unavailable. Partial and approximate fields, historical pixel-only drawings and specimens reported only as unknown remain per-view observations and do not enter those means. Sample SD is NA for n<2.

Rebuild locally with `python -B scripts/rebuild_all.py --java /path/to/java`. Outputs include long measurements, NA rows, summaries, native ImageJ overlays/ROI ZIPs/mask ZIPs for measured maps, source TIFFs, source-toggle precision review and all-figure assessment. `--verify` checks saved hashes, native ROI/mask/calibration read-back and area calculations. Geometry diagnostics check self-intersections and eroded-mask interior overlaps; visual source checks are separate and necessary.
