-- use samp;
-- select SUM(quantity * price_per_unit) AS total_revenue from orders;
-- select AVG(price_per_unit) from orders;
-- select COUNT(city) from orders;
-- select MIN(price_per_unit), MAX(price_per_unit) from orders;
select customer_name, round(price_per_unit) AS approx_price from orders;