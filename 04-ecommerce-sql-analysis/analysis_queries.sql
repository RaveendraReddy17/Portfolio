-- 1. Overall KPIs for completed orders
SELECT COUNT(DISTINCT o.order_id) AS completed_orders,
       COUNT(DISTINCT o.customer_id) AS purchasing_customers,
       SUM(oi.quantity * oi.unit_price) AS gross_sales
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'Completed';

-- 2. Monthly revenue trend
SELECT DATE_TRUNC('month', o.order_date)::date AS sales_month,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'Completed'
GROUP BY 1 ORDER BY 1;

-- 3. Revenue by category
SELECT p.category, SUM(oi.quantity) AS units_sold,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi JOIN orders o ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'Completed'
GROUP BY p.category ORDER BY revenue DESC;

-- 4. Top products by revenue
SELECT p.product_name, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi JOIN orders o ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC LIMIT 5;

-- 5. Customer lifetime spend
SELECT c.customer_id, c.customer_name,
       COUNT(DISTINCT o.order_id) AS completed_orders,
       SUM(oi.quantity * oi.unit_price) AS lifetime_spend
FROM customers c JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'Completed'
GROUP BY c.customer_id, c.customer_name
ORDER BY lifetime_spend DESC;

-- 6. Repeat customers
SELECT c.customer_id, c.customer_name, COUNT(DISTINCT o.order_id) AS orders
FROM customers c JOIN orders o ON o.customer_id = c.customer_id
WHERE o.status = 'Completed'
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(DISTINCT o.order_id) > 1
ORDER BY orders DESC;

-- 7. Rank products within category using a window function
WITH product_revenue AS (
  SELECT p.category, p.product_name, SUM(oi.quantity * oi.unit_price) AS revenue
  FROM order_items oi JOIN orders o ON o.order_id = oi.order_id
  JOIN products p ON p.product_id = oi.product_id
  WHERE o.status = 'Completed'
  GROUP BY p.category, p.product_name
)
SELECT category, product_name, revenue,
       DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS category_rank
FROM product_revenue ORDER BY category, category_rank;
