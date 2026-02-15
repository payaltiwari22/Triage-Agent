from fastapi import APIRouter
from app.schemas.triage_schema import TriageRequest, TriageResponse
from app.services.triage_service import TriageService

router = APIRouter()
triage_service = TriageService()


@router.post("/donation-triage", response_model=TriageResponse)
async def donation_triage(request: TriageRequest):
    result = await triage_service.process_message(request.message)
    return result
