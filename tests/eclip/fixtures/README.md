# tests/eclip/fixtures/ — Bundled Sample Data

Small sample data files for use in ECLIP unit and integration tests. All files here
are tracked in git and must stay small (< 1 MB per file, < 5 MB total for this directory).

Large datasets (full days of `.hpl` files, multi-day archives) belong in `data/` at the
repo root, which is `.gitignored`. See `data/README.md`.

---

## What to put here

- One or two short `.hpl` files covering each scan mode (VAD, Stare) — enough profiles
  to exercise the parser without bloating the repo.
- A matching `Background_ddmmyy-HHMMSS.txt` file for the Stare sample.
- A small WindCube `.nc` file if WLS200S support is needed.
- Any synthetic / hand-crafted test inputs for edge-case unit tests.

## Status

TODO — sample files not yet available. Request a small bundle from the lab (open
question Q11) before writing Phase 1 integration tests.

## Conventions

- Name files descriptively: `sample_stare_20250601.hpl`, `sample_vad_20250601.hpl`.
- Add a one-line entry to this README for every file added.
- Never commit real field data containing personal or sensitive site information
  without confirming with the PI first.
