# Changelog

## 0.2.1 — 2026-12-03

- The test `test_a_date_nearby_is_accepted` still asserted the 0.1.x rule (a date counts as proof)
  although 0.2.0 deliberately stopped accepting a date or the word "measured". It failed on every run
  since. The test now asserts the shipped rule ("a date alone is flagged") and a second test covers
  "a date plus a command is accepted"; the module docstring and README said "date" too and are corrected.
- Repo names in the README were the pre-rename ones (`mandate`, `tripwire`, `sigil`); they now point at
  `gama-mandate`, `gamai-tripwire`, `sigil-profile`, `gama-l`.

## 0.2.0 — 2026-11-30

- **A named artefact is proof.** The rule demanded a command; a README that names `bench/published_numbers.json`,
  `reports/test.json`, `invoice_extract.py` or another repository's dataset has a source a reader can open. The
  pattern now accepts those, which cleared 15 of 33 findings without weakening the rule for a bare number.
- **First real sweep across eleven repositories**: 33 findings, all fixed by adding the artefact to the paragraph;
  none by deleting a number. All eleven now pass `--strict`, and each repository has a `claims.yml` workflow.
- Not proved by this: that the artefact still contains the number (that is the per-repo test), or that the command
  runs (that is CI). This tool catches the number with no source at all, which is the common case.
## 0.2.0 — 2026-11-29 (regex rewrite; the artefact rule followed on 11-30)

- **The regex now matches how this portfolio writes claims.** The first version matched `%`, `ms`,
  `x faster` and `n=` while every number here is written `25/30`, `64 of 80`, `0 of 360`; it reported 21
  findings on the portfolio and all 21 were false positives, while the least reproducible document passed
  clean. Fractions and `N of M` are claims now.
- **A date is no longer accepted as proof**, and neither is the word "measured"; a command or an explicit
  N is required.
- **A table is proven by a command anywhere in the file**; prose needs a proof in its own section. The
  ±4-line-only window was the reason a table backed by one script looked unbacked.
- `pyproject.toml` + console script, and the committed `.pyc` is gone.