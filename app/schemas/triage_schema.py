from pydantic import BaseModel
from typing import Optional, Dict


class TriageRequest(BaseModel):
    message: str


class TicketResponse(BaseModel):
    ticket_id: Optional[str]
    resolution_days: Optional[int]
    status: Optional[str]


class TriageResponse(BaseModel):
    intent: str
    urgency: str
    is_complaint: bool
    entities: Dict
    ticket: Optional[TicketResponse]
    draft_reply: str
