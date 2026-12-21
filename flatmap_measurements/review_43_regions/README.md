# Boundary checks for the 43 open entries

[Interactive review](index.html) · [Side-by-side PDF](comparisons.pdf) · [Individual decisions](decisions.csv) · [Studies and access limits](sources.csv) · [Six measurement changes](area_changes.csv)

The numbers match the original 101-region review. The current review supersedes its open entries. Each entry is a label on one drawing. Six TVP entries correspond to six different animals.

## Two provisional outlines

- **79 · POd, Rosa et al. 1993, Figure 10A**. The small crossing of POmS, the arch under 7m and the PO diagonal across POS distinguish this compartment. The medial cut and the PIP border supply the remaining sides. The orange segments identify short interruptions. The resulting 34.45 mm² uses the case's 10 mm scale, without a shrinkage correction. It measures the published drawing.
- **1 · VLA, Burman et al. 2008, Figure 9A**. This is an estimate of an estimated boundary. Burman used dashes for borders derived from other animals. The two tips use local intersections, shown in orange. No new cap was drawn between unrelated edges. The resulting 11,850.8 px² has no physical conversion. For a strict visible-strokes-only analysis, leave this entry unresolved.

The [VLA dash centers](vla_dashes.csv) have a median separation of 19.72 source pixels. The upper intersection uses the first two centers on the VLP side and the first four on the opposite side. The last four VLP-side dashes project toward TF. Along that direction the blank interval from the last dash to the visible gray band measures about 9.3 pixels at a grayscale threshold of 220/255. The end was placed at the center of the broad band, beyond its near edge. Short joins reflect uncertainty. These measurements are a check of print continuity only.

## 41 without a closed field

- **34 open margins.** The lines identify segments of field edges, transition bands or stain gradients. Their endpoints mark where the evidence runs out or where a contact is no longer assignable to that particular field. For TVP, the ventral V4-side stroke is visible, while its precise handoff toward TEO is unmarked. Entry 65 corrects the case 4 guide that previously followed the opposite side of V4.
- **One paired section.** For S1 in Catania Figure 11B, only section 11A preserves interpretable margins of the vibrissae stain. The lines stay on A. S2 has a short stain margin on each of A and B. Green rings show [22 matched bright landmarks](section_matches.csv). An affine fit from A to B had a median in-sample residual of 1.65 pixels. This is a check on location. It does not measure anatomical uncertainty. [Fit coefficients](fit.json) apply to column vectors (x, y, 1). No warp was applied to the source or area masks.
- **Six locations only.** ITr, PV, PR, PF, S2 in Burman and PRO in Rosa have only neighboring strokes or a tracer patch marked in violet. These paths must not be used as region borders.

## What changed alongside the open entries

ITc shares the revised VLA margin. In Rosa Figure 9A the thin lines on the sides of POm extend V2 and PO across folds. In Figure 10A the revised PO contour stops at POS as a visible component. The extent across POS toward POm is unknown. Its 15.50 mm² cannot stand for the whole of PO. The interactive Neighbors control compares these four revisions with the previous drawings. The original paper PDFs are unchanged.

## Inspect in ImageJ or Fiji

Use the exact source TIFF for each set. In the project, open the corresponding paper's figures folder and select the matching view. In the portable archive, the same TIFF is supplied in each imagej subfolder. Open the TIFF, hide its embedded overlay if necessary, then load the desired ZIP in ROI Manager. The coordinate system begins at the upper left of the source crop. Coordinates are in native image pixels.

| Archive | Contents | Interpretation |
| --- | --- | --- |
| RoiSet.zip | Full saved selections for that view | Contains the provisional outlines together with the existing measurements. |
| Open.zip | 83 open polylines | Visible margins, including some shared edges repeated under the two adjacent names. |
| Context.zip | 10 polylines | Nearby landmarks or a projection only. |
| Joins.zip | 4 polylines | Highlights of the short inferred portions of POd and VLA. |

Only applicable archives appear in each folder. One open line may be listed under both of the fields it helps locate. Do not add, fill or close the line selections. [Selection index](open_selections.csv) · [Polyline coordinates](open_vertices.csv). For closed selections, rois.json supplies the editable polygon paths. The area table uses fourfold supersampling and can differ slightly from counting pixels in the display mask.

## Evidence and verification

The review compares Burman Figure 9A with B–D and other frontal and parietal illustrations, Catania Figures 11A–B with 9–10 and 12–13, and Rosa Figures 5A–10A with their paired sections and summary figures. Sources are listed by entry. The original Peden and von Bonin plates and Neuenschwander's 1989 thesis were unavailable. Where the record supplied only an abstract, the review uses it for terminology or published relationships. No outline was imported from a different case.

- [ImageJ mask read-back](imagej_readback.csv) verified the overlay and ROI set against the mask stack on all 465 views, including source-only views checked for absence of selections. There were 2,022 saved selections, including outlines, across the project.
- [ImageJ line read-back](line_verification.csv) reopened 97 named polylines with 2,460 vertices, checking type, name and coordinates. They are separate from the area stacks.
- [Mask contact checks](mask_contacts.csv) report shared pixels. No interior overlaps remained after eroding both masks by two pixels. The three changed views kept identical base RGB pixels. Unchanged masks in these views matched their earlier versions.
- Both revised papers passed their local verification routines. The six changed measurements are excluded from specimen means. The 423 previously numeric specimen-region means and the species summary values stayed unchanged. Technical read-back verifies serialization and geometry. It cannot certify a biological border.
