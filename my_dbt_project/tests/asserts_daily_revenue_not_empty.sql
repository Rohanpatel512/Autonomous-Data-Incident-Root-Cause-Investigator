SELECT 1 
WHERE (SELECT COUNT(*) FROM {{ref('daily_revenue')}}) = 0