
CREATE ROLE ai_readonly WITH LOGIN PASSWORD 'password';
ALTER ROLE ai_readonly SET statement_timeout = '5s';

CREATE SCHEMA IF NOT EXISTS raw; 

CREATE TABLE raw.customers (
    customer_id int PRIMARY KEY,
    customer_name varchar(100) NOT NULL,
    email varchar(150) NOT NULL, 
    country varchar(50) NOT NULL,
    time_created TIMESTAMP NOT NULL 
);

CREATE TABLE raw.exchange_rates (
    currency_code varchar(10) NOT NULL, 
    rate_to_usd Numeric(6,2) NOT NULL, 
    updated TIMESTAMP DEFAULT NOW()  
);

CREATE TABLE raw.orders ( 
    order_id int PRIMARY KEY,
    customer_id int REFERENCES raw.customers(customer_id),
    amount NUMERIC(10, 2),
    currency_code VARCHAR(10),
    order_status VARCHAR(20),
    order_date DATE
);

GRANT CONNECT ON DATABASE warehouse TO ai_readonly;
GRANT USAGE ON SCHEMA raw, public TO ai_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA raw, public TO ai_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA raw, public GRANT SELECT ON TABLES TO ai_readonly;
