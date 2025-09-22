from fastapi import FastAPI

app = FastAPI(title="Knitting Calculator API")

@app.get("/health")
def health_check():
    return {"status": "ok"}

