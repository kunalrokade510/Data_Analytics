use samp;

-- select order_id, customer_name, price_per_unit,
-- (select avg(price_per_unit) from orders) as average from orders;

select * from orders o
where exists (
	select 1
    from orders
    where city = o.city
    and category = 'furniture'
);