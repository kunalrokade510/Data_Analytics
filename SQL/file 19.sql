update orders
set order_status = 'cancelled'
where order_id = 2;
select * from orders;