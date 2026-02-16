from fastapi import FastAPI
from app.routes.triage_routes import router as triage_router

app = FastAPI()

app.include_router(triage_router)
@app.get("/")
async def root():
    return {"message": "Donation Triage API Running"}
