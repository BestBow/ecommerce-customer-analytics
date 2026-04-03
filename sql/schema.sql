-- ============================================
-- SCHEMA: Table Definitions
-- ============================================

CREATE TABLE retail_final AS
SELECT
    Invoice AS invoice_no,
    StockCode AS stock_code,
    Description AS description,
    Quantity AS quantity,
    InvoiceDate AS invoice_date,
    Price AS unit_price,
    "Customer ID" AS customer_id,
    Country AS country
FROM retail_clean;

CREATE TABLE rfm AS
SELECT 
    customer_id,
    COUNT(DISTINCT invoice_no) AS frequency,
    SUM(quantity * unit_price) AS monetary,
    JULIANDAY('2011-12-10') - JULIANDAY(MAX(invoice_date)) AS recency
FROM retail_final
GROUP BY customer_id;