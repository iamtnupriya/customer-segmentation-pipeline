CREATE TABLE IF NOT EXISTS transactions (
    customer_id INT,
    order_id INT PRIMARY KEY,
    order_date DATE,
    amount FLOAT
);