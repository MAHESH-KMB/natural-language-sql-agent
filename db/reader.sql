-- Run as database administrator after init.sql.
-- Provision sql_reader as a LOGIN role separately with a secure password.
REVOKE ALL ON SCHEMA analytics FROM PUBLIC;
GRANT USAGE ON SCHEMA analytics TO sql_reader;
GRANT SELECT ON analytics.sales TO sql_reader;
ALTER ROLE sql_reader SET default_transaction_read_only = on;
ALTER ROLE sql_reader SET statement_timeout = '5s';
