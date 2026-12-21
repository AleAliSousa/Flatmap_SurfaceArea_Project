# Flatmap measurements

## Review of 322 cortical boundaries

[Inspect all 322](review_322_regions/index.html) · [Source comparisons](review_322_regions/comparisons.pdf) · [Nine unresolved boundaries](review_322_regions/holds.pdf) · [Decisions](review_322_regions/decisions.csv) · [Proposed areas](review_322_regions/changes.csv) · [Methods and ImageJ files](review_322_regions/README.md)

Sensitivity ranks 136–457 cover 127 views from 16 papers. The review supplies 72 new corrections, two further corrections and 11 confirmed earlier proposals. It retains 228 outlines and flags nine measurements. Use the latest versions of ranks 186 and 420 in place of the previous proposals. Source data and analysis tables are unchanged.

## Review of 115 cortical boundaries

[Inspect all 115](review_115_regions/index.html) · [Printable comparisons](review_115_regions/comparisons.pdf) · [Decisions](review_115_regions/decisions.csv) · [Changes](review_115_regions/changes.csv) · [Holds](review_115_regions/holds.csv) · [Methods and ImageJ files](review_115_regions/README.md)

Sensitivity ranks 21–135 yielded 23 new corrections, two rechecked proposals, 83 retained tracings and seven holds. The shared MT edge paired with MST is recorded separately. Current measurements and the 34 open regions are unchanged.

## Boundary placement and measured area

[Compare the 16 proposed corrections](review_measurement_precision/index.html) · [Areas and specimen means](review_measurement_precision/changes.csv) · [Sensitivity](review_measurement_precision/sensitivity.csv) · [Methods and ImageJ files](review_measurement_precision/README.md)

This separate review covers 13 measured maps. It flags SII in Krubitzer & Kaas (1990), Fig. 16, for review. The project measurements and the 34 open regions are unchanged.

## Recheck of 34 partial tracings

[Inspect open ends](review_34_regions/index.html) · [Source comparisons](review_34_regions/comparisons.pdf) · [Individual decisions](review_34_regions/decisions.csv) · [Editable lines and checks](review_34_regions/README.md)

This pass updates the 34 partial tracings within the earlier 43-region review. Twelve entries have longer margins, 18 have adjusted guides, three have trimmed or split guides and one adds evidence on a paired section. All 34 remain open. Area measurements are unchanged.

## Boundary review of 43 open regions

[Inspect the maps and references](review_43_regions/index.html) · [Decisions](review_43_regions/decisions.csv) · [Editable lines and verification](review_43_regions/README.md)

This review updates the 43 open entries from the 101-region pass. POd has a provisional outline in Rosa Figure 10A. Burman VLA is a separate dashed estimate in pixels. The other 41 have no closed selection. Open lines and landmarks stay outside the area tables.

## Follow-up on 101 regions

[Inspect the enlarged figures](review_101_regions/index.html) · [Decisions and limits](review_101_regions/decisions.csv) · [Verification](review_101_regions/README.md)

The follow-up supersedes the pending list from the earlier review. All new contours are provisional. Joint areas count once. Partial projections and open segments cannot provide whole-field estimates.

[Published area values and text checks for optional comparisons](reference_comparison_sources.md) records the distinct roles of literature tables, rough source-paper dimensions, and figure-derived tracings.

**19 December 2026 review** · [Source and tracing comparison](review_2026-12-19/index.html) · [Scope and limits](review_2026-12-19/README.md) · [Area changes](review_2026-12-19/area_changes.csv)

The review covered all 48 processed papers. It revised 76 contours, added 46 regional measurements and retired one obsolete ImageJ selection. The 465 saved views now contain 1,952 regional masks. The new comparisons and active measurement tables supersede the counts and overlays in earlier reports.

**Previous source-line and figure recheck (19 November 2026):** [visual gallery](review_2026-11-19/index.html) · [findings and limits](review_2026-11-19/README.md) · [19 before/after area changes](review_2026-11-19/area_changes.csv). The screen covered 1,906 regional ROIs in 48 processed paper folders; all confirmed correctable line errors were rebuilt and verified.

[Workbook PDF batch](review_workbook_batch_2026-10-20.html): ten additional papers assessed, 57 views and 539 provisional field/component measurements. Includes source toggles, editable ImageJ exports and the 35 unresolved anatomical boundaries in Rosa. [Methods and limits](../reports/workbook_batch_2026-10-20/README.md).

The historical [full-dataset recheck](review_full_dataset_audit.html) and its [methods and limits](full_dataset_recheck.md). That historical review covers the earlier 21 papers and shows all traced specimens on shared source pages. Per-case native outputs remain beside each canonical `rois.json`. Earlier batch review counts are historical.

## Atlases and tracing guides

