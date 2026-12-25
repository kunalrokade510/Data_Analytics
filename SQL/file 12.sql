use samp;

-- create index idx_city
-- on orders(city);
drop index idx_city on orders;
select * from orders where city='Surat';