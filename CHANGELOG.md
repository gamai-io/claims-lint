# Changelog

## 0.2.0 — 2026-11-30

- **A named artefact is proof.** The rule demanded a command; a README that names `bench/published_numbers.json`,
  `reports/test.json`, `invoice_extract.py` or another repository's dataset has a source a reader can open. The
  pattern now accepts those, which cleared 15 of 33 findings without weakening the rule for a bare number.
- **First real sweep across eleven repositories**: 33 findings, all fixed by adding the artefact to the paragraph;
  none by deleting a number. All eleven now pass `--strict`, and each repository has a `claims.yml` workflow.
- Not proved by this: that the artefact still contains the number (that is the per-repo test), or that the command
  runs (that is CI). This tool catches the number with no source at all, which is the common case.
## 0.2.0 — 2026-11-29

- **The regex now matches how this portfolio writes claims.** The first version matched `%`, `ms`,
  `x faster` and `n=` while every number here is written `25/30`, `64 of 80`, `0 of 360`; it reported 21
  findings on the portfolio and all 21 were false positives, while the least reproducible document passed
  clean. Fractions and `N of M` are claims now.
- **A date is no longer accepted as proof**, and neither is the word "measured"; a command or an explicit
  N is required.
- **A table is proven by a command anywhere in the file**; prose needs a proof in its own section. The
  ±4-line-only window was the reason a table backed by one script looked unbacked.
- `pyproject.toml` + console script, and the committed `.pyc` is gone.