"""Tests on made-up files shaped like the authors' long files (same columns, global then country rows, the special rows none and
not_classified, an intersection facet whose pct sums to 100 within each task). Known answers by construction.
Planted errors (a wrong filter, a wrong aggregation, a wrong variable) must change the result and so fail the known-answer check.
Usage: python3 test/test_topshare.py
"""
import os
import sys
import tempfile

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
from topshare import load_task_rows, task_table, top_share  # noqa: E402

HEAD = ["geo_id", "geography", "date_start", "date_end", "platform_and_product", "facet", "level", "variable", "cluster_name", "value"]


def make_file(path, seed=1):
    rng = np.random.default_rng(seed)
    tasks = [f"Made-up task statement number {i}, with a comma" for i in range(60)]
    counts = {"global": dict(zip(tasks, np.sort(rng.integers(50, 4000, 60))[::-1].astype(float)))}
    counts["global"]["none"] = 9000.0          # larger than any task: ranked first if wrongly treated as a task
    counts["global"]["not_classified"] = 3000.0
    # countries with a different mix: the last tasks are common there, so summing geographies changes the top ten
    for geo in ("AA", "BB"):
        c = {t: float(v) for t, v in zip(tasks, rng.integers(10, 200, 60))}
        for t in tasks[-12:]:
            c[t] = float(rng.integers(5000, 9000))
        c["none"], c["not_classified"] = 400.0, 100.0
        counts[geo] = c
    rows = []
    for geo, c in counts.items():
        tot = sum(c.values())
        gtype = "global" if geo == "global" else "country"
        gid = "GLOBAL" if geo == "global" else geo
        base = [gid, gtype, "2026-02-05", "2026-02-12", "Made-up product"]
        rows.append(base + ["usage", 0, "usage_count", "", tot])
        for t, v in c.items():
            rows.append(base + ["onet_task", 0, "onet_task_count", t, v])
            rows.append(base + ["onet_task", 0, "onet_task_pct", t, 100 * v / tot])
        for t, v in c.items():  # intersection facet: pct within task, sums to 100 per task
            y = float(rng.integers(1, int(v) + 1))
            for cat, n in (("yes", y), ("no", v - y)):
                rows.append(base + ["onet_task::task_success", 0, "onet_task_task_success_count", f"{t}::{cat}", n])
                rows.append(base + ["onet_task::task_success", 0, "onet_task_task_success_pct", f"{t}::{cat}", 100 * n / v])
    pd.DataFrame(rows, columns=HEAD).to_csv(path, index=False)
    g = counts["global"]
    tot = sum(g.values())
    real = sorted((v for k, v in g.items() if k not in ("none", "not_classified")), reverse=True)[:10]
    return {"primary": 100 * sum(real) / tot,
            "A": 100 * sum(sorted(g.values(), reverse=True)[:10]) / tot,
            "B": 100 * sum(real) / (tot - g["none"] - g["not_classified"])}


def close(a, b):
    return abs(a - b) < 1e-9


def main():
    fails = []
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "made_up.csv")
        known = make_file(p)
        d = load_task_rows(p, chunksize=97)  # small chunks so that the chunked reader is exercised
        t = task_table(d)
        for rule in ("primary", "A", "B"):
            got = top_share(t, rule=rule)[0]
            got_c = top_share(t, rule=rule, share="count")[0]
            ok = close(got, known[rule]) and close(got_c, known[rule])
            print(f"{'PASS' if ok else 'FAIL'} known answer, rule {rule}: ours {got:.6f}, from counts {got_c:.6f}, known {known[rule]:.6f}")
            ok or fails.append(rule)
        ok = abs(t.pct.sum() - 100) < 1e-9
        print(f"{'PASS' if ok else 'FAIL'} global shares sum to 100: {t.pct.sum():.9f}")
        ok or fails.append("sum")

        # Planted error 1, a wrong filter: all geographies pooled (counts summed over global and country rows).
        allg = load_task_rows(p, geography=None)
        c = allg[allg.variable == "onet_task_count"].groupby("cluster_name").value.sum()
        wrong = top_share(pd.DataFrame({"count": c, "pct": 100 * c / c.sum()}), rule="primary")[0]
        caught = not close(wrong, known["primary"])
        print(f"{'PASS' if caught else 'FAIL'} planted wrong filter is caught: {wrong:.6f} against known {known['primary']:.6f}")
        caught or fails.append("planted filter")

        # Planted error 2, a wrong aggregation: none and not_classified ranked as tasks while the primary rule is claimed.
        wrong = top_share(t, rule="A")[0]
        caught = not close(wrong, known["primary"])
        print(f"{'PASS' if caught else 'FAIL'} planted special rows in ranking is caught: {wrong:.6f} against {known['primary']:.6f}")
        caught or fails.append("planted special")

        # Planted error 3, a wrong variable: the intersection facet's pct (sums to 100 within each task) in place of onet_task_pct.
        x = load_task_rows(p, facet="onet_task::task_success")
        x = x[x.variable == "onet_task_task_success_pct"]
        yes = x[x.cluster_name.str.endswith("::yes")].set_index("cluster_name").value
        yes.index = yes.index.str[: -len("::yes")]
        wrong = top_share(pd.DataFrame({"count": yes, "pct": yes}), rule="primary")[0]
        caught = not close(wrong, known["primary"])
        print(f"{'PASS' if caught else 'FAIL'} planted wrong variable is caught: {wrong:.6f} against {known['primary']:.6f}")
        caught or fails.append("planted variable")

        # The reader must stop on a duplicated task name (for example if country rows slipped through).
        try:
            task_table(allg)
            print("FAIL duplicated task names were not stopped")
            fails.append("dup")
        except SystemExit:
            print("PASS duplicated task names stop the run")
    if fails:
        raise SystemExit(f"FAILED: {fails}")
    print("all tests passed")


if __name__ == "__main__":
    main()
