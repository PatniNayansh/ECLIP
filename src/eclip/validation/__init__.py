"""
ECLIP cross-source validation layer — Phase 4.5. Not yet implemented.

Responsibility: align ECLIP lidar retrievals in time and space with external reference
datasets (NYCCAS, community sensor networks) and produce agreement metrics that feed
the parity dashboard and per-detection confidence tiers.

This module owns:
- NYCCAS ingestion adapter: reads NYC Community Air Survey data.
  Access method depends on open question Q6 (public download / API / NYCDOH feed).
- Community sensor adapter: reads low-cost sensor network data.
  Network identity depends on open question Q3 (PurpleAir or other).
- Spatiotemporal alignment: co-locates ECLIP and reference data in a shared
  time window and spatial grid.
- Agreement metrics: bias, RMSE, Pearson correlation, spatial coverage — computed
  per site, per time period, per hotspot candidate.
- Confidence tier assignment: outputs high / medium / low tier per detection,
  feeding into Phase 5 visualization and partner briefs.
  Methodology recorded in docs/decisions/ADR-0007 (placeholder).

Cross-source validation is mandatory, not optional (CLAUDE.md §6).

See CLAUDE.md §11 Phase 4.5 for the full deliverable list.
See docs/glossary.md for definitions of NYCCAS, parity dashboard, confidence tier.
"""
