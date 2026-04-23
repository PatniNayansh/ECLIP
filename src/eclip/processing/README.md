# src/eclip/processing/ — Phase 3: SNR Post-Processing

This package applies the Vakkari et al. (2019) SNR post-processing algorithm to
ingested Halo lidar data. It is the core scientific contribution of ECLIP: improving
detection sensitivity by ≥5× by correcting the instrument noise floor.

This module is a thin, site-aware wrapper around `doppy.product.Stare.from_halo_data()`
and related doppy product constructors. ECLIP does not reimplement the algorithm —
it calls the upstream engine and adds pipeline integration.

See CLAUDE.md §11 Phase 3 for the full deliverable list.
See `docs/api-doppy.md` for the doppy API this module calls.
See `docs/decisions/ADR-0006-streamline-variant.md` (placeholder) for the variant
confirmation that must precede Phase 3 calibration.

---

## Planned contents (Phase 3)

| Module | Purpose |
|---|---|
| `snr.py` | Thin wrapper: calls `doppy.product.Stare.from_halo_data()` with site-specific options |
| `calibration.py` | Variant-specific calibration constants for System 289 (depends on ADR-0006 / Q5) |
| `pipeline.py` | Orchestrates ingestion → SNR correction → storage write for one site-day |

## Acceptance criterion

Reproduce a figure from Vakkari et al. (2019) (e.g., Fig. 4 or Appendix A histograms)
on a known dataset. This is the Phase 3 exit gate — do not proceed to Phase 4 without it.

## Open questions that block Phase 3

- **Q5** — StreamLine variant for System 289 unknown. Calibration coefficients differ
  across StreamLine / Pro / XR (ADR-0006). This blocks `calibration.py`.
- **Q11** — Sample data needed for the acceptance-criterion reproduction test.

## Interface with adjacent modules

- **Upstream:** reads from `src/eclip/storage/` (ingested NetCDF).
- **Downstream:** writes corrected NetCDF back to `src/eclip/storage/`.
- **doppy dependency:** calls `doppy.product.Stare`, `doppy.product.Wind` — see
  `docs/api-doppy.md`.
