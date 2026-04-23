# ECLIP Data Schema

This document specifies the NetCDF schema used by ECLIP for storing processed lidar data,
and the S3 key naming convention used for the primary long-term store.

**Status:** TODO — to be written in Phase 2 (Storage Layer).

---

## Scope

This document covers:
1. Local NetCDF file schema (dimensions, variables, attributes, units, CF conventions)
2. S3 bucket layout and key naming convention
3. Per-scan-mode schema differences (VAD vs. Stare)
4. Site tagging convention (required for two-site operation — see Q2)
5. File naming convention for `.hpl` raw staging

---

## NetCDF schema

TODO — Phase 2 deliverable. See ADR-0004 for the storage strategy decision.

Sections to fill in:
- Global attributes (instrument metadata, site ID, scan mode, CF conventions version)
- Dimensions (time, height / range_gate)
- Coordinate variables (time encoding, height in m AGL)
- Data variables per product (Stare, VAD/Wind, derived products)
- Flag/mask variables (QC flags, SNR mask)
- Units and standard_name per variable (CF-compliant where possible)

---

## S3 layout

TODO — Phase 2 deliverable. See ADR-0004 and open question Q9 (bucket name, region,
budget ceiling).

Proposed structure (subject to ADR-0004):
```
s3://<bucket>/
  raw/<site_id>/<yyyy>/<mm>/<dd>/
  processed/<site_id>/<product>/<yyyy>/<mm>/<dd>/
  validation/
  reports/
```

---

## Open questions affecting this document

- Q2 — site IDs depend on confirmed site locations
- Q9 — S3 bucket name, region, access credentials
