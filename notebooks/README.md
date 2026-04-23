# notebooks/

Jupyter notebooks for ECLIP. Split into two subdirectories with different audiences
and stability expectations.

**Notebooks are exploratory and educational — not production code.** No pipeline logic
should live only in a notebook. If a notebook develops a useful algorithm, extract it
into `src/eclip/` with proper tests and documentation.

See CLAUDE.md §8 for the educational component context (SDEVU4650).

---

## Subdirectories

| Directory | Audience | Stability |
|---|---|---|
| [`research/`](research/) | Researchers and lab members | Exploratory — may break, may be incomplete |
| [`student/`](student/) | SDEVU4650 students | Stable — breaking changes mid-semester are a real cost |

## Conventions

- Use descriptive filenames: `YYYY-MM-DD_topic.ipynb` for research, `moduleN-topic.ipynb`
  for student notebooks.
- Clear all outputs before committing (keeps diffs readable).
- Every notebook starts with a markdown cell explaining its purpose, the date, and the
  author.
- Do not import from `src/eclip/` internal modules — only the public API. If a notebook
  needs something that doesn't exist in the public API yet, that is a signal to add it.
