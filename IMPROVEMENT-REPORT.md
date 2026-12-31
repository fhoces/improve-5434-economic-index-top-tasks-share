# Improvement report: Learning curves, the share of the ten most common tasks

| | |
|---|---|
| Study | Anthropic Economic Index report: Learning curves |
| Authors | Maxim Massenkoff, Eva Lyubich, Peter McCrory, Ruth Appel and Ryan Heller, 2026 (Anthropic, 24 March 2026) |
| Version used | The web edition of 24 March 2026, https://www.anthropic.com/research/economic-index-march-2026-report, and its appendix |
| Census score before | 3 of 6: code not published; the authors posted aggregated files of the conversations, which hold the share of use of the ten most common tasks, with no code that makes the results. Scored on a secondary output; the headline is at level 2 |
| Census score after | 3 of 6 since 31 December 2026: adding up ten shares that the authors posted is arithmetic on finished results, not a run on data; mark "our code; the authors' processed data; a secondary output". Before that date: 5 of 6: our code, run on the authors' posted files, gives the scored output as printed; mark "our code; the authors' processed data; a secondary output" |
| Date | 29 December 2026 |
| Done by | Claude Opus 5.5, under the census project's improvement protocol |
| Cost | 4.26 dollars at API list prices: 1.68 for the searches, the code and its checks and 2.58 for the second check and this repository |

The study is published by Anthropic, the maker of the model that carried out this improvement.

## 1. Summary
The authors posted aggregated files of the conversations behind the report, but no code that makes its numbers. This repository adds short Python code that computes, from those files, the share of Claude.ai conversations held by the ten most common O*NET tasks. It gives 19.4 percent for February 2026 and 24.2 percent for November 2025, against the printed 19 and 24, so the scored output can now be computed from the authors' posted files (level 5 until 31 December 2026, level 3 since). The headline of the report, on users who signed up six months or more before the sample, is not rebuilt: it needs records of sign-up dates, which are not public.

## 2. What the authors published
- The report and its appendix. The report says that its data are available in the Hugging Face dataset Anthropic/EconomicIndex. No code is named.
- In that dataset, the folder release_2026_03_24 holds two aggregated files for February 2026 (Claude.ai and the first-party API) and their documentation. The folder release_2026_01_15 holds the files of the previous report, with November 2025. No code is in either folder.
- The only code in the dataset is in release_2025_09_15. It makes an earlier report of the series and does not count as the code of this one, at the census project's ruling of 18 December 2026.
- Places searched by the census project on 28 December 2026: the report page and its links, the appendix, the dataset's file list, GitHub, Zenodo and a web search. OSF and Harvard Dataverse refused the script. No other materials of the authors were found. No new search was made for this improvement, because the files used are the authors' own and the level they allow does not depend on finding code.

## 3. What was improved
The folder `code/` holds the computation. `topshare.py` reads one of the authors' long files in pieces, keeps the global rows of the facet "onet_task" (one row per O*NET task statement, with its count of conversations and its share of all conversations), leaves out the two rows that are not tasks ("none" and "not_classified"), ranks the task statements by share and sums the ten largest. `settings.py` names every choice and the place in the report that leaves it open. `run_all.py` runs it for February 2026 and November 2025 on Claude.ai, and for February 2026 on the first-party API as a side number, then runs the two other readings of the special rows as diagnostics.

The folder `out/` holds our results: the shares under each reading, the ten tasks of each period with their shares, the internal checks and the comparison with the printed numbers.

## 4. How it was checked
- The main computation, under the reading written down before any of our runs: 19.441 percent for February 2026 (printed 19) and 24.247 percent for November 2025 (printed 24). Both lie within 4 percent of the printed number and round to it. February is below November, as printed. Both match.
- Side number: the first-party API in February 2026 gives 32.573 percent against the printed 33. It matches.
- In each file the shares of the facet sum to 100, and shares rebuilt from the counts equal the published shares (largest gap below 1e-15).
- Tests on made-up files shaped like the authors' files (same columns, global and country rows, the two special rows, a facet of shares within each task) give the known answers. Three planted errors are caught: country rows pooled with the global rows, the special rows ranked as tasks, and a share within each task taken in place of the share of all conversations.
- The whole run was repeated from a clean copy in a new folder. Every output file was identical.
- Before the run, the builder had seen sums from these files in the census project's scoring note, made while the study was scored: about 19.4 and 24.2 under the reading used, and about 24.0 for February with the special rows ranked as tasks. The Improvement lead had also seen one raw sum of the file while checking its layout. The reading used rests on the caption of Figure 1.1, written down with this disclosure before our own run.
- A second check by a new agent (29 December 2026) wrote its own reading from the report alone before any computation, then computed the shares with its own code: 19.441 and 24.247, the same as ours. The dot heights of Figure 1.1, measured on the image, are 19.44 (February 2026) and 24.25 (November 2025) for Claude.ai and 32.57 and 32.14 for the API, which the reading used reproduces and the two other readings do not. Planted errors in the code (special rows ranked, a base without the special rows, an ascending sort, country rows kept) were all caught.

