SELECT 
    DATE(v.recorded_at) AS recorded_date, 
    p.enrolled_ward,
    COUNT(*) AS alert_count, 
    ROUND(AVG(v.heart_rate), 2) as avg_heart_rate, 
    ROUND(AVG(v.systolic_bp), 2) as avg_systolic_bp
FROM {{source('raw', 'patients')}} p  
INNER JOIN {{source('raw', 'patient_vitals')}} v
    ON p.patient_id = v.patient_id
WHERE unit = 'BPM'
    AND (v.heart_rate > 100 OR v.systolic_bp > 140)
GROUP BY recorded_date, p.enrolled_ward