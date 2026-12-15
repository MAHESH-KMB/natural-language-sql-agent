# Natural Language SQL Agent

A portfolio analytics assistant that translates business questions into restricted PostgreSQL queries and summarizes results.

![CI](https://github.com/MAHESH-KMB/natural-language-sql-agent/actions/workflows/ci.yml/badge.svg)

## Architecture

```mermaid
flowchart TD
 UI[React analytics dashboard] --> API[FastAPI]
 API --> G[LangGraph SQL generation]
 DB[(PostgreSQL sales dataset)] --> M[Schema discovery]
 M --> G
 G --> V[SQLGlot validation]
 V -->|Accepted| E[Read-only execution]
 V -->|Rejected| R{Retry available?}
 E --> DB
 E -->|Execution error| R
 R -->|Yes| G
 R -->|No| F[Return error]
 E -->|Success| S[LLM result summary]
 S --> UI
 F --> UI
```

## Features

Schema-aware SQL generation, bounded correction (two attempts), SELECT validation, table allowlist, read-only transactions, five-second statement timeout, 200-row output limit, generated SQL preview, result tables and numeric charts.

Stack: Python, FastAPI, LangGraph, OpenAI, PostgreSQL, SQLGlot, React, TypeScript, Docker and GitHub Actions.

## Quick start

Create a local .env file (ignored by Git). Replace the example values with strong local passwords and your own API key. URL-encode the reader password in DATABASE_URL if needed.

```dotenv
POSTGRES_PASSWORD=replace_admin_password
SQL_READER_PASSWORD=replace_reader_password
DATABASE_URL=postgresql://sql_reader:replace_reader_password@db:5432/analytics
OPENAI_API_KEY=replace_with_your_key
```

```bash
docker compose up --build
```

Open http://localhost:8080. Database initialization runs on a fresh PostgreSQL volume. Use the restricted reader role, not the administrator account.

## Example questions

- Which region generated the highest revenue?
- What is the total revenue by product?
- How many units were sold in each month?

API: GET /health, GET /schema, POST /ask with JSON body containing question. The backend returns SQL, rows, summary and attempts.

## Testing

```bash
pip install -r requirements.txt pytest httpx
python -m pytest -q
```

The initial CI run passed nine backend test cases and the frontend build.

## Limitations

Portfolio prototype using synthetic sales data. SQL parsing is a defense layer, not a complete security boundary; least-privilege database credentials are required. Live database permissions, Docker runtime and model execution remain unverified. No authentication or production monitoring is implemented.
