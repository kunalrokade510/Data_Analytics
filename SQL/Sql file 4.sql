-- select * from orders where quantity > 5;

-- select * from orders where delivery_date is null;

select * from orders;

update orders
set order_status = "Delivered"
where order_id = 10;