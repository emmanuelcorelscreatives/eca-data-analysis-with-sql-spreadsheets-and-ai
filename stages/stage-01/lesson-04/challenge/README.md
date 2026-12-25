# Stage 1 Finale Mini-Challenge: HarborMart Returns Privacy & Control-Total Audit

**Goal:** Apply everything from Stage 1 (Lessons 1-4) before moving to Stage 2.

## Scenario
HarborMart exported challenge/raw/returns_raw.csv with two real-world bugs:
1. Raw customer PII (email and phone columns).
2. Duplicate return RET-003 (a grain violation that inflates total refunds from $378.50 to $493.00).

## Your 4 Tasks
1. Keep challenge/raw/returns_raw.csv read-only (chmod 444) and generate challenge/SHA256SUMS.
2. Deduplicate by return_id into challenge/working/returns_safe.csv (1 row per return_id).
3. Mask PII into customer_token (16-char SHA-256) and email_domain, confirming 0 PII leaks.
4. Reconcile the true refund control total: 5 unique returns, $378.50.

Compare against ../solution/ when done.
