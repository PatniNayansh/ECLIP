"""
ECLIP processing layer — Phase 3. Not yet implemented.

Responsibility: apply the Vakkari et al. (2019) SNR post-processing algorithm to
ingested Halo lidar data, using the upstream `doppy` package as the algorithm engine.

This module is a thin, site-aware wrapper around `doppy.product.Stare.from_halo_data()`
and related doppy product constructors. It adds:
- Variant-specific calibration: selects the correct SNR correction coefficients for
  System 289's confirmed StreamLine variant (open question Q5; ADR-0006).
- Pipeline integration: consumes storage-layer NetCDF objects and writes corrected
  NetCDF back to the storage layer.
- Per-site processing: handles both measurement sites independently with the same code.

Scientific reference:
    Vakkari, V. et al. (2019). "A novel post-processing algorithm for Halo Doppler
    lidars." Atmospheric Measurement Techniques, 12, 839-852.
    DOI: 10.5194/amt-12-839-2019

Acceptance criterion for Phase 3: reproduce a figure from Vakkari et al. (2019)
(e.g., Fig. 4 or Appendix A histograms) on a known dataset.

See docs/api-doppy.md for the doppy API this module calls.
See CLAUDE.md §11 Phase 3 for the full deliverable list.
"""
