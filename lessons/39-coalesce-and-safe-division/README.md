# 39. COALESCE and Safe Division

Emmanuel Corels Academy

Choose justified null fallbacks and protect a ratio's denominator with NULLIF.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-data-analysis-with-sql-spreadsheets-and-ai)

## Read-only practice

Run [the independent four-row example](resources/01-null-fallback-and-ratio.sql) in your local practice database's Query Tool, or with `psql --no-psqlrc --dbname=practice --set=ON_ERROR_STOP=1 --file=lessons/39-coalesce-and-safe-division/resources/01-null-fallback-and-ratio.sql` from the repository root. It uses only inline values and does not create or change tables.

Keep the original label and inputs beside the derived display label and ratio. Expected cases: positive denominator gives **5**; zero or missing denominator gives **NULL**, not zero or an exception; missing numerator also gives **NULL**. `COALESCE` supplies `Unlabelled` only for a missing display label, not an invented numeric result. Explain why replacing an unknown ratio with zero would change its meaning. Record your actual results before comparing with these expectations.
