# RD-01 | Reading participation changed definition

**Type** Hypothetical district handoff. No real district file, decision, meeting or estimate is represented. This is separate from the public FAST assessment example.

**Question** Did the share of eligible third graders who started a reading lesson decline? A drop in reported participation could reflect a move from starts to completions.

| Decision field | Proposed entry for discussion |
|---|---|
| Denominator | Distinct eligible grade 3 students in the agreed roster and observation window. Ask the PI how transfers, late entry, repeated enrollment and partial exposure are handled. |
| Unit | One eligible student per program and school year. Preserve lesson events separately. No many-to-many join between rosters and events. |
| Year A | Source flag may mean at least one lesson start. Confirm whether a launch, auto-open, resumed lesson or teacher preview qualifies. |
| Year B | Source flag may mean completion. Ask for a qualifying completion definition, event coverage, timestamps, replays and whether starts survive. |
| Common metric | If valid start events exist in both years, compute distinct eligible starters divided by eligible students in each year. Retain a separate completion measure. Completion among starters answers a different question. |
| Identification and linkage | Use only approved pseudonymous keys and effective dates. Check key uniqueness and match multiplicity. Quarantine ambiguous and out-of-window rows. Never infer a zero from a failed link. |
| Reviewer packet | Show eligible, observed, duplicate, unmatched, excluded and unresolved counts by year, with reasons. Document which cases can overlap. No numbers are supplied here. |
| Release condition | If only start and completion flags survive in different years, withhold a single trend. Report two labeled levels after disclosure review or withhold them if reporting rules are unmet. |
| Access and approval | Provider definition, PI population, infrastructure implementation, privacy review, approver, dates and release ID are pending. No records requested or received. |
| Reversal | Retain the original approved snapshots in the permitted environment. Rebuild on a new version after a provider correction. Keep prior decisions and record replaced outputs. |

**Question to ask first** Could the same student activity be counted in the old file and excluded from the new one?

**If asked to proceed anyway** I can show the two published definitions and the affected counts. I would leave the year-over-year change blank until we could reconstruct one measure for both years.
