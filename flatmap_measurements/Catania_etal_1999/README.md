# Catania et al. (1999): cortical organization in shrews

[101-region review](../review_101_regions/index.html) · [Individual decisions](../review_101_regions/decisions.csv) · [Earlier comparison](../review_2026-12-19/index.html)

All 14 numbered figures and their panel roles are listed in [the figure inventory](documentation/figure_inventory.csv). Ten views contain 25 provisional field envelopes or stain components and 17 nested subdivisions. The field envelopes come from individual case drawings from Figures 3–10 and 13, plus the CO-dark V1 oval and approximate A1 crescent in Figure 11B. Figures 11A and 12 are preserved as source-only views with explicit missing values because their histological field transitions do not support defensible complete contours in this scan.

The 17 component areas in Figures 3–6, 9 and 13 are already contained in the combined somatosensory area. Adding them to the parent would double-count tissue. See the [December comparison](../review_2026-12-19/index.html).

- [Source and saved tracing](review/gallery.html)
- [Editable per-view geometry](figures/)
- [Measurements and explicit missing fields](data/measurements.csv)
- [Methods, calibration and specimen identity](documentation/methods.md)

Figures 11A/B are adjacent sections from one hemisphere; Figure 12 is from a second specimen. Receptive-field body drawings and Figure 14's overlay are not additional cortical cases. Each measured view uses its own printed scale bar. No view has an independently defensible whole-neocortex outline, so whole-neocortex percentages and whole-hemisphere case summaries remain unavailable. The calibrated areas measure the printed drawings or visible section geometry; they are not corrected intrinsic cortical surface areas.

Rebuild from the canonical JSON with `python scripts/measure_flatmaps.py --rebuild`, then run `python scripts/measure_flatmaps.py --verify`. Native ImageJ ROI and mask read-back is performed during rebuild when Java 17+ and ImageJ/Fiji are available. The `review/` source/tracing pair is the visual check; file and geometry checks alone do not certify the anatomical border.
