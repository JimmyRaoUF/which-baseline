# Source manifest

All figures are percentages of tested students reported at Level 3 or above in end-of-year FAST ELA Reading. Years are spring test years. The project uses only published numbers. PDF page numbers below are one-based.

| Extract | Official FLDOE document | Fields and selection |
|---|---|---|
| initial.csv, state | [2023 packet, p. 4](https://www.fldoe.org/core/fileparse.php/5668/urlt/50FASTResults23.pdf#page=4) | By-grade bars, PM3 only, grades 3 through 10. Exclude the all-grades summary. |
| initial.csv, districts | [2023 packet, pp. 9 and 10](https://www.fldoe.org/core/fileparse.php/5668/urlt/50FASTResults23.pdf#page=9) | PM3 only, grades 3 through 10 combined. Exclude repeated STATEWIDE totals and the PM1-to-PM3 change column. |
| aligned.csv, state | [2024 packet, p. 17](https://www.fldoe.org/core/fileparse.php/5668/urlt/84ELAandMathResults24.pdf#page=17) | Grade-specific counts and the published Level 3 or above column for 2023 and 2024. Never sum rounded component levels. |
| aligned.csv, districts | [2024 packet, pp. 21 and 22](https://www.fldoe.org/core/fileparse.php/5668/urlt/84ELAandMathResults24.pdf#page=21) | Two annual percentages and the published percentage-point change. Exclude repeated FLORIDA totals. Do not read the earlier within-year progress table. |

[2023 publication note](https://www.fldoe.org/accountability/assessments/k-12-student-assessment/results/2023.stml) explains provisional scoring. The [retrofitted release](https://www.fldoe.org/accountability/assessments/k-12-student-assessment/archive/fcat-2-0/retrofitted-statewide-assessment-score/2023.stml) explains the alternate baseline. The [2024 packet, p. 8](https://www.fldoe.org/core/fileparse.php/5668/urlt/84ELAandMathResults24.pdf#page=8) discusses standard setting and additional results.

## Recheck the transcription

Read the four page groups above. Start with grade 3 and grade 4. Then verify Alachua, Charlotte, Taylor, Washington, the line for Lee at the page break and all remaining rows. Compare all three percentages, including rows with matching differences. Check the district grade band and year before accepting each row. Compare the source totals independently. The published state aggregate is not a simple average of the 67 displayed rates.

The fingerprints in build.py pin the two CSVs with LF line endings, not the upstream PDFs. No automatic PDF ingestion or continuing upstream monitoring is claimed. For a new vintage, preserve the earlier files and record the new publication, download date, original checksum, page or sheet, universe, test window, masking legend and review outcome before revising contracts.
