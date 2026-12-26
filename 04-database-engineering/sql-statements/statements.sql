-- ========================= CREATE TABLE =========================
CREATE TABLE cars (
    brand VARCHAR(255),
    model VARCHAR(255),
    year INT
)

-- ========================= INSERT INTO =========================
INSERT INTO cars (brand, model, year)
VALUES ('Forf', 'Mustang', 1964)

-- ========================= INSERT INTO - Multiple values =========================
INSERT INTO cars (brand, model, year)
VALUES 
    ('Forf', 'Mustang', 1964)
    ('BMW', 'Chevrolet', 2000)

-- ========================= Render all columns from table =========================
SELECT * FROM cars;

-- ========================= Render selected columns from table =========================
SELECT brand, model FROM cars;

-- ========================= Add a column to table =========================
ALTER TABLE cars
ADD color VARCHAR(255);

-- ========================= Update the value of the column in the table =========================
UPDATE TABLE cars
SET color = 'black'
WHERE brand = 'Ford';

-- ========================= Update a column Type =========================
ALTER TABLE cars
ALTER COLUMN year
TYPE VARCHAR(4)

-- ========================= Drop a column from the table =========================
ALTER TABLE cars
DROP COLUMN color;

-- ========================= Delete records =========================
DELETE FROM cars
WHERE brand = 'Volvo';

-- ========================= Delete all records =========================
DELETE FROM cars;
-- or
TRUNCATE FROM cars;
-- or
DROP TABLE cars;

-- ========================= PostgreSQL Syntax =========================
SELECT * FROM cars
WHERE brand = 'BMW';

SELECT * FROM cars
WHERE year < 1976;

SELECT * FROM cars
WHERE year > 1975;

SELECT * FROM cars
WHERE brand <> 'Volvo';

SELECT * FROM cars
WHERE brand != 'Volvo';

SELECT * FROM cars
WHERE model LIKE 'M%';

SELECT * FROM cars
WHERE model ILIKE 'm%';

SELECT * FROM cars
WHERE brand = 'Volvo' AND year = 1968;

SELECT * FROM cars
WHERE brand = 'Volvo' OR year = 1975;

SELECT * FROM cars
WHERE brand IN ('Volvo', 'BMW', 'Ford');

SELECT * FROM cars
WHERE year BETWEEN 1970 AND 1980;

SELECT * FROM cars
WHERE model IS NULL;

SELECT * FROM cars
WHERE brand NOT LIKE 'B%';

SELECT * FROM cars
WHERE brand NOT ILIKE 'b%';

SELECT * FROM cars
WHERE year NOT BETWEEN 1970 AND 1980;

SELECT * FROM cars
WHERE brand NOT IN ('Volvo', 'Mercedes', 'Ford');

SELECT * FROM cars
WHERE year NOT BETWEEN 1970 AND 1980;

SELECT * FROM cars
WHERE model IS NOT NULL;

-- ========================= DISTINCT =========================
SELECT DISTINCT country FROM customers;

SELECT COUNT(DISTINCT country)) FROM customers;

-- ========================= WHERE =========================
SELECT * FROM customers
WHERE customer_id = 1;

-- ========================= ORDER BY =========================
SELECT * FROM products
ORDER BY price;

-- ========================= LIMIT & OFFSET =========================
SELECT * FROM products
LIMIT 20
OFFSET 10;

-- ========================= MIN & MAX =========================
SELECT MIN(price), MAX(price) FROM products;

SELECT MIN(price) as "Minimum Price", MAX(price) AS "Maximum Price" 
FROM products;

-- ========================= COUNT =========================
SELECT COUNT(product_id) FROM products;

SELECT COUNT(product_id) FROM products
WHERE category_name = 'new';

-- ========================= SUM =========================
SELECT SUM(price) FROM products;

-- ========================= AVG =========================
SELECT AVG(price) FROM products;

SELECT AVG(price)::NUMERIC(10, 2) FROM products; // 28.87

-- ========================= LIKE =========================
SELECT * FROM customers
WHERE customer_name LIKE 'A%';

