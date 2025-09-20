-- Sample data for NL2SQL demonstration
-- Insert sample data into all tables

-- Insert employees
INSERT INTO employees (name, department, salary, hire_date, email, phone, manager_id) VALUES
('John Doe', 'Engineering', 85000.00, '2022-01-15', 'john.doe@company.com', '555-0101', NULL),
('Jane Smith', 'Engineering', 92000.00, '2021-08-22', 'jane.smith@company.com', '555-0102', 1),
('Mike Johnson', 'Engineering', 78000.00, '2023-03-10', 'mike.johnson@company.com', '555-0103', 1),
('Sarah Wilson', 'Sales', 65000.00, '2022-05-20', 'sarah.wilson@company.com', '555-0201', NULL),
('Tom Brown', 'Sales', 68000.00, '2021-11-30', 'tom.brown@company.com', '555-0202', 4),
('Lisa Davis', 'Sales', 62000.00, '2023-01-25', 'lisa.davis@company.com', '555-0203', 4),
('David Miller', 'Marketing', 58000.00, '2022-09-15', 'david.miller@company.com', '555-0301', NULL),
('Emma Garcia', 'Marketing', 61000.00, '2021-12-05', 'emma.garcia@company.com', '555-0302', 7),
('Alex Rodriguez', 'HR', 62000.00, '2022-07-10', 'alex.rodriguez@company.com', '555-0401', NULL),
('Maria Lopez', 'HR', 59000.00, '2023-02-14', 'maria.lopez@company.com', '555-0402', 9);

-- Insert customers
INSERT INTO customers (name, email, phone, city, state, registration_date) VALUES
('Alice Johnson', 'alice.johnson@email.com', '555-1001', 'New York', 'NY', '2023-01-15'),
('Bob Smith', 'bob.smith@email.com', '555-1002', 'Los Angeles', 'CA', '2023-02-20'),
('Carol Williams', 'carol.williams@email.com', '555-1003', 'Chicago', 'IL', '2023-01-28'),
('David Brown', 'david.brown@email.com', '555-1004', 'Houston', 'TX', '2023-03-05'),
('Eva Davis', 'eva.davis@email.com', '555-1005', 'Phoenix', 'AZ', '2023-02-10'),
('Frank Miller', 'frank.miller@email.com', '555-1006', 'Philadelphia', 'PA', '2023-01-22'),
('Grace Wilson', 'grace.wilson@email.com', '555-1007', 'San Antonio', 'TX', '2023-03-15'),
('Henry Taylor', 'henry.taylor@email.com', '555-1008', 'San Diego', 'CA', '2023-02-28'),
('Iris Anderson', 'iris.anderson@email.com', '555-1009', 'Dallas', 'TX', '2023-01-10'),
('Jack Thomas', 'jack.thomas@email.com', '555-1010', 'San Jose', 'CA', '2023-03-01');

-- Insert products
INSERT INTO products (name, description, price, stock_quantity, category) VALUES
('Laptop Pro 15"', 'High-performance laptop with 16GB RAM', 1299.99, 25, 'Electronics'),
('Wireless Mouse', 'Ergonomic wireless mouse with USB receiver', 29.99, 150, 'Electronics'),
('Office Chair', 'Ergonomic office chair with lumbar support', 299.99, 45, 'Furniture'),
('Standing Desk', 'Adjustable height standing desk', 599.99, 20, 'Furniture'),
('Coffee Maker', 'Automatic drip coffee maker', 79.99, 30, 'Appliances'),
('Bluetooth Headphones', 'Noise-canceling wireless headphones', 199.99, 75, 'Electronics'),
('Desk Lamp', 'LED desk lamp with adjustable brightness', 49.99, 60, 'Furniture'),
('Water Bottle', 'Stainless steel insulated water bottle', 24.99, 100, 'Accessories'),
('Notebook Set', 'Set of 3 premium notebooks', 19.99, 200, 'Stationery'),
('Webcam HD', 'High-definition USB webcam', 89.99, 40, 'Electronics'),
('Monitor 24"', '24-inch 4K monitor', 399.99, 0, 'Electronics'), -- Out of stock
('Keyboard Mechanical', 'Mechanical keyboard with RGB lighting', 149.99, 0, 'Electronics'); -- Out of stock

-- Insert orders
INSERT INTO orders (customer_id, total, order_date, status, shipping_address) VALUES
(1, 1329.98, '2023-03-01', 'delivered', '123 Main St, New York, NY 10001'),
(2, 79.99, '2023-03-02', 'shipped', '456 Oak Ave, Los Angeles, CA 90001'),
(3, 349.98, '2023-03-03', 'processing', '789 Pine St, Chicago, IL 60601'),
(4, 1899.97, '2023-03-04', 'delivered', '321 Elm St, Houston, TX 77001'),
(5, 199.99, '2023-03-05', 'shipped', '654 Maple Dr, Phoenix, AZ 85001'),
(1, 74.98, '2023-03-06', 'delivered', '123 Main St, New York, NY 10001'),
(6, 299.99, '2023-03-07', 'processing', '987 Cedar Ln, Philadelphia, PA 19101'),
(7, 649.98, '2023-03-08', 'shipped', '147 Birch Rd, San Antonio, TX 78201'),
(8, 229.98, '2023-03-09', 'delivered', '258 Spruce St, San Diego, CA 92101'),
(9, 89.99, '2023-03-10', 'processing', '369 Willow Way, Dallas, TX 75201');

-- Insert order items
INSERT INTO order_items (order_id, product_id, quantity, price) VALUES
-- Order 1: Laptop + Mouse
(1, 1, 1, 1299.99),
(1, 2, 1, 29.99),

-- Order 2: Coffee Maker
(2, 5, 1, 79.99),

-- Order 3: Office Chair + Desk Lamp
(3, 3, 1, 299.99),
(3, 7, 1, 49.99),

-- Order 4: Standing Desk + Laptop + Headphones
(4, 4, 1, 599.99),
(4, 1, 1, 1299.99),
(4, 6, 1, 199.99),

-- Order 5: Bluetooth Headphones
(5, 6, 1, 199.99),

-- Order 6: Water Bottle + Desk Lamp
(6, 8, 1, 24.99),
(6, 7, 1, 49.99),

-- Order 7: Office Chair
(7, 3, 1, 299.99),

-- Order 8: Standing Desk + Water Bottle
(8, 4, 1, 599.99),
(8, 8, 2, 24.99),

-- Order 9: Headphones + Notebook Set
(9, 6, 1, 199.99),
(9, 9, 1, 19.99),

-- Order 10: Webcam
(10, 10, 1, 89.99);

-- Add some data integrity
UPDATE products SET updated_at = CURRENT_TIMESTAMP;