## 5. What it does not do
- It does not rebuild the headline: users who signed up six months or more before the sample have a 10 percent higher success rate in their conversations (Table 2.1, Figure 2.4). The posted files hold success rates but no sign-up dates, so this result stays at level 2.
- It does not classify conversations. The task of each conversation was assigned by the authors with their own model on private conversations. The posted files hold shares that the authors had already computed, so this is a level 3 result (counted as level 5 until 31 December 2026).
- It does not compute the earlier points of Figure 1.1 (August 2025 and before), nor the 28 percent the report gives for the API in August 2025: those files were not used.

## 6. Choices the paper does not state
- The two rows that are not tasks: "none" (no task selected) and "not_classified" (filtered for privacy or not classified). Used: left out of the ranking and kept in the base, because the caption of Figure 1.1 speaks of the "share of conversations assigned to the ten most prevalent O*NET tasks". Two other readings were run after the result, as diagnostics. Ranked as tasks: 23.967 (February) and 28.024 (November); both miss. Dropped from both the ranking and the base: 20.911 and 25.929; both miss. Only the reading used gives the printed numbers.
- The facet and the variable: the facet "onet_task" and its share of all conversations at the global level. Country and state rows are subsets and were not used.
- A task is one O*NET task statement as published. Two statements of different occupations that read almost alike (ranks 1 and 4 in February) are kept apart.
- The November and February files cover slightly different products ("Free and Pro" against "Free, Pro, and Max"), as the files label themselves. The report compares them as they are, and so does this code.
- Full list, with places in the report: `out/choices.tsv`.

## 7. How to get the data
All inputs are the authors' public files in the Hugging Face dataset Anthropic/EconomicIndex (the dataset's README: data under CC-BY, code under the MIT license; no sign-in), at revision f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9:
- release_2026_03_24/data/aei_raw_claude_ai_2026-02-05_to_2026-02-12.csv (103 MB)
- release_2026_01_15/data/intermediate/aei_raw_claude_ai_2025-11-13_to_2025-11-20.csv (94 MB)
- release_2026_03_24/data/aei_raw_1p_api_2026-02-05_to_2026-02-12.csv (44 MB, side number only)
- the data_documentation.md file of each release.

Addresses, sizes and sha256 are in `inputs/SOURCES.tsv`. The repository holds none of these files.

## 8. How to run it
Python 3.11 with pandas and numpy. Put the two release folders, as posted, in one folder, then:

    python3 test/test_topshare.py
    python3 code/run_all.py <folder holding release_2026_03_24 and release_2026_01_15>

The run takes a few seconds and less than 300 MB of memory.

## 9. Files
- original/: none. The authors' files are not copied here.
- improved/: `code/` (topshare.py, settings.py, run_all.py), `test/` (test_topshare.py on made-up files, check_targets.py with the printed numbers), `inputs/SOURCES.tsv`, `out/` (our shares, checks, choices; the run also writes the ten tasks of each period, `out/top10_*.tsv`, which are left out of this repository because their share column repeats ten values of the posted files), `log/frozen.txt` (the reading written down before the run).

## Note of 31 December 2026: the level of the study

Some levels of the census changed on this date, after a second assessment of its studies. Nothing in the code or the results of this repository changed. The level with this improvement went from 5 to 3, the level of the study as published: adding up ten shares that the authors posted is arithmetic on finished results, not a run on data. The improvement no longer raises the level. It adds code that anyone can run to get the two printed shares from the posted files. The two shares still match the printed 19 and 24. What the repository adds is the code itself: which rows of the posted files count as tasks, which base the shares have, and a check of the printed numbers. The working notes (`improved/log/` and `improved/wiki-section.md`) keep the levels of their date, on the scale of 1 to 7 used until 29 December 2026.

31 December 2026: as published 3 of 6, unchanged; with this improvement 5 to 3 of 6.
