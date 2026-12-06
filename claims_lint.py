#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""claims_lint — no number without a command, an explicit N or a named source.

Flags a line that states a measured number (%, ms, pass rate, x faster, n=, ``N of M``)
unless the prose around it (its section, or +-4 lines in a long section) contains a
reproducer (a command), an explicit N, a named artefact/script, a "Source:", or the line
already says the number is not reproducible. A date alone is not proof, and neither is
the word "measured": anyone can write a date next to a number.

Usage: python3 claims_lint.py README.md [more.md ...] [--strict]
Exit: 0 clean, 1 findings (only with --strict), always prints findings.
"""
import re
import sys

# The portfolio writes its claims as "25/30", "64 of 80", "0 of 360" and "68.0%"; the first version of
# this regex matched none of those, which is why it reported 21 findings on the portfolio and all of them
# were false positives while the unreproducible numbers passed. Fractions and "N of M" are now claims.
NUM = re.compile(
    r"(\d[\d.,]*\s*%"
    r"|\d[\d.,]*\s*(ms|µs|us?s)\b"
    r"|\b\d+\s*/\s*\d+\b"
    r"|\b\d+\s*(of|od)\s*\d+\b"
    r"|\bpass rate\b|\baccuracy\b|\bhit rate\b"
    r"|\d+\s*x\s*(faster|brže)"
    r"|\bn\s*=\s*\d+)", re.I)
# A date is not proof and the word "measured" is not proof. Either a command, an explicit N, or a
# sentence that says the number is not reproducible.
PROOF = re.compile(
    r"(`[^`]*(python|make|\./|bash|pytest|curl|gh |sbatch)[^`]*`"
    r"|```"
    r"|Source:|source:"
    r"|\b\d+\s*(of|od)\s*\d+\b"
    r"|\bn\s*=\s*\d+"
    r"|not reproduc|nije reproduc"
    # a named artefact or script is a source: a reader can open it and re-run it
    r"|\b(bench|tools|reports|spec|docs|case-study|dataset)/[\w./%-]+"
    r"|\b[\w.-]+\.(py|json|jsonl|csv|md|ttl)\b"
    r"|zahtijeva|requires [a-z]+ [a-z]+\b)", re.I)


def _section(lines, index):
    """The prose around a claim is its section, not four lines: a table is proven by the paragraph above."""
    start = 0
    for i in range(index, -1, -1):
        if lines[i].lstrip().startswith("#"):
            start = i
            break
    end = len(lines)
    for i in range(index + 1, len(lines)):
        if lines[i].lstrip().startswith("#"):
            end = i
            break
    return start, end


def check(path, window=4):
    out = []
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    for i, line in enumerate(lines):
        if not NUM.search(line):
            continue
        if line.lstrip().startswith("|"):
            # a table is usually proven by one command for the whole document; a table that is not
            # backed anywhere in the file is still a finding
            if PROOF.search("\n".join(lines)):
                continue
        lo, hi = _section(lines, i)
        if hi - lo > 60:                     # a huge section proves nothing; fall back to the window
            lo, hi = max(0, i - window), min(len(lines), i + window + 1)
        if PROOF.search("\n".join(lines[lo:hi])):
            continue
        out.append((i + 1, line.strip()[:150]))
    return out


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    strict = "--strict" in argv
    files = [a for a in argv if not a.startswith("-")]
    total = 0
    for f in files:
        found = check(f)
        total += len(found)
        if found:
            print(f"\n### {f}  ({len(found)} bez dokaza)")
            for ln, txt in found:
                print(f"  {ln}: {txt}")
    print(f"\nukupno: {total} linija bez komande/datuma/N u {len(files)} fajlova")
    return 1 if (strict and total) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
