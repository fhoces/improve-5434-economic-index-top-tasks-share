"""Every open choice of the computation, with the place in the report that leaves it open. Frozen before any run (log/frozen.txt)."""

# Files, relative to the inputs folder (the authors' release folders, as posted on Hugging Face, dataset Anthropic/EconomicIndex).
FILES = {
    "claude_ai_2026_02": "release_2026_03_24/data/aei_raw_claude_ai_2026-02-05_to_2026-02-12.csv",
    "claude_ai_2025_11": "release_2026_01_15/data/intermediate/aei_raw_claude_ai_2025-11-13_to_2025-11-20.csv",
    "api_2026_02": "release_2026_03_24/data/aei_raw_1p_api_2026-02-05_to_2026-02-12.csv",  # side number only
}
MAIN = ("claude_ai_2026_02", "claude_ai_2025_11")

CHOICES = [
    # (switch, value, alternatives run as diagnostics, place in the report, reason)
    ("facet", "onet_task", "none", "Figure 1.1 caption: 'ten most prevalent O*NET tasks'",
     "the only facet whose shares are shares of conversations by O*NET task"),
    ("variable", "onet_task_pct", "onet_task_count rebuilt into shares (a check)", "Figure 1.1 caption: 'Share of conversations'",
     "documented as 'Percentage of geographic total using this task'"),
    ("geography", "global", "none", "chapter 1: 'all traffic'", "country and state rows are subsets"),
    ("special_rows", "primary", "A (ranked as tasks), B (dropped from base too)",
     "not stated; caption: 'Share of conversations assigned to the ten most prevalent O*NET tasks'",
     "none and not_classified are not O*NET tasks; the share is of all conversations"),
    ("k", 10, "none", "chapter 1: 'the top 10 tasks'", "printed"),
    ("level", 0, "other levels if any (none found)", "not stated", "the onet_task facet is published at one level"),
    ("task_identity", "cluster_name as published", "none", "not stated", "each task statement is one task"),
]
SETTINGS = {c[0]: c[1] for c in CHOICES}
