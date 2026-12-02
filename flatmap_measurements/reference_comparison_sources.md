# Published area values as checks on flatmap tracings

The canonical figure measurements and editable tracings live in each paper dataset here. Published numerical tables in Evo-M1-Trait-Data remain independent source items when they report case-level cortical areas or percentages. Use them in a paper dataset's optional `comparison/` workflow only after matching specimen, hemisphere, field definition, reconstruction, denominator, and units. Do not replace a trace with a published value or treat the comparison as visual signoff. Source text that gives only rough dimensions belongs in the paper dataset's `documentation/`, not in an Evo-M1 trait item.

## Source roles checked 26 November 2026

| Publication | Published value held in Evo-M1-Trait-Data | Flatmap use |
|---|---|---|
| Krubitzer, Manger, Pettigrew & Calford 1995 | Approximate A and V linear extents and two small auditory-patch areas; no standalone Evo-M1 item | Source-derived scale checks in [`Krubitzer_etal_1995/documentation/text_scale_checks.md`](Krubitzer_etal_1995/documentation/text_scale_checks.md). Do not turn length × width into a field-area measurement. |
| Krubitzer & Kaas 1990 | `Krubitzer_Kaas_1990_Table1`: eight visual-field percentages of whole neocortex for 20 primate cases | Candidate case-level reference for the matching traced publication. Match case and denominator before comparing percentages. |
| Catania et al. 1999 | `Catania_etal_1999_Table1`: reported absolute and percentage areas | Candidate reference; check case and field definitions. |
| Catania & Remple 2002 | `Catania_Remple_2002_Table1`: reported SI/neocortex values and within-SI percentages | Candidate reference; keep the distinct denominators separate. |
| Frost et al. 2000 | `Frost_etal_2000_TABLE1`: reported cortical field areas | Candidate reference; check source cases and boundaries. |
| Huffman et al. 1999 | `Huffman_etal_1999_TABLE2`: reported case areas and percentages | Candidate reference; some body-part fields overlap or nest, so do not sum them into SI. |
| Felleman & Van Essen 1991 | `Felleman_VanEssen_1991_Table2`: macaque map synthesis with absolute and percentage areas | Context or method-matched comparison; it is a secondary synthesis, not a new per-animal series. |
| Van Essen & Drury 1997 | `VanEssen_Drury_1997_Table1` and `VanEssen_Drury_1997_Text`: reported human cortical areas/ranges | Candidate contextual comparison; check specimen and surface definition before a numeric match. |

This is a source shortlist, not a completed comparison or a claim that every row has a matching tracing. For each attempted numeric comparison, place a frozen reference transcription/copy, citation, matching audit, script, and results in that paper's optional `comparison/` folder. If matching fails, record the mismatch and leave comparison values unpaired. Keep source-derived within-paper checks such as Krubitzer 1995 in `documentation/`.
