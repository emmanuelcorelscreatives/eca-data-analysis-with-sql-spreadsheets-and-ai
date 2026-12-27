// REVIEWED EXCEL-ONLY CODE - NOT EXECUTED ON THIS LAB MACHINE (Power Query is not installed here).
// The equivalent steps (read UTF-8 CSV, enforce column order, set types, check totals) are
// verified for real with pandas + openpyxl + LibreOffice headless in scripts/refresh_workbook.py.
//
// Power Query M: load the clean PostgreSQL/DuckDB export with explicit types.
let
    // 1. Read the file as UTF-8 (code page 65001), comma-delimited, CSV quoting rules.
    Source = Csv.Document(
        File.Contents("exports/harbormart_orders_clean_pg.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    // 2. Promote the first row to headers.
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    // 3. Lock the column order and fail loudly if a header is missing or renamed.
    LockedOrder = Table.SelectColumns(
        PromotedHeaders,
        {"order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"},
        MissingField.Error
    ),
    // 4. Set explicit types with the "en-US" culture so ISO dates and decimal points parse the same everywhere.
    TypedColumns = Table.TransformColumnTypes(
        LockedOrder,
        {
            {"order_id", type text},
            {"order_date", type date},
            {"region", type text},
            {"channel", type text},
            {"category", type text},
            {"units_sold", Int64.Type},
            {"net_revenue", Currency.Type},
            {"gross_margin", Currency.Type}
        },
        "en-US"
    )
in
    TypedColumns
