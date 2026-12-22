CREATE ROLE ai_readonly WITH LOGIN PASSWORD 'password';
ALTER ROLE ai_readonly SET statement_timeout = '5s';

CREATE SCHEMA IF NOT EXISTS raw; 

CREATE TABLE raw.patients (
    patient_id int PRIMARY KEY,
    full_name varchar(100) NOT NULL,
    patient_mrn varchar(50) NOT NULL,
    email varchar(100) NOT NULL,
    enrolled_ward varchar(250) NOT NULL,
    updated TIMESTAMP DEFAULT NOW()  
);

CREATE TABLE raw.patient_vitals (
    patient_vitals_id int PRIMARY KEY, 
    patient_id int REFERENCES raw.patients(patient_id),
    patient_mrn varchar(50) NOT NULL, 
    device_id varchar(50) NOT NULL, 
    heart_rate int NOT NULL, 
    systolic_bp int NOT NULL, 
    diastolic_bp int NOT NULL,
    unit varchar(10) NOT NULL, 
    recorded_at TIMESTAMP DEFAULT NOW() 
);

INSERT INTO raw.patients (patient_id, full_name, patient_mrn, email, enrolled_ward) VALUES
(1, 'Alice Smith', 'MRN001', 'alice@example.com', 'Ward A'),
(2, 'Bob Johnson', 'MRN002', 'bob@example.com', 'Ward B'),
(3, 'Charlie Lee', 'MRN003', 'charlie@example.com', 'Ward C');

INSERT INTO raw.patient_vitals (patient_vitals_id, patient_id, patient_mrn, device_id, heart_rate, systolic_bp, diastolic_bp, unit, recorded_at) VALUES
(101, 1, 'MRN001', 'DEV001', 102, 145, 80, 'BPM', '2026-11-20 09:00:00'),
(102, 2, 'MRN002', 'DEV002', 110, 118, 78, 'BPM', '2026-11-20 10:30:00'),
(103, 3, 'MRN003', 'DEV003', 100, 122, 82, 'BPM', '2026-11-21 14:15:00'),
(104, 2, 'MRN002', 'DEV002', 105, 140, 79, 'BPM', '2026-11-21 15:45:00'),
(105, 1, 'MRN001', 'DEV001', 115, 121, 81, 'BPM', '2026-11-21 16:30:00');

CREATE SCHEMA IF NOT EXISTS analytics
GRANT CONNECT ON DATABASE warehouse TO ai_readonly;
GRANT USAGE ON SCHEMA raw, public, analytics TO ai_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA raw, public, analytics TO ai_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA raw, public, analytics GRANT SELECT ON TABLES TO ai_readonly;
