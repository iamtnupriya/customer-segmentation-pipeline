DROP TABLE IF EXISTS customer_summary;

CREATE TABLE customer_summary AS
SELECT 
    customer_id,
    COUNT(order_id) AS frequency,
    SUM(amount) AS monetary,
    MAX(order_date) AS last_purchase
FROM transactions
GROUP BY customer_id;