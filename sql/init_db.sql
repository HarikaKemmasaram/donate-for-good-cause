-- Create database
CREATE DATABASE IF NOT EXISTS donations_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE donations_db;

-- ----------------------------
-- 1️⃣ CHARITIES TABLE
-- ----------------------------
CREATE TABLE IF NOT EXISTS charities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    registration_number VARCHAR(100),
    email VARCHAR(255),
    password_hash VARCHAR(255),
    category VARCHAR(100),
    location VARCHAR(255),
    description TEXT,
    website VARCHAR(255),
    logo_url VARCHAR(255),
    status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ----------------------------
-- 2️⃣ DONORS TABLE
-- ----------------------------
CREATE TABLE IF NOT EXISTS donors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255)
);

-- ----------------------------
-- 3️⃣ MONEY DONATIONS TABLE
-- ----------------------------
CREATE TABLE IF NOT EXISTS donations_money (
    id INT AUTO_INCREMENT PRIMARY KEY,
    donor_id INT,
    charity_id INT,
    amount DECIMAL(10,2),
    payment_id VARCHAR(255),
    status ENUM('success', 'failed') DEFAULT 'success',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (donor_id) REFERENCES donors(id),
    FOREIGN KEY (charity_id) REFERENCES charities(id)
);

-- ----------------------------
-- 4️⃣ GOODS DONATIONS TABLE
-- ----------------------------
CREATE TABLE IF NOT EXISTS donations_goods (
    id INT AUTO_INCREMENT PRIMARY KEY,
    donor_id INT,
    charity_id INT,
    pickup_address TEXT,
    pickup_time DATETIME,
    goods_type VARCHAR(100),
    description TEXT,
    photo_url VARCHAR(255),
    status ENUM('pending', 'accepted', 'completed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (donor_id) REFERENCES donors(id),
    FOREIGN KEY (charity_id) REFERENCES charities(id)
);

-- ----------------------------
-- 5️⃣ CHARITY POSTS TABLE (Donation Feed)
-- ----------------------------
CREATE TABLE IF NOT EXISTS charity_posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    charity_id INT,
    donor_name VARCHAR(255),
    donation_type ENUM('money', 'goods'),
    photo_url VARCHAR(255),
    video_url VARCHAR(255),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (charity_id) REFERENCES charities(id)
);
