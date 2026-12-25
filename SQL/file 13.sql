-- use samp;

-- create view del_mum_clients as

-- select * from orders
-- where city = 'delhi' and order_status = 'delivered'
-- ;

-- update delivered_orders
-- set price_per_unit = set_price_unit + 105
-- where order_id = 5;

drop view del_mum_clients;
select * from orders;