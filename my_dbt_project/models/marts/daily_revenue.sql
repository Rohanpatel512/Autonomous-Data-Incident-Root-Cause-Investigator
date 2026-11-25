SELECT  
    SUM(o.amount * e.rate_to_usd) AS revenue,
    o.order_date
FROM {{source('raw', 'exchange_rates')}} e  
INNER JOIN {{source('raw', 'orders')}} o 
    ON e.currency_code = o.currency_code
WHERE o.order_status = 'finished'
GROUP BY o.order_date