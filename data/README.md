# data/

Local data directory — **almost entirely `.gitignored`**.

Raw instrument files, processed NetCDF archives, and downloaded reference datasets are
stored here during local development. They are never committed to the repository because
they are too large, may contain sensitive site information, or are reproducible from
the pipeline itself.

The primary long-term store is **AWS S3** (see CLAUDE.md §5 and ADR-0004). This local
directory is a staging layer only.

## What IS tracked in git

| Path | Contents |
|---|---|
| `data/README.md` | This file |
| `data/samples/` | Small sample files for tests (see `tests/eclip/fixtures/`) |

## What is NOT tracked (gitignored)

- `data/raw/` — raw `.hpl` and `Background_*.txt` files from the instrument
- `data/processed/` — local NetCDF output from the pipeline
- Any downloaded NYCCAS or community-sensor reference files

## Directory layout (local only)

```
data/
├── raw/
│   ├── site_a/       # TODO: site ID pending Q2
│   └── site_b/
├── processed/
│   ├── site_a/
│   └── site_b/
└── samples/          # Tracked in git — keep small
```

## Getting data

- **Sample files for tests:** request from the lab (open question Q11).
- **Full datasets:** pull from S3 once configured (open question Q9).
- **NYCCAS data:** see open question Q6 for access method.
