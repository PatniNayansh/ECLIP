# src/eclip/validation/ — Phase 4.5: Cross-Source Validation

This package aligns ECLIP lidar retrievals in time and space with external reference
datasets (NYCCAS, community sensor networks) and produces agreement metrics that feed
the parity dashboard and per-detection confidence tiers.

Cross-source validation is **mandatory**, not optional (CLAUDE.md §6). ECLIP processed
outputs must be alignable with at least NYCCAS before any hotspot detection results are
reported to partners or published.

See CLAUDE.md §11 Phase 4.5 for the full deliverable list.
See `docs/glossary.md` for definitions of NYCCAS, parity dashboard, and confidence tier.

---

## Planned contents (Phase 4.5)

| Module | Purpose |
|---|---|
| `nyccas.py` | NYCCAS ingestion adapter — reads NYC Community Air Survey data (format/access: Q6) |
| `community_sensors.py` | Community sensor network adapter — reads low-cost sensor data (network: Q3) |
| `align.py` | Spatiotemporal alignment: co-locates ECLIP and reference data in shared grid |
| `metrics.py` | Agreement metrics: bias, RMSE, Pearson r, spatial coverage |
| `confidence.py` | Assigns high / medium / low confidence tiers per hotspot detection |

## Open questions that block Phase 4.5

- **Q3** — Community sensor network identity unknown. `community_sensors.py` cannot be
  written until confirmed.
- **Q6** — NYCCAS data access method unknown. `nyccas.py` cannot be written until confirmed.

## Interface with adjacent modules

- **Upstream:** reads product NetCDF from `src/eclip/storage/` and product objects from
  `src/eclip/products/`.
- **Downstream:** feeds agreement metrics and confidence tiers to
  `src/eclip/visualization/` (parity dashboard, candidate source list).
- **External:** queries NYCCAS and community sensor APIs / files.
