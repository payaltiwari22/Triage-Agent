from app.services.ticket_service import TicketService

class TriageService:

    def __init__(self):
        self.ticket_service = TicketService()

    async def process_message(self, message: str):

        # MOCK classification
        intent = "double_deduction"
        urgency = "High"
        is_complaint = True

        entities = {
            "donation_id": None,
            "name": None,
            "amount": "5000",
            "date": None,
            "contact": None
        }

        ticket = None

        if is_complaint:
            resolution_days = self.ticket_service.map_resolution_days(urgency)

            ticket = await self.ticket_service.create_ticket(
                intent=intent,
                urgency=urgency,
                resolution_days=resolution_days
            )

        draft_reply = "Dear donor, your complaint has been registered."

        return {
            "intent": intent,
            "urgency": urgency,
            "is_complaint": is_complaint,
            "entities": entities,
            "ticket": ticket,
            "draft_reply": draft_reply
        }
