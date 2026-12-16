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

