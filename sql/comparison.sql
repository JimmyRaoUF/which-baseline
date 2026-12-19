-- This view is bound to two named FLDOE FAST ELA end-of-year releases.
-- The original value only belongs to the audit trail.
CREATE VIEW audit AS
SELECT a.grain, a.area, a.grade_band, b.page AS page23, a.page AS page24,
       b.pct23 AS original23, a.pct23 AS aligned23, a.pct24 AS end24,
       a.pct24 - b.pct23 AS blocked_pp,
       a.pct24 - a.pct23 AS report_pp, a.printed_pp, a.n23, a.n24
FROM aligned a JOIN initial b USING(grain, area, grade_band);

-- A reporting client gets only the comparable series.
CREATE VIEW report AS
SELECT grain, area, grade_band, aligned23, end24, report_pp, page24
FROM audit;
