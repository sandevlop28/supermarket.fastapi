from fastapi import FastAPI

app = FastAPI(title="Supermarket")

@app.get("/api/health")
def health():
    return {"status": "ok"}