# Improvement of "Anthropic Economic Index report: Learning curves" (Massenkoff, Lyubich, McCrory, Appel and Heller)

Anthropic, 24 March 2026, https://www.anthropic.com/research/economic-index-march-2026-report

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written by the
census project, that computes from the authors' posted aggregated files the share of Claude.ai conversations taken by the ten most common
tasks in February 2026 and November 2025, the report's 19 and 24 percent. Everything is in `improved/`. It holds none of the authors' files.
The report is published by Anthropic, which also makes the model that did this work; the improvement report says so.

## Where to get the original materials

- **The report**: https://www.anthropic.com/research/economic-index-march-2026-report.
- **The posted files**: the Hugging Face dataset Anthropic/EconomicIndex, folders `release_2026_03_24` and `release_2026_01_15`
  (addresses and hashes in `improved/inputs/SOURCES.tsv`).

## Running

Python 3.11 with pandas and numpy. From `improved/`:

    python3 test/test_topshare.py
    python3 code/run_all.py <folder holding release_2026_03_24 and release_2026_01_15>
