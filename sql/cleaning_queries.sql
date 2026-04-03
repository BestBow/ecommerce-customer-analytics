-- ============================================
-- CLEANING & ANALYSIS QUERIES
-- ============================================

SELECT * FROM retail_final LIMIT 5;

-- ============================================
-- REVENUE ANALYSIS
-- ============================================

SELECT 
    SUM(quantity * unit_price) AS total_revenue
FROM retail_final;

SELECT 
    customer_id,
    SUM(quantity * unit_price) AS total_spent
FROM retail_final
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

SELECT 
    SUBSTR(invoice_date, 1, 7) AS month,
    SUM(quantity * unit_price) AS revenue
FROM retail_final
GROUP BY month
ORDER BY month;

-- ============================================
-- PRODUCT ANALYSIS
-- ============================================

SELECT 
    description,
    SUM(quantity) AS total_sold
FROM retail_final
GROUP BY description
ORDER BY total_sold DESC
LIMIT 10;

-- ============================================
-- GEOGRAPHIC ANALYSIS
-- ============================================

SELECT 
    country,
    SUM(quantity * unit_price) AS revenue
FROM retail_final
GROUP BY country
ORDER BY revenue DESC;

-- ============================================
-- RFM ANALYSIS
-- ============================================

SELECT 
    customer_id,
    COUNT(DISTINCT invoice_no) AS frequency,
    SUM(quantity * unit_price) AS monetary
FROM retail_final
GROUP BY customer_id;

SELECT 
    customer_id,
    MAX(invoice_date) AS last_purchase
FROM retail_final
GROUP BY customer_id;

SELECT 
    customer_id,
    frequency,
    monetary,
    last_purchase,
    JULIANDAY('2011-12-10') - JULIANDAY(last_purchase) AS recency_days
FROM (
    SELECT 
        customer_id,
        COUNT(DISTINCT invoice_no) AS frequency,
        SUM(quantity * unit_price) AS monetary,
        MAX(invoice_date) AS last_purchase
    FROM retail_final
    GROUP BY customer_id
);

SELECT * FROM rfm LIMIT 10;

-- ============================================
-- CUSTOMER SEGMENTATION
-- ============================================

-- Segment each customer
SELECT 
    customer_id,
    frequency,
    monetary,
    recency,
    CASE 
        WHEN recency < 30 AND frequency > 10 AND monetary > 5000 THEN 'High Value'
        WHEN recency < 60 AND frequency > 5 THEN 'Loyal'
        WHEN recency < 120 THEN 'Potential'
        ELSE 'At Risk'
    END AS segment
FROM rfm;

SELECT 
    segment,
    COUNT(*) AS num_customers
FROM (
    SELECT 
        CASE 
            WHEN recency < 30 AND frequency > 10 AND monetary > 5000 THEN 'High Value'
            WHEN recency < 60 AND frequency > 5 THEN 'Loyal'
            WHEN recency < 120 THEN 'Potential'
            ELSE 'At Risk'
        END AS segment
    FROM rfm
)
GROUP BY segment;