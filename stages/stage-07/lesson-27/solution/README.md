# Lesson 27 Mini-Challenge Solution

Run the reference solution from the `lesson-27/` folder:
```bash
duckdb -no-agent -c ".read solution/challenge_solution.sql"
```

- **Part A** flags `Web` (`5.75x`, Mean `$428.41` vs Median `$74.48`) and `Store` (`3.47x`, Mean `$242.47` vs Median `$69.88`) as `WHALE_SKEWED`, while `Mobile` (`1.00x`, Mean `$68.64` vs Median `$68.41`) is `BALANCED`.
- **Part B** confirms `Old_Checkout` received `800 Desktop / 200 Mobile (20.0% Mobile)` while `New_Checkout` received `200 Desktop / 800 Mobile (80.0% Mobile)`, exposing the traffic-mix confounder behind Simpson's Paradox.
