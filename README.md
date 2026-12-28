# Data Analysis 2027: SQL, Spreadsheets & AI

> **Start here:** [Commands, Code & Line-by-Line Explanation Guide](COMMANDS_AND_EXPLANATIONS.md) ([PDF version](COMMANDS_AND_EXPLANATIONS.pdf)). Copy and paste every command, SQL query and spreadsheet formula from the course, with a line-by-line explanation of how each one works.

Emmanuel Corels Academy

A beginner-to-intermediate practical course following a fictional retailer from raw records to checked insights and repeatable reports. Use Excel or Google Sheets, PostgreSQL, and critically checked AI assistance. Four applied projects build a spreadsheet sales snapshot, SQL analysis pack, dashboard and decision brief, and end-to-end capstone. Synthetic datasets, known control totals, metric definitions, and additional reporting periods support validation and refresh. The scope is applied descriptive and diagnostic analysis, not statistical modeling, machine learning, database administration, complex ETL, or full BI-platform training.

[Runnable practice example and setup](practice/README.md)

## 2027 rebuilt curriculum

Data Analysis 2027: SQL, Spreadsheets & AI, taught by Emmanuel Corels.

All 10 stages (40 hands-on labs) of the 2027 curriculum are indexed below. Legacy folders (`lessons/`, `practice/`, `runs/`) remain intact for reference.

### Stage 1: Analyst Mindset, Grain & Modern Workspace

- [Stage 1, Lesson 1: What Modern Data Analysts Actually Do in 2027](stages/stage-01/lesson-01/README.md) — HarborMart lab in [`harbormart-lab/`](harbormart-lab/README.md), plus [Lesson 1 cheat sheet](stages/stage-01/lesson-01/Lesson_01_Cheat_Sheet.pdf)
- [Stage 1, Lesson 2: Tables, Keys, Grain & Data Types](stages/stage-01/lesson-02/README.md) — SQL, workbook, mini-challenge, and [Lesson 2 cheat sheet](stages/stage-01/lesson-02/Lesson_02_Cheat_Sheet.pdf)
- [Stage 1, Lesson 3: Set Up Your 2027 Analysis Workspace (PostgreSQL 19, DuckDB & Sheets)](stages/stage-01/lesson-03/README.md) — 4-folder workspace, PostgreSQL 19 + DuckDB 2.0 LTS + Calc verification scripts, and [Lesson 3 cheat sheet](stages/stage-01/lesson-03/Lesson_03_Cheat_Sheet.pdf)
- [Stage 1, Lesson 4: Data Privacy, Raw-vs-Working Folders & First End-to-End Check](stages/stage-01/lesson-04/README.md) — Stage 1 Finale privacy lab, raw-vs-working SHA-256 checks, masked working exports, verify_stage1_e2e.sh, [Stage 1 mini-challenge](stages/stage-01/lesson-04/challenge/README.md) + [solution](stages/stage-01/lesson-04/solution/README.md), and [Lesson 4 cheat sheet](stages/stage-01/lesson-04/Lesson_04_Cheat_Sheet.pdf)

### Stage 2: Spreadsheet Foundations & Clean Data Models

- [Stage 2, Lesson 5: Structured Tables, Sorting, Filtering & Bulletproof References](stages/stage-02/lesson-05/README.md) — clean and broken HarborMart order workbooks, DuckDB 2.0.1 LTS cross-check, and [Lesson 5 cheat sheet](stages/stage-02/lesson-05/Lesson_05_Cheat_Sheet.pdf)
- [Stage 2, Lesson 6: Profiling & Cleaning Messy Retail Exports (Text, Categories, Dates & Numeric Strings)](stages/stage-02/lesson-06/README.md) — messy HarborMart retail export, Calc + DuckDB 2.0.1 LTS cleaning audit, mini-challenge, and [Lesson 6 cheat sheet](stages/stage-02/lesson-06/Lesson_06_Cheat_Sheet.pdf)
- [Stage 2, Lesson 7: Duplicates, Missing Values, Outliers & Reconciliation Controls](stages/stage-02/lesson-07/README.md) — HarborMart Q4 duplicate, missing-value, and outlier audit, Calc + DuckDB 2.0.1 LTS reconciliation bridge, mini-challenge, and [Lesson 7 cheat sheet](stages/stage-02/lesson-07/Lesson_07_Cheat_Sheet.pdf)
- [Stage 2, Lesson 8: Essential Formulas, Lookups & Dynamic Arrays for Analysis](stages/stage-02/lesson-08/README.md) — HarborMart Q4 XLOOKUP, SUMIFS KPI matrices, UNIQUE/SORT/FILTER dynamic arrays, DuckDB 2.0.1 LTS parity, mini-challenge, and [Lesson 8 cheat sheet](stages/stage-02/lesson-08/Lesson_08_Cheat_Sheet.pdf)

