from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"name": "release-readiness", "version": "0.1.0"}

@app.get("/health")
def health():
    return {"status":"healthy"}