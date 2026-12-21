# Partial tracings for 34 entries

[Interactive review](index.html) · [Printable comparisons](comparisons.pdf) · [All decisions](decisions.csv) · [Access to eight missing sources](source_access.csv) · [All comparison studies](references.csv)

All 34 remain open. This pass supersedes the open guides for these entries in the 43-region review. Existing area masks, analysis tables, neighboring contours and specimen means are unchanged. The earlier outline of POd, estimate of VLA and seven entries with only locations or evidence on a paired section are outside this pass.

The entries retain their original numbers. One entry is one named field on one target figure. A longer guide can include only a few more pixels. Shared strokes count under each label and have no area.

| Revision | Entries | What changed |
|---|---|---|
| Extended | 2, 16, 17, 18, 23, 50, 55, 60, 65, 71, 77, 78 | An additional portion of a margin could be followed. Some other parts were shortened. |
| Adjusted | 5, 7, 9, 10, 11, 13, 20, 21, 24, 26, 28, 32, 33, 34, 37, 94, 97, 98 | Corrected bends, band positions, shared contacts or dash endpoints. |
| Trimmed | 8, 36, 72 | Removed unsupported joins or split lines around obscured stretches. |
| Paired section | 43 | Added a presumptive septum on shrew section 11A. The target 11B remains open. |

## Inspect a result

Open the interactive review locally in a browser. Choose an entry and press **Inspect gap** to see one of the unresolved junctions. Use **Close-up** to return to the region. **Source only** hides the overlays. **Previous pass** shows the earlier guides in pink. The panel menu shows the other reconstructions and sections. The images are displayed in their own coordinates.

In ImageJ or Fiji, open the corresponding source.tif at its native size. Load Open.zip through the ROI Manager for the region guides. Load Context.zip separately where present. Both use open polylines. Select the three-digit entry prefix to avoid superimposed duplicates from shared contacts. The portable package includes a source crop for every view. In the main project use the same paper and view under flatmap_measurements → paper → figures → view → source.tif.

- **Blue** follows a gray transition zone or a thin printed field edge. A band has width. The line is a guide within that band.
- **Orange** follows a row of the authors’ gray dashes or a cytochrome oxidase gradient. The segments between consecutive dashes show the direction of the row. These are lower-confidence guides.
- **Violet** marks context. Examples include a fork of other fields, a thin divider without a secure field assignment and the isolated orbital fleck. They carry no field area.

## Evidence and limits

**Burman et al. 2008, Fig. 9A–D.** The four panels depict CJ58R with different injections. I aligned the dark tissue outlines and folds for inspection and compared the individual panels at high magnification. I used the visible gray bands and dashes to check each end. A tracer edge, a map cut or a fold alone cannot supply a missing areal division. The stored lines use panel A coordinates. The public injection inventory did not yield another CJ58R map.

**Catania et al. 1999, Figs. 11 and 12.** The 11A and 11B guides are independent. The [22 matched landmarks](section_matches.csv) and [fit](fit.json) from the previous pass were used for orientation. The 1.65-pixel median residual quantifies landmark alignment only. The dashed boundary in Fig. 12 is from another shrew. The retrieved 1995 text and figure descriptions concern a mole. The author bibliography resolves the page-number discrepancy.

**Rosa et al. 1993, Figs. 5–11.** I compared each flat map with its own section series and with the schematic. The thin strokes constrain the V4 and V2 contacts. The taper to TEO is missing. The 1994 study distinguishes POm from PO and POd, but does not place the hidden edges in cases 5 and 6. The [scan comparison](rosa_originals.csv) shows that decoded image hashes match for all 14 checked pages of the two copies of the source paper.

**Access.** I checked the journal records, publisher links, OpenAlex, Semantic Scholar, repository and lab copies, and the local reference library. For the thesis I checked the UFRJ catalogue, individual record and Pantheon repository. The [access log](source_access.csv) distinguishes the seven journal searches and one dissertation search from the [additional sources](references.csv). The 1995 text and captions were accessible. The remaining six articles and dissertation were not recovered in full. Links may depend on institutional access.

## Verification

The [100 selections](open_selections.csv) include 90 open margin guides and 10 contextual polylines across nine source views. [ImageJ readback](line_verification.csv) checked type, name, point count and coordinates for all 2,525 vertices. The [coordinates](open_vertices.csv) are native image pixels, with x increasing to the right and y increasing downward. [Endpoint changes](endpoint_changes.csv) compare each current line with its earlier record.

For the 28 Rosa polylines, I also sampled the original grayscale pixels along the line segments at intervals of at most one pixel and rounded to the nearest pixel. All 4,917 samples, including repeated endpoints, were at or below 160 on a 0–255 scale. This [ink check](rosa_line_check.csv) tests alignment only. Anatomical assignment still depends on the figure key and the related sections. It is unsuitable for broad gray transitions or stain gradients.
