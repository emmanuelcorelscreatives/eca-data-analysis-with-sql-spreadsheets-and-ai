// ============================================================================
// Lesson 30: Auditing AI-Generated Power Query (@get-data) M Code
// Note: Power Query M runs inside Microsoft Excel / Power BI Desktop.
// On Linux we audit the M steps line-by-line and verify the exact same
// transformations in Python/pandas (scripts/audit_workbook_and_py.py).
// ============================================================================

// --- [A] TYPICAL AI-GENERATED @get-data M SNIPPET (3 SILENT BUGS) ---
/*
let
    Source = Csv.Document(File.Contents("harbormart_orders_messy_l30.csv"), [Delimiter=",", Encoding=65001]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // BUG 1: Casts net_revenue_raw directly to number without stripping "$" or locale -> Errors on "$189.00" rows!
    Typed = Table.TransformColumnTypes(PromotedHeaders, {{"net_revenue_raw", type number}}),
    // BUG 2: No Text.Trim on region -> " East " becomes a 5th phantom region in Group By!
    // BUG 3: No explicit null/blank handling on quantity or missing SKU check before summarizing!
    Grouped = Table.Group(Typed, {"region"}, {{"TotalRev", each List.Sum([net_revenue_raw]), type number}})
in
    Grouped
*/

// --- [B] AUDITED PRODUCTION POWER QUERY M SNIPPET (SAFE & REPEATABLE) ---
let
    Source = Csv.Document(
        File.Contents("data/harbormart_orders_messy_l30.csv"),
        [Delimiter=",", Columns=10, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    TrimmedRegion = Table.TransformColumns(PromotedHeaders, {{"region", Text.Trim, type text}}),
    StrippedDollar = Table.TransformColumns(
        TrimmedRegion,
        {{"net_revenue_raw", each Text.Replace(_, "$", ""), type text}}
    ),
    TypedColumns = Table.TransformColumnTypes(
        StrippedDollar,
        {
            {"order_timestamp", type datetime},
            {"region", type text},
            {"sku_id", type text},
            {"quantity", Int64.Type},
            {"unit_price", Currency.Type},
            {"discount_pct", type number},
            {"net_revenue_raw", Currency.Type}
        },
        "en-US"
    ),
    // Explicit half-open January 2027 flag: >= 2027-01-01 00:00:00 and < 2027-02-01 00:00:00
    AddedJanFlag = Table.AddColumn(
        TypedColumns,
        "is_jan_2027",
        each [order_timestamp] >= #datetime(2027, 1, 1, 0, 0, 0) and [order_timestamp] < #datetime(2027, 2, 1, 0, 0, 0),
        type logical
    ),
    GroupedByRegion = Table.Group(
        AddedJanFlag,
        {"region"},
        {
            {"order_count", each Table.RowCount(_), Int64.Type},
            {"blank_qty_rows", each List.Count(List.Select([quantity], each _ = null)), Int64.Type},
            {"total_revenue", each List.Sum([net_revenue_raw]), Currency.Type}
        }
    ),
    SortedRegions = Table.Sort(GroupedByRegion, {{"region", Order.Ascending}})
in
    SortedRegions