### Stage 3: Modern Spreadsheet Summaries, Pivot Tables & Project 1

- [Stage 3, Lesson 9: Dynamic Aggregations with GROUPBY, PIVOTBY & LET](stages/stage-03/lesson-09/README.md) — HarborMart dynamic LET + SORT(UNIQUE) summaries, Region x Channel cross-tab, Excel 365 GROUPBY/PIVOTBY reference, DuckDB 2.0.1 LTS GROUP BY ROLLUP and PIVOT parity, mini-challenge, and [Lesson 9 cheat sheet](stages/stage-03/lesson-09/Lesson_09_Cheat_Sheet.pdf)
- [Stage 3, Lesson 10: Building & Auditing Pivot Tables Without Hidden Filter Traps](stages/stage-03/lesson-10/README.md) — HarborMart pivot traps (stale range, hidden West filter, text-typed Count vs Sum), 4-point audit checklist, DuckDB 2.0.1 LTS PIVOT parity, mini-challenge, and [Lesson 10 cheat sheet](stages/stage-03/lesson-10/Lesson_10_Cheat_Sheet.pdf)
- [Stage 3, Lesson 11: Choosing Honest Charts & Executive Visual Hierarchy](stages/stage-03/lesson-11/README.md) — HarborMart honest-chart audit (60.4x truncated-axis Lie Factor, 3D pie distortion, partial-month January cliff), 5-layer executive visual hierarchy, DuckDB 2.0.1 LTS parity, mini-challenge, and [Lesson 11 cheat sheet](stages/stage-03/lesson-11/Lesson_11_Cheat_Sheet.pdf)
- [Stage 3, Lesson 12: Project 1 — Build & Present a HarborMart Retail Sales Snapshot](stages/stage-03/lesson-12/README.md) — Stage 3 finale: one-page HarborMart executive sales snapshot combining dynamic summaries, audited pivots, and honest charts, DuckDB 2.0.1 LTS parity, February refresh mini-challenge, and [Lesson 12 cheat sheet](stages/stage-03/lesson-12/Lesson_12_Cheat_Sheet.pdf)

### Stage 4: PostgreSQL 19 Foundations — Reading & Cleaning Data

