# Executive brief: HarborMart Plus subscription revenue

## Question
After the Lesson 39 cleanup, which plans and regions produce paid subscription revenue, and how many valid subscriptions are active, paused, or cancelled?

## Headline
Validated paid revenue is 1,263,750.27 across 12,000 valid subscriptions. Business is the largest plan at 574,535.07, and East is the largest region at 560,787.82.

## Findings tied to the validated dashboard
- Status: 9,600 active (80.0%), 1,200 paused (10.0%), and 1,200 cancelled (10.0%).
- Plan: each plan has 3,000 valid subscriptions. Paid revenue is Business 574,535.07 (45.5%), Family 344,615.09 (27.3%), Plus 229,765.06 (18.2%), and Basic 114,835.05 (9.1%).
- Region: East 560,787.82 (44.4%), West 336,217.89 (26.6%), South 224,247.82 (17.7%), North 111,987.90 (8.9%), and Unknown 30,508.84 (2.4%) across 292 subscriptions.
- Month: January 315,915.08, February 315,935.07, and March 315,945.06. April is 210,633.38 and May is 105,321.68.
- Exceptions kept out of the mart: 45 subscriptions with an orphan customer, plus 524 invoice exceptions (494 missing amounts and 30 orphan subscriptions).

## Evidence
- inputs/validation_results.txt: all 10 Lesson 39 tests are PASS, and paid revenue reconciles at 1,263,750.27.
- outputs/dashboard_checks.txt: all 8 dashboard checks are PASS.
- dashboard/harbormart_plus_dashboard.xlsx: KPI, plan, region, status, and monthly sheets built from the exported views.

## Caveat
April and May are lower because the raw invoice export contains fewer invoices in those months: 8,040 in April and 4,005 in May, against 12,015 in each of January, February, and March. This brief does not treat that drop as proven churn.

## Recommendation
Focus retention review on paused subscriptions, and ask the source owners to repair missing regions and missing invoice amounts. Keep Unknown on the regional view so the chart still reconciles to 1,263,750.27. Refresh the dashboard with scripts/refresh.sh whenever the Lesson 39 marts are rebuilt, and do not publish a number that fails a dashboard check.
