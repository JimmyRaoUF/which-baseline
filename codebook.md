# Field definitions and data contract

Fixed subject and window for these extracts are FAST ELA Reading and end-of-year PM3. Time is the spring calendar year. The statistic is the printed percentage at Level 3 or above. Percentages have units of 0 to 100. Differences have units of percentage points.

| Field | Meaning and rule |
|---|---|
| grain, area, grade_band | One state grade or one district covering grades 3 through 10 together. The composite is unique per file. Exact district labels are usable only for the selected releases. |
| page, page23, page24 | Original page and one-based page references in the 2023 and 2024 reports. See SOURCES.md. |
| initial.pct23, original23 | Provisional rate in the first publication. For audit only. |
| aligned.pct23, aligned23 | Prior year reported in the 2024 packet on the later scale. |
| aligned.pct24, end24 | 2024 current-year rate from that same packet. |
| n23, n24 | Reported tested counts in the 2024 state grade table. Structurally absent in the selected district comparison. No attempt to infer them. |
| printed_pp | Published change on district pages. Structurally absent for state rows of this extract. |
| blocked_pp | end24 minus original23. Invalid as a common-scale trend. Retained only for diagnostics. |
| report_pp | end24 minus aligned23. Difference between rounded rates. A zero denotes a displayed tie. |

## Failure handling

Observed zero stays numeric. An expected blank in a structurally absent field stays empty. Blank required rates remain unresolved and stop the build. A literal symbol is suppressed only when the exact release legend establishes that meaning. Unknown symbols go to review. The test-only example symbol does not establish an agency masking rule. Never infer a threshold, underlying count, student identity or confidential value. The published facts contain no individual information.

Three distinct concepts are covered by the checks. Coverage means overlap in this frozen selection. Agreement means arithmetic consistency with the printed changes. Neither proves extraction correctness or underlying roster accuracy. The state grade observations and district rows overlap, so do not treat them as independent samples.
