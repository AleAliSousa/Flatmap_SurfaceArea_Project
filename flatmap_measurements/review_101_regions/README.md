# Second review of 101 cortical regions

[Inspect all 101 entries and eight adjacent corrections](index.html) · [Print the 71 entries with limits](still_limited.pdf) · [All decisions](decisions.csv) · [Limited entries](still_limited.csv) · [Saved selections](selections.csv)

The 101 rows come from the previous review's remaining list, in its original order. They refer to four papers and 12 measurement views. Some refer to the same label in different animals. Entry 45 is one grouped request. All coordinates belong to the corresponding source crop, in pixels from the upper left. The viewer includes the source images and works offline.

| Paper | Individual outline | Open | Joint only | Component | Names unresolved | Total |
|---|---:|---:|---:|---:|---:|---:|
| Burman et al. 2008 | 18 | 31 | 6 | 7 | 0 | 62 |
| Catania et al. 1999 | 0 | 2 | 0 | 1 | 0 | 3 |
| Felleman and Van Essen 1991 | 0 | 0 | 0 | 0 | 1 | 1 |
| Rosa et al. 1993 | 12 | 10 | 12 | 1 | 0 | 35 |
| **Total** | **30** | **43** | **18** | **9** | **1** | **101** |

## Interpreting the review

The 30 individual outlines are provisional readings of the printed maps. Only the 12 Rosa observations in this category have metric calibration. The 43 open entries lack a reproducible perimeter. The viewer shows supported arcs or nearby landmarks for 42. Catania S1 has no stable arc in that section. The 18 joint entries share nine selections, each counted once. Nine further entries have only a component. The grouped entry has CA1, CA3 and three subicular strips identified by position. No grouped total was added.

The 53 distinct selections corresponding to the list comprise 40 additions, six redrawn outlines and seven earlier outlines retained after inspection. An additional eight neighboring contours were redrawn. Eight earlier Burman drafts lost their individual areas. S2, CM, ER and area 36 are now open. MST, A1, R and DA are represented only in shared selections. The previous drafts are available as pink dashed overlays in the viewer. In the tables an empty area means unknown. The measurement table in each paper contains other observations too.

- **Burman**. PDF p. 9, Figure 6, shows clipped dorsal projections. Jaw and face masks are nested within M1 and cannot be added to it. The caption gives 1 μm for the whole-brain panel. Figure 9 on PDF pp. 11–13 repeats CJ58R with four tracer injections. Panel A supplies the coordinates. B–D clarify overprints. Gray transition zones were traced near their centers. Dashes are estimates and continuous strokes can be folds. The bar has no stated length. All Burman results remain pixel-only. DA+DI, A1+R and MTc+MST are joint estimates. MT is excluded from the last one.
- **Catania**. Figure 11B on PDF p. 14 provides an approximate visible A1 stain crescent and a local 1 mm bar. Section A supplies anatomical context. S1 and S2 in B remain open.
- **Felleman and Van Essen**. The composite in Figure 2, PDF p. 4, has a 1 cm map bar. The grouped subicular leader and the supplied color key do not assign individual names. Strips 1–3 run from TH toward CA1.
- **Rosa**. Figures 5A–10A, PDF pp. 10, 12, 14, 16, 18 and 20, have local 10 mm bars without shrinkage correction. See printed pp. 834–835 and Figure 5 for limits of myeloarchitectural separation and line conventions. Each animal has an approximate combined V3+DM outline plus separate DI and V4. Figure 8 has a medial POm component. The six TVP entries, POm in Figures 9 and 10, and POd and PRO in Figure 10 remain open. Thick folds and tracer patches do not establish their missing borders.

The eight additional edits concern Burman 3b and the Rosa neighbors V4t in Figures 5 and 6, LIP in Figures 7, 8 and 10, and V2 and PIP in Figure 8. Use the adjacent corrections filter to inspect them.

## Files and checks

The current contours are in each view's rois.json. In Fiji open source.tif with its overlays or import RoiSet.zip once. Masks.tif.zip holds the corresponding binary stack in selection order. Do not load both ROI sets into the same analysis. The portable archive contains the 12 reviewed views and their per-paper tables. The full project has the rebuild scripts, complete datasets and prior versions. The open_guides.csv file contains ordered vertices by entry and segment. These guides have no area and should be kept open.

The source and mask comparison in the viewer uses the exported binary contours, simplified for display by at most 0.36 pixel. The tables use the supersampled polygon areas. Adjoining binary masks may touch or share edge pixels. At the MT cutout, for example, 21 pixels are half covered on each side. The two fractional coverages sum to one there. The only intersections surviving a two-pixel erosion in the 12 reviewed views were the three intended face masks within M1.

All 48 project datasets passed their saved-file checks. ImageJ read back 465 views with 2,020 selections, including 36 outlines. This verifies the saved files, scale metadata and pixel correspondence. Anatomical decisions still depend on the source conventions and the uncertainty described for each entry. No corrected or added observation from this review enters a specimen mean. All 423 existing nonmissing specimen means and both species summary tables were unchanged.

- [Technical verification](technical_verification.csv) and [ImageJ read-back](imagej_readback.csv) cover the complete project.
- [Border contacts](contact_checks.csv) and [image edge distances](image_checks.csv) cover the 12 reviewed views. Use the paper, view and label as keys. The numerical ID belongs to the whole-project scan. Image distances refer to the nearest contrast edge in the source crop. Text, shading, deposits and fold lines also generate contrast, so these distances cannot establish anatomical identity.
