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
