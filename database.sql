-- ECommerce Database Setup
-- Drop existing database if it exists
DROP DATABASE IF EXISTS ecommerce;

-- Create database
CREATE DATABASE ecommerce;
USE ecommerce;

-- Users Table
CREATE TABLE Users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products Table
CREATE TABLE Products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    image VARCHAR(255),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Cart Table
CREATE TABLE Cart (
    cart_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES Products(product_id) ON DELETE CASCADE,
    UNIQUE KEY unique_cart_item (user_id, product_id)
);

-- Orders Table
CREATE TABLE Orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'Confirmed',
    total_amount DECIMAL(10, 2),
    FOREIGN KEY (user_id) REFERENCES Users(id) ON DELETE CASCADE
);

-- Order Items Table
CREATE TABLE Order_Items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES Products(product_id) ON DELETE CASCADE
);

-- Sample Users Data
INSERT INTO Users (name, email, password) VALUES
('John Doe', 'john@example.com', 'password123'),
('Jane Smith', 'jane@example.com', 'password123'),
('Bob Wilson', 'bob@example.com', 'password123');

-- Sample Products Data
INSERT INTO Products (name, price, stock, image, description) VALUES
('Laptop', 45000.00, 15, 'https://via.placeholder.com/250?text=Laptop', 'High-performance laptop with 16GB RAM'),
('Smartphone', 25000.00, 30, 'https://via.placeholder.com/250?text=Smartphone', 'Latest 5G enabled smartphone'),
('Headphones', 5000.00, 50, 'https://via.placeholder.com/250?text=Headphones', 'Wireless noise-cancelling headphones'),
('Tablet', 35000.00, 20, 'https://via.placeholder.com/250?text=Tablet', '10-inch high-resolution tablet'),
('Smart Watch', 15000.00, 25, 'https://via.placeholder.com/250?text=Watch', 'Fitness tracking smart watch'),
('Camera', 55000.00, 10, 'https://via.placeholder.com/250?text=Camera', 'Professional DSLR camera'),
('USB-C Cable', 800.00, 100, 'https://via.placeholder.com/250?text=Cable', 'Fast charging USB-C cable'),
('Screen Protector', 500.00, 200, 'https://via.placeholder.com/250?text=Protector', 'Tempered glass screen protector');

-- Create Indexes for better performance
CREATE INDEX idx_user_id ON Cart(user_id);
CREATE INDEX idx_product_id ON Cart(product_id);
CREATE INDEX idx_orders_user_id ON Orders(user_id);
CREATE INDEX idx_order_items_order_id ON Order_Items(order_id);
CREATE INDEX idx_email ON Users(email);
