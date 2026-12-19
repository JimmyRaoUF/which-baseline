# Which baseline? A Florida FAST reading audit

Did Florida's fourth-grade reading rate fall? The original 2023 publication gives 58%. Subtracting it from 53% in 2024 suggests a five-point drop. The 2024 packet reports both years under a common standard. Its 2023 value is 52%. The comparable change in the published rates is **+1 percentage point**.

Open [the interactive comparison](index.html). Choose Grade 3 to see a smaller discrepancy or Washington to see a reported tie. See [the decision record](DECISION_LOG.md) and [source locations](SOURCES.md).

## What this checks

This exercise uses public, rounded Florida Department of Education (FLDOE) FAST ELA Reading end-of-year aggregates. The original and revised baselines are both useful for different questions. In 46 of 67 district rows the displayed change depends on which baseline is used. Three district rows switch between a printed tie and a directional change. The district data pool grades 3 through 10. Only the eight statewide rows provide one grade at a time.

This is an independent, AI-assisted public-data exercise. It uses no student records, individual identifiers, partner agreements, private research data or agency approvals. It makes no causal or individual learning claims. Exact names align two specific reports. They do not establish school identity across years.

## Reproduce

Python 3.12 with the standard library is sufficient. From this directory, run

```sh
python3 -m unittest -v
python3 build.py
```

The inputs are frozen numeric transcriptions of selected PDF cells. The build verifies their hashes, enforces the input contracts, checks both directions of the join in SQLite, compares the results with the 67 official printed changes and regenerates the HTML, [report](reports/report.csv), [audit trail](reports/audit.csv) and [quality summary](reports/qa.json). The output is reproducible from the extracts. PDF transcription is a separate step requiring human review. Do not treat matching the printed differences as independent validation of all source values.

An unrecognized mark, blank rate, duplicate, unexpected scope or unmatched row stops the build. There are no suppressed rates in these selected extracts. The tests for suppression handling use artificial *tokens* solely as software tests. They are not source observations. No imputation is performed. A workflow is provided for GitHub Actions. Local results do not certify a hosted run.

## Limits and review

The 2024 report mentions both revised standards and additional results. This project quantifies sensitivity to publication choice. It cannot isolate the effect of the scoring change. Do not extrapolate the two extracts to a different publication year, subject, school or individual. Refer to [the codebook](codebook.md) before changing the inputs. The [reading participation exercise](review/participation.md) is a hypothetical handoff, separate from the Florida findings. A [12-item development set](eval/prompts.jsonl), [structured scorer](eval/score.py) and [evaluation protocol](eval/protocol.md) include separate Algebra 1 publication and suppression examples. No live model evaluations have been run.

Before public distribution, independently check the extractions and select a license for original code. Source documents and agency branding remain outside any code license.
