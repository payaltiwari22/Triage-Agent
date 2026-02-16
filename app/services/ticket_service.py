from datetime import datetime
from app.db.database import ticket_collection
import uuid


class TicketService:
    """
    Handles all ticket-related database operations.

    Responsibilities:
    - Generate ticket ID
    - Map urgency to resolution days
    - Store ticket in MongoDB
    - Return structured ticket response
    """

    async def create_ticket(
        self,
        intent: str,
        urgency: str,
        resolution_days: int,
        entities: dict
    ) -> dict:
        """
        Creates and stores a ticket in MongoDB.
        """

        ticket_id = self.generate_ticket_id()

        ticket_document = {
            "ticket_id": ticket_id,
            "intent": intent,
            "urgency": urgency,
            "resolution_days": resolution_days,
            "status": "Open",
            "entities": entities,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

        try:
            await ticket_collection.insert_one(ticket_document)
        except Exception as e:
            # In production, log this properly
            raise Exception(f"Database Error: {str(e)}")

        # Return only necessary response fields
        return {
            "ticket_id": ticket_id,
            "resolution_days": resolution_days,
            "status": "Open"
        }

    def generate_ticket_id(self) -> str:
        """
        Generates unique ticket ID
        Format: TCK-YYYY-XXXX
        Example: TCK-2026-A1B2
        """
        year = datetime.now().year
        unique_part = uuid.uuid4().hex[:4].upper()
        return f"TCK-{year}-{unique_part}"

    def map_resolution_days(self, urgency: str) -> int:
        """
        Maps urgency level to resolution time.
        """

        urgency_mapping = {
            "High": 1,
            "Medium": 3,
            "Low": 5
        }

        return urgency_mapping.get(urgency, 3)
