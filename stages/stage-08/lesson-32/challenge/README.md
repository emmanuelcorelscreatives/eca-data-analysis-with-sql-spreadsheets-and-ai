# Lesson 32 Challenge: Audit a Hallucinated AI Channel Brief

## Your Mission
Inspect `narratives/challenge_ai_channel_memo.md`, which contains a **seeded AI hallucination** about HarborMart's Q1 2027 channels.
Write `solution/challenge_solution.py` that:
1. Runs `audit_memo()` on `narratives/challenge_ai_channel_memo.md` and asserts it catches **2 hallucinations** (the made-up `$25,900.00` Store revenue and the `0.48%` 100x unit error).
2. Builds the corrected channel brief using exact values from `golden/expected_q1_2027.json` (`Store: $20,857.06 / 47.63%`, `Web: $20,030.09`, `Mobile: $18,863.70`) and verifies `audit_memo()` passes with **0 errors**.
