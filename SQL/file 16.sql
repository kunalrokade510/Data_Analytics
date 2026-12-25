use samp;

delimiter //
create procedure get_orders_by_city(in city_name varchar(50))
begin
	select * from orders
    where city = city_name;
end //

delimiter ;