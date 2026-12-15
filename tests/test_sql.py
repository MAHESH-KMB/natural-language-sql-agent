import pytest
from sqlglot.errors import SqlglotError
from app.validation import validate_sql
from fastapi.testclient import TestClient
from app.main import app

def test_select():
    assert "SELECT" in validate_sql("SELECT region, SUM(revenue) FROM analytics.sales GROUP BY region")

@pytest.mark.parametrize("sql",["DELETE FROM analytics.sales","SELECT * FROM pg_catalog.pg_user","SELECT * FROM sales; DROP TABLE sales","SELECT * INTO copy FROM sales","SELECT * FROM sales FOR UPDATE","WITH x AS (SELECT * FROM sales) SELECT * FROM x"])
def test_reject(sql):
    with pytest.raises((ValueError, SqlglotError)):
        validate_sql(sql)

def test_health():
    assert TestClient(app).get("/health").json()=={"status":"ok"}

def test_missing_config(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY",raising=False)
    assert TestClient(app).post("/ask",json={"question":"Revenue?"}).status_code==503
