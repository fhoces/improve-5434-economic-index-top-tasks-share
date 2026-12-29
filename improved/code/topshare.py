"""Share of conversations held by the ten most common O*NET tasks, from one aggregated usage file of the Anthropic Economic Index.

The file is long: one row per (geography, facet, level, variable, cluster_name). We keep the global rows of the facet "onet_task"
and rank the task statements by their share of all conversations. Choices are named in settings.py.
"""
import pandas as pd

SPECIAL = ("none", "not_classified")
COLS = ["geography", "facet", "level", "variable", "cluster_name", "value"]


def load_task_rows(path, geography="global", facet="onet_task", chunksize=400_000):
    """Read the file in chunks (the files are about 100 MB) and keep the rows of one facet at one geography."""
    keep = []
    for ch in pd.read_csv(path, usecols=COLS, dtype={"cluster_name": str, "variable": str}, chunksize=chunksize,
                          keep_default_na=False, na_values={"value": [""]}):
        sel = ch.facet == facet
        if geography is not None:
            sel &= ch.geography == geography
        keep.append(ch[sel])
    d = pd.concat(keep, ignore_index=True)
    if d.empty:
        raise SystemExit(f"no rows of facet {facet} at geography {geography} in {path}")
    return d


def task_table(d, level=0):
    """One row per task statement: count and pct as published. Stops on a duplicated task name."""
    d = d[d.level == level]
    out = {}
    for suffix in ("count", "pct"):
        x = d[d.variable == f"onet_task_{suffix}"]
        if x.cluster_name.duplicated().any():
            raise SystemExit(f"duplicated task names in onet_task_{suffix}")
        out[suffix] = x.set_index("cluster_name").value.astype(float)
    t = pd.DataFrame(out)
    if t.isna().any().any():
        raise SystemExit("a task has a count without a pct or the reverse")
    return t


def top_share(t, rule="primary", k=10, share="pct"):
    """Sum of the k largest shares.
    primary: none and not_classified are left out of the ranking, kept in the base (shares as published).
    A: every row of the facet is ranked as it is, none and not_classified included.
    B: none and not_classified are left out of the ranking and of the base (shares renormalised over the classified tasks).
    share: "pct" uses onet_task_pct; "count" rebuilds the shares from onet_task_count over the sum of counts of the facet.
    Returns (sum, table of the k rows, value of rank k, number of rows tied with rank k)."""
    if share == "pct":
        s = t["pct"].copy()
    else:
        s = 100 * t["count"] / t["count"].sum()
    if rule == "primary":
        s = s[~s.index.isin(SPECIAL)]
    elif rule == "A":
        pass
    elif rule == "B":
        s = s[~s.index.isin(SPECIAL)]
        s = 100 * s / s.sum()
    else:
        raise ValueError(rule)
    s = s.sort_values(ascending=False, kind="mergesort")
    top = s.iloc[:k]
    kth = top.iloc[-1]
    ties = int((s == kth).sum())
    return float(top.sum()), top, float(kth), ties
