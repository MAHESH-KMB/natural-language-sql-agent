import os
import psycopg
from psycopg.rows import dict_row
from app.validation import validate_sql

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=5, row_factory=dict_row)

def schema():
    with connect() as conn:
        return conn.execute("SELECT table_name, column_name, data_type FROM information_schema.columns WHERE table_schema = 'analytics' ORDER BY table_name, ordinal_position").fetchall()

def execute_query(sql):
    safe = validate_sql(sql)
    with connect() as conn:
        conn.execute("SET TRANSACTION READ ONLY")
        conn.execute("SET LOCAL statement_timeout = '5s'")
        conn.execute("SET LOCAL search_path = analytics, pg_catalog")
        return conn.execute("SELECT * FROM (" + safe + ") AS result LIMIT 200").fetchall()
