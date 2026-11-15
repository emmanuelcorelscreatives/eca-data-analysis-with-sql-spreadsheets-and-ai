SELECT product_id, product_name,
       LOWER(TRIM(product_name)) AS normalized_name,
       product_id || ': ' || TRIM(product_name) AS display_label
FROM products
ORDER BY product_id;

SELECT 'ID: ' || NULL::text AS null_label,
       'ID: ' || ''::text AS empty_label;
