create database if not exists shopease
Character set utf8mb4;

create table if not exists users(
	id int auto_increment Primary key,
    name varchar(50) Not null,
    email varchar(254) not null unique,
    password_hash varchar(255) not null,
    is_verified boolean not null default false,
    created_at timestamp not null default current_timestamp
);

ALTER TABLE users
		ADD column opt_hash varchar(255) NULL,
        add column otp_expires_at DATETIME NULL,
        ADD column otp_sent_at DATETIME NULL,
        ADD column otp_attempts INT UNSIGNED NOT NULL DEFAULT 0;

select * from users;

SHOW TABLES;
DESC users;

ALTER TABLE users
RENAME COLUMN opt_hash TO otp_hash;

DESC users;

CREATE TABLE IF NOT EXISTS catalog_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    brand VARCHAR(60) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    image VARCHAR(255) NOT NULL,
    category VARCHAR(50) NOT NULL,
    budget VARCHAR(20) NOT NULL,
    rating DECIMAL(2, 1) NOT NULL
);
show tables;

select * from catalog_products;

INSERT INTO catalog_products(
    name,brand,price,image,category,budget,rating
)values( 
    "Black Desk lamp",
    "Generic",
    899,
    "https://plus.unsplash.com/premium_photo-1770845340130-382f60b3ca6b?w=900&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    "Home & Kitchen",
    "Low",
    4.5
),
( 
    "Kettle",
    "Generic",
    599,
    "https://images.unsplash.com/photo-1594213114663-d94db9b17125?q=80&w=2338&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    "Home & Kitchen",
    "Low",
    4.0
);