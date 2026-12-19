# Reading report decisions

**Status** Independent analytical choices for this demonstration. No external reviewer or approving authority. Institutional approval, provider confirmation and approval date are all **not applicable**. For a partner release those fields must remain pending until actual review. See [the separate participation scenario](review/participation.md).

## ELA-01 | Which 2023 baseline answers the question?

**Question** How did the published share of students scoring Level 3 or above change between spring 2023 and spring 2024 on a common reporting scale?

**Evidence** [2023 original](https://www.fldoe.org/core/fileparse.php/5668/urlt/50FASTResults23.pdf#page=4), [2024 methodology](https://www.fldoe.org/core/fileparse.php/5668/urlt/84ELAandMathResults24.pdf#page=8), [2024 aligned table](https://www.fldoe.org/core/fileparse.php/5668/urlt/84ELAandMathResults24.pdf#page=17).

**Choice** Use both columns of the 2024 comparison. Retain the provisional 2023 percentage only to reproduce what readers of the first publication saw. The method note allows additional results as well as score conversion. No causal attribution to either mechanism is justified.

| Scope | 2023 initial | 2023 revised | 2024 | Reject mixed releases | Report same scale |
|---|---:|---:|---:|---:|---:|
| State grade 3 | 50% | 51% | 55% | +5 pp | +4 pp |
| State grade 4 | 58% | 52% | 53% | −5 pp | +1 pp |
| Alachua, grades 3 to 10 | 50% | 49% | 52% | +2 pp | +3 pp |
| Washington, grades 3 to 10 | 48% | 47% | 47% | −1 pp | 0 pp |

**Impact** Of 67 combined-grade district changes, 46 differ. Charlotte and Taylor move from a displayed tie to +1. Washington moves from −1 to a displayed tie. No district changes directly from a decline to an increase. The sign reversal in the opening example concerns statewide grade 4.

**Check and reversal** Rebuild from both CSVs and verify the published district column. A new release requires a new version. To answer what was published in 2023, return the original figure and its label. Withhold any trend until the comparison is supported.

## ELA-02 | Whose results are these?

Keep state by grade separate from district by combined grade band. Composite key within each release is grain, area, grade_band. Reject unmatched keys in either direction and any duplicate. Repeated state control totals are intentionally excluded. The published rates cannot be linked to individual children. A request for Alachua grade 3 needs a different table. No student or school matching occurs.

## ELA-03 | Which quantities can be released?

Use the printed overall threshold percentage. Do not reconstruct it by adding rounded percentages. Do not reconstruct exact pass counts by multiplying a rounded rate by a denominator. No subgroup reconstruction, inference of withheld values or imputation. A blank or unfamiliar code blocks this build. Review its source-specific footnote before expanding the data contract. Record suppression even when the reason is unspecified. Leave units without an applicable measure outside the denominator according to the source rules.

## ELA-04 | One-line explanation to a program lead

Florida's published grade 4 reading rate was 52% in 2023 and 53% in 2024 under the same standard. The earlier 58% used a different reporting scale. The comparison describes two annual groups and cannot tell us which children improved.
