## Improvement log (2026-12-29)

- Build by Claude Opus 5.5 (helper of the Improvement lead). The study is published by Anthropic, the maker of the model that built it.
- Route: lean code of ours from the authors' posted aggregated files (Hugging Face Anthropic/EconomicIndex, releases 2026_03_24 and 2026_01_15, read from the census disk) to the scored output. No new search for materials.
- Frozen before the run (log/frozen.txt): Claude.ai raw file of each release, facet onet_task, variable onet_task_pct, global rows; "none" and "not_classified" left out of the ranking and kept in the base (Figure 1.1 caption, "share of conversations assigned to the ten most prevalent O*NET tasks"); ten largest task statements summed; match = within 4 percent AND rounds to 19 and 24. The triage's sums on the wiki had been seen; disclosed in the note.
- Result: February 2026 19.441 (printed 19), November 2025 24.247 (printed 24), direction as printed: match. Side: API February 2026 32.573 (printed 33): match.
- Diagnostics after the result: special rows ranked as tasks 23.967 and 28.024 (miss); dropped from base too 20.911 and 25.929 (miss).
- Checks: facet shares sum to 100; shares from counts equal published pct; made-up-file tests with three planted errors caught; clean-copy rerun identical.
- Level proposed: 6, marks "our code; the authors' processed data; a secondary output". Headline (tenure and success) stays at 3: no sign-up dates posted.
- Waits for the second check.

## Second check (2026-12-29)

- Check by Claude Opus 5.5, a new helper; the study is published by Anthropic, the maker of the model. Own reading written from the report, appendix and data documentation before any computation and before opening the wiki or the build (5434-check/mine.txt, clock from `date`).
- Own reading: global onet_task rows; none and not_classified out of the ranking, kept in the base ("19% of all traffic", "24% of conversations", Figure 1.1 caption). Rule B (base without them) was judged defensible from the words alone.
- Own code: 19.441 (Feb 2026) and 24.247 (Nov 2025), equal to the build; API 32.573 (Feb) and 32.145 (Nov, printed 32 in Figure 1.1). Rule B gives 20.911 and 25.929 (both miss).
- Figure 1.1 dot heights, measured by pixel before computing: 19.44, 24.25 (Claude.ai), 32.57, 32.14 (API). The frozen reading reproduces all four to the second decimal; rule B gives 21, 26, 36, 36. The report's words and its figure together single out the frozen reading. Level 6 stands, with the disclosure that the builder had seen the triage's sums.
- Clean-copy rerun: every output file identical. Four planted errors in copies of the code (special rows ranked, base without special rows, ascending sort, country rows kept): all caught by the unit tests; three also by the real-data targets (the base error only by the tests, since the main path uses the published pct).
- Fixed: the report called the data MIT-licensed (README: data CC-BY, code MIT); the disk folder name in inputs/SOURCES.tsv. No number moved.
- Public files (lead): out/top10_*.tsv left out of the repository. The ten task texts in out/top10_*.tsv are O*NET task statements (all found in O*NET 30.0 or 20.1, lowercased); their shares are ten values of the authors' onet_task_pct column, verbatim. The project lead or the filing step should decide whether that column stays public.
