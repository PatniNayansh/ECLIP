# ADR-0004: Storage — AWS S3 as primary store, local NetCDF as staging
Date: TBD
Status: Proposed (placeholder — written during Phase 0 scope update; decision to be finalized in Phase 2)

## Context

ECLIP runs at two 24/7 measurement sites. The original CLAUDE.md assumed daily NetCDF files written locally. The updated scope (see `CLAUDE.md` §5) requires **AWS S3 as the primary long-term store**, with local NetCDF as a staging layer and nightly offload to S3.

Open questions blocking this ADR:
- **Q9**: Existing AWS account or new? Budget ceiling from seed funds? Region?
- Bucket-naming convention across two sites.
- Object-key scheme (by site / date / scan mode).
- Lifecycle policy (hot / warm / glacier).
- Access control — who can read, who can write.
- Checksum and idempotency strategy for the sync.

## Decision

**TBD.** To be filled in once Q9 is resolved and the Phase 2 storage-layer design is reviewed.

## Alternatives considered

- Local NetCDF only (rejected — does not meet updated scope).
- S3 only, no local staging (rejected — field sites have intermittent connectivity; local staging is a reliability buffer).
- A database-backed store (rejected — atmospheric community expects NetCDF/CF conventions).

## Consequences

TBD.
