SELECT case_name, label, COALESCE(label, 'Unlabelled') AS display_label,
       numerator, denominator,
       numerator / NULLIF(denominator, 0) AS ratio
FROM (VALUES
    ('positive', 'Known', 10::numeric, 2::numeric),
    ('zero', NULL, 10::numeric, 0::numeric),
    ('missing_denominator', 'Known', 10::numeric, NULL::numeric),
    ('missing_numerator', 'Known', NULL::numeric, 2::numeric)
) AS examples(case_name, label, numerator, denominator)
ORDER BY case_name;
