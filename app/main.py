from fastapi import FastAPI
from app.routes.triage_routes import router as triage_router

app = FastAPI(title="Donation Triage API")

app.include_router(triage_router)
