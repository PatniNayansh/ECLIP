# src/eclip/products/ — Phase 4: Derived Products

This package computes higher-level scientific quantities from the SNR-corrected lidar
data produced by the processing layer. These products are the scientific outputs of
ECLIP that feed the validation, visualization, and partner communication layers.

Each product lives in its own submodule with its own algorithm docstring, unit test
suite, and reference to the paper or textbook it implements.

See CLAUDE.md §11 Phase 4 for the full deliverable list.
See `docs/glossary.md` for definitions of each quantity.

---

## Planned contents (Phase 4)

| Module | Purpose |
|---|---|
| `backscatter.py` | Attenuated aerosol backscatter (β), m⁻¹ sr⁻¹, from Stare |
| `velocity_uncertainty.py` | Radial velocity uncertainty (σ_vr), m s⁻¹, from Stare |
| `vertical_variance.py` | Vertical velocity variance (σ²_w), m² s⁻², from Stare |
| `mixing_layer.py` | Mixing layer height (MLH), m AGL, from σ²_w threshold method |
| `wind_profile.py` | Horizontal wind speed/direction vs. height from VAD; wraps `doppy.product.Wind` |

## Documentation requirements (per CLAUDE.md §10.3)

Every function in this package must include:
- A docstring with the algorithm reference (paper title, DOI, equation number).
- Named constants for every threshold / coefficient with a comment citing the source.
- Parameter and return types with physical units.

## Interface with adjacent modules

- **Upstream:** reads corrected NetCDF from `src/eclip/storage/`.
- **Downstream:** writes product NetCDF to `src/eclip/storage/`; feeds
  `src/eclip/validation/` and `src/eclip/visualization/`.
- **doppy dependency:** `wind_profile.py` calls `doppy.product.Wind` — see
  `docs/api-doppy.md`.
