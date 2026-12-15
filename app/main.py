from fastapi import FastAPI
app = FastAPI(title="Natural Language SQL Agent")

@app.get("/health")
def health():
    return {"status": "ok"}
