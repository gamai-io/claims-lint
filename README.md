# claims-lint

Wired into eleven repositories (2026-11-30): `gama-mandate`, `gamai-guard`, `gamai-tripwire`,
`gamai-trust`, `proofgate-runtime`, `gamai-plugins`, `sigil-profile`, `gama-l`, `crossnode-bench`,
`agent-authz-bench`, `floor-copilot`.
Every README passes `--strict`; the backlog went from 33 findings to 0, and each fix added the artefact the number
came from rather than deleting the number.

A number in a README is a promise. This linter flags measured figures (`%`, `ms`, `pass rate`,
`n=`, `x faster`, `N of M`) that have **no command, explicit N or named source** in their section
(±4 lines in a long section). A date alone is not proof, and neither is the word "measured".

```bash
python3 claims_lint.py README.md            # report only
python3 claims_lint.py README.md --strict   # exit 1 on findings
```

Use it in CI **non-strict at first** (report), then strict once the backlog is clean. It is a
reminder, not a proof: a line can still cite a command that does not work.

CI snippet:

```yaml
- run: |
    curl -fsSL https://raw.githubusercontent.com/gamai-io/claims-lint/main/claims_lint.py -o /tmp/cl.py
    python3 /tmp/cl.py README.md
```

Apache-2.0.

## What it looks like

```console
$ claims-lint paper.md
### paper.md  (1 bez dokaza)
  14: Accuracy is 85.7 percent, much better than before.

ukupno: 1 linija bez komande/datuma/N u 1 fajlova
```

A line passes when it carries a command or source reference and a date:

```
Accuracy 85.7% (src/bench.py --n 1581, 2026-12-06).      # passes
not reproducible: 85.7% accuracy, hardware differs.      # passes — honesty is accepted
```

Exit code is 0 by default (report mode); `--strict` returns 1 when anything is flagged, which is
what the GitHub Action uses.

## Use it in CI

```yaml
- uses: gamai-io/claims-lint@v0.2.2
  with:
    paths: "docs README.md"
    fail-on: error
```

Or directly:

```bash
pip install claims-lint==0.2.2
claims-lint docs/ README.md
```

It exits non-zero when a measured number has no command, no explicit N and no date next to it.
