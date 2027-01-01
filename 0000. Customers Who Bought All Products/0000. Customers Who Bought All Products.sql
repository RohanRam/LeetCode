1Select customer_id from Customer 
2group by customer_id 
3HAVING COUNT(DISTINCT product_key) = (
4    SELECT COUNT(*) FROM Product
5);