- [Stage 4, Lesson 13: Schemas, Keys & Core Queries (SELECT, WHERE, ORDER BY, LIMIT)](stages/stage-04/lesson-13/README.md) — HarborMart PostgreSQL 19 schema with primary key, foreign key, and CHECK constraints, OR/AND precedence trap, deterministic ORDER BY + LIMIT, DuckDB 2.0.1 LTS parity, mini-challenge, and [Lesson 13 cheat sheet](stages/stage-04/lesson-13/Lesson_13_Cheat_Sheet.pdf)
- [Stage 4, Lesson 14: SQL NULL & Three-Valued Logic (The #1 Source of Missing Rows)](stages/stage-04/lesson-14/README.md) — HarborMart PostgreSQL 19 NULL audit (246 orders, 9 NULL regions = $796.73), three-valued logic traps (= NULL, != 'West', NOT IN with NULL) vs. IS NULL, IS DISTINCT FROM, NOT EXISTS, and NULLS LAST, DuckDB 2.0.1 LTS parity ($0.00 variance), mini-challenge, and [Lesson 14 cheat sheet](stages/stage-04/lesson-14/Lesson_14_Cheat_Sheet.pdf)
- [Stage 4, Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting](stages/stage-04/lesson-15/README.md) — HarborMart PostgreSQL 19 CASE order tiers (249 orders, $45,095.24), division-by-zero crash vs. NULLIF + COALESCE safe margin, integer division trap vs. ::NUMERIC casting, DuckDB 2.0.1 LTS parity ($0.00 variance), mini-challenge, and [Lesson 15 cheat sheet](stages/stage-04/lesson-15/Lesson_15_Cheat_Sheet.pdf)
- [Stage 4, Lesson 16: Text Cleaning, Timestamps & Reporting Period Buckets (DATE_TRUNC, EXTRACT)](stages/stage-04/lesson-16/README.md) — HarborMart PostgreSQL 19 dirty text cleanup with TRIM + INITCAP (19 raw region labels collapse to 6), mixed date parsing, DATE_TRUNC month buckets and EXTRACT quarter/weekday splits that reconcile to $45,095.24, DuckDB 2.0.1 LTS parity ($0.00 variance), mini-challenge, and [Lesson 16 cheat sheet](stages/stage-04/lesson-16/Lesson_16_Cheat_Sheet.pdf)

### Stage 5: SQL Aggregation, Joins & Preventing Metric Inflation

- [Stage 5, Lesson 17: GROUP BY, Output Grain, WHERE vs HAVING & FILTER](stages/stage-05/lesson-17/README.md) — HarborMart PostgreSQL 19 GROUP BY output grain (249 orders collapse to 6 region rows, region and channel produce 19 rows), WHERE versus HAVING, FILTER paid and zero-dollar counts, DuckDB 2.0.1 LTS parity ($0.00 variance), mini-challenge, and [Lesson 17 cheat sheet](stages/stage-05/lesson-17/Lesson_17_Cheat_Sheet.pdf)
- [Stage 5, Lesson 18: Business Ratios, Return Rates & Weighted Averages (Fixing Bad Denominators)](stages/stage-05/lesson-18/README.md) — HarborMart PostgreSQL 19 ratio of sums vs. average of ratios (55.74% weighted Gross Margin vs. wrong 44.38% AVG of order margins and 52.94% AVG of region margins; $105.61 weighted ASP vs. $88.51), integer division fix with 100.0 *, all-order (8.43%) vs. paid-order (8.54%) return rates with NULLIF guarding zero-paid Direct, DuckDB 2.0.1 LTS parity (0.00% variance), category mini-challenge, and [Lesson 18 cheat sheet](stages/stage-05/lesson-18/Lesson_18_Cheat_Sheet.pdf)

- [Stage 5, Lesson 19: INNER JOIN, LEFT JOIN & Catching One-to-Many / Many-to-Many Fan-Out Traps](stages/stage-05/lesson-19/README.md) — [Lesson 19 cheat sheet](stages/stage-05/lesson-19/Lesson_19_Cheat_Sheet.pdf)
- [Stage 5, Lesson 20: Pre-Aggregating Before Joining & Reconciling Revenue Control Totals](stages/stage-05/lesson-20/README.md) — [Lesson 20 cheat sheet](stages/stage-05/lesson-20/Lesson_20_Cheat_Sheet.pdf)

### Stage 6: Readable SQL, CTEs, Window Functions & Project 2

- [Stage 6, Lesson 21: Common Table Expressions (CTEs), EXISTS, UNION ALL & Reusable Views](stages/stage-06/lesson-21/README.md) — [Lesson 21 cheat sheet](stages/stage-06/lesson-21/Lesson_21_Cheat_Sheet.pdf)
- [Stage 6, Lesson 22: Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)](stages/stage-06/lesson-22/README.md) — [Lesson 22 cheat sheet](stages/stage-06/lesson-22/Lesson_22_Cheat_Sheet.pdf)
- [Stage 6, Lesson 23: Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth](stages/stage-06/lesson-23/README.md) — [Lesson 23 cheat sheet](stages/stage-06/lesson-23/Lesson_23_Cheat_Sheet.pdf)
- [Stage 6, Lesson 24 (Project 2): Deliver a Validated SQL Executive Analysis Pack](stages/stage-06/lesson-24/README.md) — [Lesson 24 cheat sheet](stages/stage-06/lesson-24/Lesson_24_Cheat_Sheet.pdf)

### Stage 7: DuckDB 2.0 LTS & Exploratory Analytical Judgment

- [Stage 7, Lesson 25: Querying Large CSV, JSON & Parquet Files Directly with DuckDB 2.0 LTS](stages/stage-07/lesson-25/README.md) — [Lesson 25 cheat sheet](stages/stage-07/lesson-25/Lesson_25_Cheat_Sheet.pdf)
- [Stage 7, Lesson 26: Bridging DuckDB & PostgreSQL 19 (Zero-ETL Local Exploration & COPY Pipelines)](stages/stage-07/lesson-26/README.md) — [Lesson 26 cheat sheet](stages/stage-07/lesson-26/Lesson_26_Cheat_Sheet.pdf)
- [Stage 7, Lesson 27: Distributions, Mean vs Median, Segmentation & Simpson's Paradox](stages/stage-07/lesson-27/README.md) — [Lesson 27 cheat sheet](stages/stage-07/lesson-27/Lesson_27_Cheat_Sheet.pdf)
- [Stage 7, Lesson 28: Fair Period Comparisons, Correlation vs Causation & Communicating Uncertainty](stages/stage-07/lesson-28/README.md) — [Lesson 28 cheat sheet](stages/stage-07/lesson-28/Lesson_28_Cheat_Sheet.pdf)

### Stage 8: Checked AI-Assisted Analysis

- [Stage 8, Lesson 29: Schema-Aware Prompting & Privacy-First Local AI Workflows](stages/stage-08/lesson-29/README.md) — [Lesson 29 cheat sheet](stages/stage-08/lesson-29/Lesson_29_Cheat_Sheet.pdf)
- [Stage 8, Lesson 30: Generating & Auditing Spreadsheet Formulas, Power Query & =PY() Snippets](stages/stage-08/lesson-30/README.md) — [Lesson 30 cheat sheet](stages/stage-08/lesson-30/Lesson_30_Cheat_Sheet.pdf)
- [Stage 8, Lesson 31: Generating, Reviewing & Debugging PostgreSQL/DuckDB SQL with Minimal Examples](stages/stage-08/lesson-31/README.md) — [Lesson 31 cheat sheet](stages/stage-08/lesson-31/Lesson_31_Cheat_Sheet.pdf)
- [Stage 8, Lesson 32: Catching AI Hallucinations: Golden Tests, Fabricated Columns & Narrative Audits](stages/stage-08/lesson-32/README.md) — [Lesson 32 cheat sheet](stages/stage-08/lesson-32/Lesson_32_Cheat_Sheet.pdf)

### Stage 9: Repeatable Pipelines, Dashboards & Project 3

- [Stage 9, Lesson 33: Clean SQL Exports & Refreshable Workbooks](stages/stage-09/lesson-33/README.md) — [Lesson 33 cheat sheet](stages/stage-09/lesson-33/Lesson_33_Cheat_Sheet.pdf)
- [Stage 9, Lesson 34: Automated Control Totals, Exception Tables & Month-2 Data Refresh Stress Test](stages/stage-09/lesson-34/README.md) — [Lesson 34 cheat sheet](stages/stage-09/lesson-34/Lesson_34_Cheat_Sheet.pdf)
- [Stage 9, Lesson 35: Designing Focused Executive Dashboards & Evidence-Backed Business Memos](stages/stage-09/lesson-35/README.md) — [Lesson 35 cheat sheet](stages/stage-09/lesson-35/Lesson_35_Cheat_Sheet.pdf)
- [Stage 9, Lesson 36 (Project 3): Publish a Review-Ready Interactive Retail Dashboard & Stakeholder Brief](stages/stage-09/lesson-36/README.md) — [Lesson 36 cheat sheet](stages/stage-09/lesson-36/Lesson_36_Cheat_Sheet.pdf)

### Stage 10: Query Performance, Reproducibility & End-to-End Capstone

- [Stage 10, Lesson 37: Reading PostgreSQL 19 EXPLAIN (ANALYZE, BUFFERS) Plans & Practical Indexing](stages/stage-10/lesson-37/README.md) — [Lesson 37 cheat sheet](stages/stage-10/lesson-37/Lesson_37_Cheat_Sheet.pdf)
- [Stage 10, Lesson 38: Reproducible Analyst Handovers, Metric Definition Sheets & Quality Checklists](stages/stage-10/lesson-38/README.md) — [Lesson 38 cheat sheet](stages/stage-10/lesson-38/Lesson_38_Cheat_Sheet.pdf)
- [Stage 10, Lesson 39: Capstone Part 1 — Scope the Business Question, Profile Raw Data & Build Validated SQL Models](stages/stage-10/lesson-39/README.md) — [Lesson 39 cheat sheet](stages/stage-10/lesson-39/Lesson_39_Cheat_Sheet.pdf)
- [Stage 10, Lesson 40: Capstone Part 2 — Build the Refreshable Dashboard, Audit AI Contributions & Present the Executive Brief](stages/stage-10/lesson-40/README.md) — [Lesson 40 cheat sheet](stages/stage-10/lesson-40/Lesson_40_Cheat_Sheet.pdf)

## Start here

Download the complete repository using GitHub's **Code → Download ZIP** and extract it, or clone it. Keep the folder structure intact so lesson links and relative file paths work. Run terminal commands from the extracted repository root unless a lesson says otherwise.

- **Spreadsheet route:** open the [five synthetic CSV tables](practice/data/) in Excel or Google Sheets. Start with the [data dictionary](practice/DATA_DICTIONARY.md) and [practice exercises](practice/EXERCISES.md); no database is required to inspect these files.
- **SQL route:** install Python 3 and PostgreSQL with `psql`, then follow the [isolated local database setup](practice/README.md#local-setup). pgAdmin is optional; it does not replace `psql` for the supplied Python loaders. No hosted database, Academy login or password is supplied.
- **Project 2:** use its [separate dataset and schema](practice/project2/README.md), not the basic kit's columns or status values.
- **AI route:** review [lesson 11's privacy guidance](lessons/11-use-ai-without-exposing-sensitive-data/README.md) first. Use only synthetic course data; AI output is a suggestion, not verified evidence. No paid AI integration is needed to run the supplied Python/SQL practice kit.

Each lesson states a learning objective and links its available resources. Some SQL resources contain self-contained `VALUES` fixtures: their results need not match the retailer kit. Compare expected results only with the dataset, population and metric named in that exercise.

## Course materials

- [1. Course Introduction and Landing-Page Video](lessons/01-course-introduction-and-landing-page-video/README.md)
- [2. What Data Analysts Actually Do](lessons/02-what-data-analysts-actually-do/README.md)
- [3. Turn a Business Question into a Data Question](lessons/03-turn-a-business-question-into-a-data-question/README.md)
- [4. Rows, Columns, Grain and Data Types](lessons/04-rows-columns-grain-and-data-types/README.md)
- [5. Meet the Course Case Study](lessons/05-meet-the-course-case-study/README.md)
- [6. Define Success Before Opening a Tool](lessons/06-define-success-before-opening-a-tool/README.md)
- [7. Choose Your Spreadsheet Route](lessons/07-choose-your-spreadsheet-route/README.md)
- [8. Create the SQL Practice Environment](lessons/08-create-the-sql-practice-environment/README.md)
- [9. Import and Inspect CSV Files](lessons/09-import-and-inspect-csv-files/README.md)
- [10. Organize Raw Data and Working Files](lessons/10-organize-raw-data-and-working-files/README.md)
- [11. Use AI Without Exposing Sensitive Data](lessons/11-use-ai-without-exposing-sensitive-data/README.md)
- [12. Run the First End-to-End Check](lessons/12-run-the-first-end-to-end-check/README.md)
- [13. Work with Structured Data](lessons/13-work-with-structured-data/README.md)
- [14. Sort and Filter Without Breaking Records](lessons/14-sort-and-filter-without-breaking-records/README.md)
- [15. Relative and Absolute References](lessons/15-relative-and-absolute-references/README.md)
- [16. Essential Summary Formulas](lessons/16-essential-summary-formulas/README.md)
- [17. Logic, Blanks and Formula Errors](lessons/17-logic-blanks-and-formula-errors/README.md)
- [18. Build a Small Calculated Table](lessons/18-build-a-small-calculated-table/README.md)
- [19. Profile Before You Clean](lessons/19-profile-before-you-clean/README.md)
- [20. Clean Text and Categories](lessons/20-clean-text-and-categories/README.md)
- [21. Handle Dates and Numeric Text](lessons/21-handle-dates-and-numeric-text/README.md)
- [22. Decide What a Duplicate Means](lessons/22-decide-what-a-duplicate-means/README.md)
- [23. Treat Missing Values and Outliers](lessons/23-treat-missing-values-and-outliers/README.md)
- [24. Validate the Cleaned Result](lessons/24-validate-the-cleaned-result/README.md)
- [25. Conditional Counts and Sums](lessons/25-conditional-counts-and-sums/README.md)
- [26. Look Up Related Attributes](lessons/26-look-up-related-attributes/README.md)
- [27. Create and Audit a Pivot Table](lessons/27-create-and-audit-a-pivot-table/README.md)
- [28. Choose a Clear Chart](lessons/28-choose-a-clear-chart/README.md)
- [29. Refresh a Summary Correctly](lessons/29-refresh-a-summary-correctly/README.md)
- [30. Project 1: Build a Sales Snapshot](lessons/30-project-1-build-a-sales-snapshot/README.md)
- [31. Understand Tables, Keys and Schemas](lessons/31-understand-tables-keys-and-schemas/README.md)
- [32. SELECT, FROM and Column Aliases](lessons/32-select-from-and-column-aliases/README.md)
- [33. Filter with WHERE](lessons/33-filter-with-where/README.md)
- [34. IN, BETWEEN and Pattern Matching](lessons/34-in-between-and-pattern-matching/README.md)
- [35. Sort and Limit Results](lessons/35-sort-and-limit-results/README.md)
- [36. SQL NULL and Three-Valued Logic](lessons/36-sql-null-and-three-valued-logic/README.md)
- [37. Arithmetic and Numeric Types](lessons/37-arithmetic-and-numeric-types/README.md)
- [38. CASE for Business Categories](lessons/38-case-for-business-categories/README.md)
- [39. COALESCE and Safe Division](lessons/39-coalesce-and-safe-division/README.md)
- [40. Text Functions for Consistent Labels](lessons/40-text-functions-for-consistent-labels/README.md)
- [41. Dates, Timestamps and Reporting Periods](lessons/41-dates-timestamps-and-reporting-periods/README.md)
- [42. Cast Carefully and Validate Assumptions](lessons/42-cast-carefully-and-validate-assumptions/README.md)
- [43. COUNT, SUM, AVG, MIN and MAX](lessons/43-count-sum-avg-min-and-max/README.md)
- [44. GROUP BY and Output Grain](lessons/44-group-by-and-output-grain/README.md)
- [45. WHERE Versus HAVING](lessons/45-where-versus-having/README.md)
- [46. Distinct Counts and Conditional Aggregation](lessons/46-distinct-counts-and-conditional-aggregation/README.md)
- [47. Ratios, Rates and Weighted Averages](lessons/47-ratios-rates-and-weighted-averages/README.md)
- [48. Create a Metric Definition Sheet](lessons/48-create-a-metric-definition-sheet/README.md)
- [49. INNER JOIN and Matching Keys](lessons/49-inner-join-and-matching-keys/README.md)
- [50. LEFT JOIN and Missing Matches](lessons/50-left-join-and-missing-matches/README.md)
- [51. One-to-Many and Many-to-Many Joins](lessons/51-one-to-many-and-many-to-many-joins/README.md)
- [52. Join Conditions Versus Filters](lessons/52-join-conditions-versus-filters/README.md)
- [53. Pre-Aggregate Before Joining](lessons/53-pre-aggregate-before-joining/README.md)
- [54. Reconcile a Joined Dataset](lessons/54-reconcile-a-joined-dataset/README.md)
- [55. Use a Scalar or Table Subquery](lessons/55-use-a-scalar-or-table-subquery/README.md)
- [56. Common Table Expressions](lessons/56-common-table-expressions/README.md)
- [57. EXISTS and Missing Relationships](lessons/57-exists-and-missing-relationships/README.md)
- [58. UNION ALL Versus UNION](lessons/58-union-all-versus-union/README.md)
- [59. Build a Reusable View](lessons/59-build-a-reusable-view/README.md)
- [60. Debug One Query Step at a Time](lessons/60-debug-one-query-step-at-a-time/README.md)
- [61. Window Functions Versus GROUP BY](lessons/61-window-functions-versus-group-by/README.md)
- [62. ROW_NUMBER, RANK and DENSE_RANK](lessons/62-row-number-rank-and-dense-rank/README.md)
- [63. Running Totals and Explicit Frames](lessons/63-running-totals-and-explicit-frames/README.md)
- [64. LAG and Period Comparisons](lessons/64-lag-and-period-comparisons/README.md)
- [65. Percentage of Total and Customer Segments](lessons/65-percentage-of-total-and-customer-segments/README.md)
- [66. Project 2: Deliver a SQL Analysis Pack](lessons/66-project-2-deliver-a-sql-analysis-pack/README.md)
- [67. Start with Distribution and Coverage](lessons/67-start-with-distribution-and-coverage/README.md)
- [68. Mean, Median and Spread](lessons/68-mean-median-and-spread/README.md)
- [69. Segment Before You Conclude](lessons/69-segment-before-you-conclude/README.md)
- [70. Correlation Is Not Causation](lessons/70-correlation-is-not-causation/README.md)
- [71. Compare Periods Fairly](lessons/71-compare-periods-fairly/README.md)
- [72. Communicate Uncertainty and Limits](lessons/72-communicate-uncertainty-and-limits/README.md)
- [73. Match AI to the Analysis Task](lessons/73-match-ai-to-the-analysis-task/README.md)
- [74. Write a Schema-Aware Prompt](lessons/74-write-a-schema-aware-prompt/README.md)
- [75. Generate and Review Spreadsheet Formulas](lessons/75-generate-and-review-spreadsheet-formulas/README.md)
- [76. Generate and Review SQL](lessons/76-generate-and-review-sql/README.md)
- [77. Debug with a Minimal Example](lessons/77-debug-with-a-minimal-example/README.md)
- [78. Maintain a Prompt and Correction Log](lessons/78-maintain-a-prompt-and-correction-log/README.md)
- [79. A Working Query Can Still Be Wrong](lessons/79-a-working-query-can-still-be-wrong/README.md)
- [80. Create Known-Answer Test Cases](lessons/80-create-known-answer-test-cases/README.md)
- [81. Verify Numbers Independently](lessons/81-verify-numbers-independently/README.md)
- [82. Check Fabricated Columns and Functions](lessons/82-check-fabricated-columns-and-functions/README.md)
- [83. Challenge the Narrative](lessons/83-challenge-the-narrative/README.md)
- [84. Repair an AI-Generated Analysis](lessons/84-repair-an-ai-generated-analysis/README.md)
- [85. Decide What Belongs in Each Tool](lessons/85-decide-what-belongs-in-each-tool/README.md)
- [86. Design a Reliable Export](lessons/86-design-a-reliable-export/README.md)
- [87. Import and Refresh the Workbook](lessons/87-import-and-refresh-the-workbook/README.md)
- [88. Introduce Power Query Where Available](lessons/88-introduce-power-query-where-available/README.md)
- [89. Add Control Totals and Exceptions](lessons/89-add-control-totals-and-exceptions/README.md)
- [90. Write a Refresh Runbook](lessons/90-write-a-refresh-runbook/README.md)
- [91. Choose the Audience and Decision](lessons/91-choose-the-audience-and-decision/README.md)
- [92. Design a Focused Dashboard](lessons/92-design-a-focused-dashboard/README.md)
- [93. Avoid Misleading Visuals](lessons/93-avoid-misleading-visuals/README.md)
- [94. Write Findings with Evidence](lessons/94-write-findings-with-evidence/README.md)
- [95. Use AI to Improve Wording Responsibly](lessons/95-use-ai-to-improve-wording-responsibly/README.md)
- [96. Project 3: Publish a Review-Ready Report](lessons/96-project-3-publish-a-review-ready-report/README.md)
- [97. Build an Analysis Quality Checklist](lessons/97-build-an-analysis-quality-checklist/README.md)
- [98. Make Results Reproducible](lessons/98-make-results-reproducible/README.md)
- [99. Read a Basic Query Plan](lessons/99-read-a-basic-query-plan/README.md)
- [100. Improve a Query Carefully](lessons/100-improve-a-query-carefully/README.md)
- [101. Protect the Working Environment](lessons/101-protect-the-working-environment/README.md)
- [102. Package an Analyst Handover](lessons/102-package-an-analyst-handover/README.md)
- [103. Choose and Scope the Business Question](lessons/103-choose-and-scope-the-business-question/README.md)
- [104. Profile and Prepare the Inputs](lessons/104-profile-and-prepare-the-inputs/README.md)
- [105. Build and Validate the SQL Analysis](lessons/105-build-and-validate-the-sql-analysis/README.md)
- [106. Create the Spreadsheet Report](lessons/106-create-the-spreadsheet-report/README.md)
- [107. Audit AI Contributions and Findings](lessons/107-audit-ai-contributions-and-findings/README.md)
- [108. Project 4: Present and Hand Over the Analysis](lessons/108-project-4-present-and-hand-over-the-analysis/README.md)

Each lesson keeps its own source examples and resources. Follow the lesson instructions before running an example. Workflow results and commit identifiers are evidence only after their actual execution.

