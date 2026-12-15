import os
import psycopg
from openai import OpenAIError
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.database import schema
from app.agent import workflow

app = FastAPI(title="Natural Language SQL Agent")

class Question(BaseModel):
    question: str = Field(min_length=1,max_length=4000)

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/schema")
def get_schema():
    try:
        return {"columns":schema()}
    except (KeyError, psycopg.Error):
        raise HTTPException(503,"Database unavailable")

@app.post("/ask")
def ask(body: Question):
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("DATABASE_URL"):
        raise HTTPException(503,"Model or database not configured")
    try:
        result = workflow.invoke({"question":body.question,"attempts":0})
    except (OpenAIError, psycopg.Error):
        raise HTTPException(502,"Analytics operation failed")
    if result.get("error"):
        raise HTTPException(422,result["error"])
    return {key:result[key] for key in ("sql","rows","summary","attempts")}