SELECT * FROM customers
WHERE customer_name ILIKE 'a%';

SELECT * FROM customers
WHERE customer_name ILIKE '%a%';

SELECT * FROM customers
WHERE customer_name ILIKE '%en';

SELECT * FROM customers
WHERE customer_name LIKE 'L_nd__';

-- ========================= IN =========================
SELECT * FROM customers
WHERE country IN ('Germany', 'France', 'UK');

SELECT * FROM customers
WHERE country NOT IN ('Germany', 'France', 'UK');

SELECT * FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders);

SELECT * FROM customers
WHERE customer_id NOT IN (SELECT customer_id FROM orders);

-- ========================= BETWEEN =========================
SELECT * FROM products
WHERE price BETWEEN 15 AND 20;

SELECT * FROM products
WHERE product_name BETWEEN 'Pavlova' AND 'Tofu';

SELECT * FROM products
WHERE product_name BETWEEN 'Palova' AND 'Tofu'
ORDER BY product_name;

SELECT * FROM products
WHERE order_date BETWEEN '2023-04-12' AND '2023-05-05';

-- ========================= AVG =========================
SELECT customer_id AS customerId
FROM customers;

SELECT customer_id customerId
FROM customers;

SELECT customer_name || unit AS product 
FROM products;

SELECT customer_name || ' ' || unit AS product
FROM products;

SELECT customer_name || ' - ' || unit AS product
FROM products;

SELECT product_name AS "Product Name"
FROM products;

-- ========================= JOIN =========================
SELECT category_id, product_name, category_name
FROM products
INNER JOIN categories ON products.category_id = categories.category_id

-- INNER JOIN: Returns records that have matching values in both tables
-- LEFT JOIN: Returns all records from the left table, and the matched records from the right table
-- RIGHT JOIN: Returns all records from the right table, and the matched records from the left table
-- FULL JOIN: Returns all records when there is a match in either left or right table

-- ========================= JOIN === INNER JOIN =========================
SELECT testproduct_id, product_name, category_name
FROM testproducts
JOIN categories ON testproducts.category_id = categories.category_id;

SELECT testproduct_id, product_name, category_name
FROM testproducts
INNER JOIN categories ON testproducts.category_id = categories.category_id;

-- ========================= LEFT JOIN === LEFT OUTER JOIN =========================
SELECT testproduct_id, product_name, category_name 
FROM testproducts
LEFT JOIN categories ON testproducts.category_id = categories.category_id;

SELECT testproduct_id, product_name, category_name 
FROM testproducts
LEFT OUTER JOIN categories ON testproducts.category_id = categories.category_id;

-- ========================= RIGHT JOIN === RIGHT OUTER JOIN =========================
SELECT testproduct_id, product_name, category_name
FROM testproducts
RIGHT JOIN categories ON testproducts.category_id = categories.category_id;

SELECT testproduct_id, product_name, category_name
FROM testproducts
RIGHT OUTER JOIN categories ON testproducts.category_id = categories.category_id;

-- ========================= RIGHT JOIN === RIGHT OUTER JOIN =========================
SELECT testproduct_id, testproduct_name, category_name 
FROM testproducts
FULL JOIN categories ON testproducts.category_id = categories.category_id;

SELECT testproduct_id, testproduct_name, category_name 
FROM testproducts
FULL OUTER JOIN categories ON testproducts.category_id = categories.category_id;

-- ========================= CROSS JOIN =========================
SELECT testproduct_id, testproduct_name, category_name 
FROM testproducts
CROSS JOIN categories;

-- ========================= UNION =========================
-- They must have the same number of columns
-- The columns must have the same data types
-- The columns must be in the same order

SELECT product_id, product_name
FROM products
UNION
SELECT testproduct_id, product_name
FROM testproducts
ORDER BY product_id;

-- Use UNION ALL to return duplicate values.

SELECT product_id, product_name
FROM products
UNION ALL
SELECT testproduct_id, product_name
FROM testproducts
ORDER BY product_id;