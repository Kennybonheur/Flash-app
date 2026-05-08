-- Run this in MySQL to set up the social_media database
-- mysql -u root -p < setup_db.sql

CREATE DATABASE IF NOT EXISTS social_media;
USE social_media;

-- Users table
CREATE TABLE IF NOT EXISTS users (
  id   INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL
);

-- Profiles table (one per user)
CREATE TABLE IF NOT EXISTS profiles (
  user_id INT PRIMARY KEY,
  age     INT,
  city    VARCHAR(100),
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Posts table (many per user)
CREATE TABLE IF NOT EXISTS posts (
  id      INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  text    TEXT NOT NULL,
  likes   INT DEFAULT 0,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Optional: seed data
INSERT INTO users (name) VALUES ('Alice'), ('Bob'), ('Carol');
INSERT INTO profiles (user_id, age, city) VALUES (1, 28, 'Kigali'), (2, 34, 'Nairobi'), (3, 22, 'Lagos');
INSERT INTO posts (user_id, text, likes) VALUES
  (1, 'Hello from Kigali!', 12),
  (2, 'Enjoying the sunshine in Nairobi', 7),
  (3, 'Lagos never sleeps', 21),
  (1, 'Another day, another post', 3);
