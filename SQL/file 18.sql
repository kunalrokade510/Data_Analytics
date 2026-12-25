use samp;

-- create table order_cancellations (
-- 	log_id int primary key auto_increment,
--     order_id int,
--     cancellations_on datetime,
--     reason varchar(150)
-- );

delimiter //
create trigger trg_log_order_canc
after update on orders
for each row
begin
	if new.order_status = 'cancelled'
    and old.order_status <> 'cancelled' then
		insert into order_cancellations
		(order_id, order_status, reason)
		values
		(new.order_id, now(), 'order cancelled by user');
    end if;
end //

delimiter ;