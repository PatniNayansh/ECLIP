# ADR-0005: Open-Source License
Date: 2026-04-26
Status: Proposed (placeholder — open question Q7; decision required before any public release)

## Context

ECLIP is a research software project developed at Columbia University's EFPL lab, co-designed
with SBU, SIUC, and NYCDOH, and tied to a public-health mission. The license governs:

- Whether partner organizations (NYCDOH, community groups) can use the software without legal
  friction.
- Whether the student-facing notebooks and pipeline code can be freely redistributed as
  course materials.
- Whether downstream researchers can build on ECLIP without IP barriers.
- Compatibility with the upstream `doppy` license (check `doppy`'s LICENSE file before
  deciding — ECLIP is a fork and the chosen license must be compatible).

Open questions blocking this decision:

- **Q7**: What license does Columbia University / EFPL require or prefer for externally
  released research software?
- What is the upstream `doppy` license, and does it constrain ECLIP's choices?
- Are there any grant terms (seed funds, NSF, EPA, NYC agency) that mandate a specific
  open-access or open-source license?
- Do any partner agreements (NYCDOH data use agreement, community sensor network ToS)
  impose additional restrictions?

## Decision

**TBD.** To be filled in once Q7 is resolved and any applicable grant/partner terms are
reviewed with the PI and Columbia's Office of Research.

## Alternatives considered

### MIT License
Maximally permissive. Easiest for partners, students, and downstream researchers to use.
No copyleft obligations. Common in scientific Python ecosystem.
**Risk:** allows proprietary forks without contribution back.

### Apache 2.0
Permissive with explicit patent grant. Preferred by some institutions and companies.
Compatible with most other licenses. Similar practical effect to MIT for this project.

### GPL v3
Copyleft — any derivative must also be open-source. Strongest guarantee that ECLIP
improvements remain in the commons. **Risk:** may conflict with partner data-use agreements
or institutional IP policies; incompatible with some permissively-licensed dependencies.

### Creative Commons (data/notebooks only)
CC-BY or CC-BY-SA for datasets and notebooks, combined with MIT/Apache for code.
Precedent in scientific publishing. Adds complexity of dual licensing.

## Consequences

**Until resolved:**
- No public release of ECLIP code should be made.
- The `LICENSE` file at repo root should remain as inherited from upstream `doppy`.

**Once resolved:**
- Update `LICENSE` at repo root.
- Add SPDX header comments to all `src/eclip/` files if required by chosen license.
- Document the license in `README.md` and any published partner briefs.
- Record the grant/partner terms that informed the decision here.
