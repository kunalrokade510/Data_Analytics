set sql_safe_updates = 0;
select * from orders;
delete from orders
where delivery_date is null;
