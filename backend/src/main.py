from fastapi import FastAPI
from api.v1.routes import router as v1_router

app = FastAPI(title="Sport Booking Backend")

app.include_router(v1_router, prefix="/api/v1")

@app.get("/")
def health_check():
    return {"status": "ok"}
