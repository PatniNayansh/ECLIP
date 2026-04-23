"""
ECLIP derived products layer — Phase 4. Not yet implemented.

Responsibility: compute scientifically meaningful quantities from the SNR-corrected
lidar data produced by the processing layer.

Products implemented in this phase (each in its own submodule):
- Attenuated aerosol backscatter (β) — from Stare; units: m⁻¹ sr⁻¹.
- Radial velocity uncertainty (σ_vr) — from Stare; units: m s⁻¹.
- Vertical velocity variance (σ²_w) — from Stare; units: m² s⁻².
- Mixing layer height (MLH) — derived from σ²_w threshold; units: m AGL.
- Wind Profile — horizontal wind speed and direction vs. height from VAD scans;
  produced via doppy.product.Wind (see docs/api-doppy.md).

Each product module must:
1. Include a docstring citing the algorithm reference (paper, equation number).
2. Define every threshold / coefficient as a named constant with a source comment.
3. Have its own unit test suite under tests/eclip/unit/.
4. Write output to the storage layer via src/eclip/storage/.

See CLAUDE.md §11 Phase 4 for the full deliverable list.
See docs/glossary.md for term definitions (β, σ_vr, σ²_w, MLH, Wind Profile).
"""
