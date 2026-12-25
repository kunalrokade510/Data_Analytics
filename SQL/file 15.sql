use samp;

-- select city, count(*) as total_orders
-- from orders
-- group by city;

select city, avg(price_per_unit) as average_price
from orders
group by city;