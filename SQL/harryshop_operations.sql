select * from customers;
select * from orders;
select * from products;
select * from order_items;
select * from payments;

SELECT SUM(amount) AS total_revenue
FROM payments;

select p.product_name,
	sum(oi.quantity * p.price) as product_revenue
from order_items oi
join products p on oi.product_id = p.product_id
join orders o on oi.order_id = o.order_id
where o.order_status = 'Delivered'
group by p.product_name
order by product_revenue desc;

select c.name,
	sum(p.amount) as total_spent
from customers c
join orders o on c.customer_id = o.customer_id
join payments p on o.order_id = p. order_id
group by c.name
order by total_spent desc;