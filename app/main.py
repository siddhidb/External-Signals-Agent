from fastapi import FastAPI
from app.api.signals_api import router as signals_router

app = FastAPI(title="External Signals Agent")

app.include_router(signals_router)

@app.get("/")
def root():
    return {"message": "External Signals Agent Running"}