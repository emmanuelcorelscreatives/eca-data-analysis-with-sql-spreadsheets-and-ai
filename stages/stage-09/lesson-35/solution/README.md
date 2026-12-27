# Lesson 35 Challenge Solution

Run:

```bash
python3 solution/challenge_solution.py
```

## Answer
| Channel | April orders | April revenue | May orders | May revenue | Change |
|---------|--------------|---------------|------------|-------------|--------|
| Store | 9 | 5,330.07 | 4 | 3,019.71 | -2,310.36 |
| Mobile | 11 | 6,176.60 | 6 | 4,267.64 | -1,908.96 |
| Web | 7 | 5,703.06 | 8 | 6,092.34 | +389.28 |

Store has the largest drop, -2,310.36. Mobile also fell. Web rose by 389.28.
The three changes sum to -3,830.04, which matches the dashboard change from April to May.

## Recommendation
Look at Store and Mobile order volume for May. Do not treat Web as the source of the drop, because Web revenue rose. The channel split does not explain why Store or Mobile orders fell.
