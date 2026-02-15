from datetime import datetime
from app.db.database import ticket_collection
import uuid


class TicketService:

    async def create_ticket(self, intent: str, urgency: str, resolution_days: int):
        
        ticket_id = self.generate_ticket_id()

        ticket_data = {
            "ticket_id": ticket_id,
            "intent": intent,
            "urgency": urgency,
            "resolution_days": resolution_days,
            "status": "Open",
            "created_at": datetime.utcnow()
        }

        await ticket_collection.insert_one(ticket_data)

        return ticket_data

    def generate_ticket_id(self):
        return f"TCK-{datetime.now().year}-{uuid.uuid4().hex[:4].upper()}"

    def map_resolution_days(self, urgency: str):
        mapping = {
            "High": 1,
            "Medium": 3,
            "Low": 5
        }
        return mapping.get(urgency, 5)