Reference links checked 31 October 2026. These resources are available for consultation; listing them does not mean an atlas has been downloaded, registered or used to generate any saved contour.

| Resource | Intended use | Limits |
|---|---|---|
| [Nencki–Monash histology-based marmoset template](https://www.marmosetbrain.org/nencki_monash_template) | Midthickness surface, flatmap and probabilistic localization of cytoarchitectural areas; useful for checking regional shape, adjacency and anatomical landmarks. | A population template is not the anatomy of an individual case. Its area probabilities do not validate a printed contour or provide figure calibration. |
| [Paxinos et al. (2012), *The Marmoset Brain in Stereotaxic Coordinates*](https://www.marmosetbrain.org/reference) | The official reference page provides the atlas and its volumetric representation; consult it for anatomical identification and area nomenclature. | Reconcile labels with each source paper. Volumetric labels and stereotaxic sections are not directly measurable flatmap surface areas. |
| [Majka et al. (2016), procedure for registering cases to a marmoset template](https://www.marmosetbrain.org/reference) | The official reference page links the registration methods paper; use it to plan case-to-template alignment and document provenance. | Registration needs suitable source data and validation; it does not recover unobserved borders from a schematic. |
| [FSL Multimodal Surface Matching (MSM) guide](https://fsl.fmrib.ox.ac.uk/fsl/docs/registration/msm.html) | Guidance on cortical surface registration and assessment of metric distortion when appropriate surface meshes and features are available. | This is a surface-registration method, not a turnkey tracer for raster figures. Do not infer native cortical area from a deformed atlas image. |

### Applying the guides to tracings

1. Read each figure's caption and methods first. Record areal borders, uncertainty bands, sulci, unfolding cuts, author-estimated borders and crop limits separately.
2. Trace shared regional boundaries once, retaining narrow extensions and correct neighboring regions. Letters, symbols and tracer overlays must not create artificial holes or boundaries.
3. Align repeated views of the same animal before introducing an atlas. Use species-specific references and distinguish dorsal projections from unfolded maps.
4. Store observed, author-estimated and atlas-predicted segments in separate editable layers with provenance. Sulci can guide alignment but do not uniquely determine areal borders. Leave indefensible missing boundaries unmeasured.
5. For broad transition zones, preserve the band edges and document any midpoint convention. Area sensitivity to border placement is not a statistical confidence interval. Measure in the original calibrated geometry; registration does not resolve missing scale or projection distortion.

Local guides: [tracing method](tracing_method.md), [measurement workflow](../skills/flatmap-surface-area/references/measurement-workflow.md), [data contract](../skills/flatmap-surface-area/references/data-contract.md), and [Burman boundary audit with editable shape pilot](Burman_etal_2008/review/boundary_audit.html). The [recommended-paper batch README](recommended_M1_expansion_2026-10-31/README.md) records how these guides relate to that batch.

<!-- project-tracing-review-2026-10-31 -->
## Project-wide tracing review, 31 October 2026

[Open the filterable review](project_review_2026-10-31/index.html) · [Findings, atlas guidance and corrections](project_review_2026-10-31/README.md) · [All area changes](project_review_2026-10-31/area_changes.csv)

448 active views were screened. Nine regional contours in four papers were corrected and rebuilt with prior versions archived. View grades separate clear examples, caveats, retracing priorities and unsuitable inferences; they do not certify every regional boundary.

<!-- project-tracing-review-2026-10-31-pass2 -->
## Second project precision pass

[Open the second-pass review](project_review_2026-10-31_pass2/index.html): all 448 views screened again; 51 contours refined and 11 components added. Includes enlarged source toggles, area changes, atlas/same-species guide notes and remaining priorities. Original datasets archived; no calibration or specimen identities changed.


<!-- beck-dm-symbol-recheck -->
## Beck & Kaas 1998: tracer-overlay and missing-inset correction

[Current DM review](Beck_Kaas_1998/review/dm_recheck_2026-10-31/index.html) covers all eight cortical insets. Figure6 is newly traced; Figure9 follows the smooth anatomical border; Figures4/7 have explicitly inferred envelopes excluded from observed complete-field analysis. Numbered thalamic sections are inventoried separately. This targeted correction supersedes the Beck cards in earlier whole-project snapshots. See [tracing conventions](tracing_method.md) for tracer legends, short occlusion bridges and explicit estimate layers.

<!-- project-tracing-review-2026-10-31-pass3 -->
## Project recheck, pass 3

[Open the latest review](project_review_2026-10-31_pass3/index.html): 47 publications, 449 current views, 621 source pages screened; 13 contours revised, 8 added. [Remaining precision and coverage queue](project_review_2026-10-31_pass3/remaining_review_queue.csv). Overview completion does not certify every boundary.
