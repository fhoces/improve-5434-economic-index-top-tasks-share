"""One command: python3 code/run_all.py <inputs folder> [<out folder>]

<inputs folder> holds the authors' release folders release_2026_03_24/ and release_2026_01_15/ as posted.
Writes the top-ten shares (primary rule, then the diagnostics), internal checks and the choices. The comparison with the report's
printed numbers is made by test/check_targets.py, which this script calls at the end.
"""
import os
import subprocess
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from settings import CHOICES, FILES, MAIN, SETTINGS  # noqa: E402
from topshare import SPECIAL, load_task_rows, task_table, top_share  # noqa: E402


def main(inputs, out):
    os.makedirs(out, exist_ok=True)
    rows, checks, diag = [], [], []
    for name, rel in FILES.items():
        path = os.path.join(inputs, rel)
        if not os.path.exists(path):
            raise SystemExit(f"missing input: {rel} (expected under {inputs})")
        d = load_task_rows(path, geography=SETTINGS["geography"], facet=SETTINGS["facet"])
        levels = sorted(d.level.unique().tolist())
        diag.append(f"{name}: levels of facet onet_task at global: {levels}; variables: {sorted(d.variable.unique().tolist())}")
        t = task_table(d, level=SETTINGS["level"])
        n_tasks = int((~t.index.isin(SPECIAL)).sum())
        total_pct = t.pct.sum()
        special = {s: (float(t.pct.get(s, float('nan'))), float(t["count"].get(s, float('nan')))) for s in SPECIAL}
        diag.append(f"{name}: {n_tasks} task statements; sum of onet_task_pct over all rows = {total_pct:.6f}; "
                    f"sum of counts = {t['count'].sum():.0f}; special rows (pct, count) = {special}")
        checks.append((f"{name}: shares of the facet sum to 100 (none and not_classified included)",
                       f"{total_pct:.6f}", "100", abs(total_pct - 100) < 0.01))
        cnt_share = 100 * t["count"] / t["count"].sum()
        maxdiff = float((cnt_share - t.pct).abs().max())
        checks.append((f"{name}: shares from counts equal the published pct (largest gap)", f"{maxdiff:.2e}", "< 1e-6",
                       maxdiff < 1e-6))
        for rule in ("primary", "A", "B"):
            s, top, kth, ties = top_share(t, rule=rule, k=SETTINGS["k"])
            s_cnt = top_share(t, rule=rule, k=SETTINGS["k"], share="count")[0]
            rows.append({"file": name, "rule": rule, "top10_share": round(s, 3), "top10_share_from_counts": round(s_cnt, 3),
                         "rank10_value": round(kth, 4), "rows_tied_at_rank10": ties, "n_tasks": n_tasks})
            if rule == "primary":
                top.rename("onet_task_pct").reset_index().rename(columns={"cluster_name": "task"}).assign(
                    rank=range(1, len(top) + 1)).to_csv(os.path.join(out, f"top10_{name}.tsv"), sep="\t", index=False)
        top1 = t.pct[~t.index.isin(SPECIAL)].max()
        diag.append(f"{name}: share of the single most common task = {top1:.3f}")
        del d, t
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(out, "shares.tsv"), sep="\t", index=False)
    with open(os.path.join(out, "internal_checks.txt"), "w") as f:
        for c in checks:
            f.write(f"{'PASS' if c[3] else 'FAIL'}\t{c[0]}\tours {c[1]}\texpected {c[2]}\n")
    with open(os.path.join(out, "diagnostics.txt"), "w") as f:
        f.write("\n".join(diag) + "\n")
    pd.DataFrame(CHOICES, columns=["switch", "value", "alternatives", "place_in_report", "reason"]).to_csv(
        os.path.join(out, "choices.tsv"), sep="\t", index=False)
    print(res.to_string(index=False))
    print(open(os.path.join(out, "internal_checks.txt")).read())
    target = os.path.join(HERE, "..", "test", "check_targets.py")
    if os.path.exists(target):
        subprocess.run([sys.executable, "-I", target, out], check=True)
    if not all(c[3] for c in checks):
        raise SystemExit("an internal check failed")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "out"))
