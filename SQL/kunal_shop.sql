create database kunalshop;
use kunalshop;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(50) UNIQUE,
    city VARCHAR(50),
    signup_date DATE
);

CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock INT
);

create table orders (
	order_id int primary key auto_increment,
    customer_id int,
    order_date date,
    order_status varchar(50),
    foreign key (customer_id) references customers(customer_id)
);

create table order_items(
order_item_id int primary key auto_increment,
order_id int,
product_id int,
quantity int,
foreign key(order_id) references orders(order_id),
foreign key(product_id) references products(product_id)
);

create table payment(
payment_id int primary key auto_increment,
order_id int,
payment_mode varchar(50),
amount decimal(10,2),
payment_date date,
foreign key (order_id) references orders(order_id)
);

