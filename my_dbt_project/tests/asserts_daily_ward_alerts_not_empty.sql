SELECT 1
WHERE (SELECT COUNT(*) FROM {{ ref('daily_ward_alerts') }}) = 0