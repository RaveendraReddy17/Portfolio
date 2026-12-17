DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id INT PRIMARY KEY, customer_name VARCHAR(100), city VARCHAR(60), signup_date DATE
);
CREATE TABLE products (
  product_id INT PRIMARY KEY, product_name VARCHAR(120), category VARCHAR(60), unit_price NUMERIC(10,2)
);
CREATE TABLE orders (
  order_id INT PRIMARY KEY, customer_id INT REFERENCES customers(customer_id),
  order_date DATE, status VARCHAR(30)
);
CREATE TABLE order_items (
  order_item_id INT PRIMARY KEY, order_id INT REFERENCES orders(order_id),
  product_id INT REFERENCES products(product_id), quantity INT, unit_price NUMERIC(10,2)
);

INSERT INTO customers VALUES
(1,'Aarav Sharma','Hyderabad','2024-01-10'),
(2,'Diya Reddy','Bengaluru','2024-02-15'),
(3,'Kabir Rao','Chennai','2024-03-20'),
(4,'Anaya Kumar','Pune','2024-04-05'),
(5,'Ishaan Patel','Hyderabad','2024-05-12');

INSERT INTO products VALUES
(101,'Wireless Mouse','Accessories',799),
(102,'Mechanical Keyboard','Accessories',2499),
(103,'USB-C Hub','Accessories',1899),
(104,'Laptop Stand','Office',1299),
(105,'Monitor 24 inch','Electronics',10999);

INSERT INTO orders VALUES
(1001,1,'2025-01-05','Completed'),(1002,2,'2025-01-18','Completed'),
(1003,1,'2025-02-03','Completed'),(1004,3,'2025-02-14','Cancelled'),
(1005,4,'2025-03-01','Completed'),(1006,5,'2025-03-11','Completed'),
(1007,2,'2025-03-25','Completed'),(1008,3,'2025-04-02','Completed');

INSERT INTO order_items VALUES
(1,1001,101,2,799),(2,1001,104,1,1299),(3,1002,102,1,2499),
(4,1003,103,1,1899),(5,1004,105,1,10999),(6,1005,105,1,10999),
(7,1006,101,3,799),(8,1007,104,2,1299),(9,1008,102,1,2499),
(10,1008,103,1,1899);
