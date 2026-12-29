"""Compare our top-ten shares with the numbers the report prints. Printed targets live here only.

Match rule (frozen): within 4 percent in levels and the same direction, AND rounds to the printed digits (two-digit numbers).
Usage: python3 test/check_targets.py <out folder>
"""
import os
import sys

import pandas as pd

TARGETS = [  # (file, printed, place in the report, role)
    ("claude_ai_2026_02", 19, "chapter 1 summary and Figure 1.1: 'the top 10 tasks made up 19% of all traffic in February'", "main"),
    ("claude_ai_2025_11", 24, "same sentence: 'down from 24% in November'", "main"),
    ("api_2026_02", 33, "conclusion: 'the top 10 O*NET tasks now accounting for 33% of traffic'", "side"),
]


def match(ours, printed):
    band = abs(ours / printed - 1) <= 0.04
    digits = round(ours) == printed
    return band and digits, band, digits


def main(out):
    res = pd.read_csv(os.path.join(out, "shares.tsv"), sep="\t")
    lines = []
    for rule in ("primary", "A", "B"):
        vals = {}
        for f, printed, place, role in TARGETS:
            ours = float(res[(res.file == f) & (res.rule == rule)].top10_share.iloc[0])
            vals[f] = ours
            ok, band, digits = match(ours, printed)
            tag = "MATCH" if ok else "MISS"
            kind = role if rule == "primary" else f"diagnostic ({role})"
            lines.append(f"{tag}\trule {rule}\t{kind}\t{f}\tours {ours:.3f}\tprinted {printed}\twithin 4%: {band}\t"
                         f"rounds to printed: {digits}\t{place}")
        down = vals["claude_ai_2026_02"] < vals["claude_ai_2025_11"]
        lines.append(f"{'MATCH' if down else 'MISS'}\trule {rule}\tdirection\tFebruary below November\t"
                     f"{vals['claude_ai_2026_02']:.3f} < {vals['claude_ai_2025_11']:.3f}: {down}")
    with open(os.path.join(out, "checks.txt"), "w") as fh:
        fh.write(open(os.path.join(out, "internal_checks.txt")).read())
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1])
