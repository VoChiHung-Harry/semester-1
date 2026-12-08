select c.name, c.email, c.customer_id 
from customers c left join loyalty_accounts la on c.customer_id = la.customer_id 
where la.customer_id is null;
