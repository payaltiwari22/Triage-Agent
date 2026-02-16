from app.services.classification_service import ClassificationService
from app.services.entity_service import EntityService
from app.services.ticket_service import TicketService
from app.services.response_service import ResponseService


class TriageService:
    """
    Core Orchestrator Service

    Responsible for:
    - Coordinating classification
    - Extracting entities
    - Applying business logic
    - Creating tickets (if complaint)
    - Generating draft response
    - Returning structured final output
    """

    def __init__(self):
        self.classifier = ClassificationService()
        self.entity_service = EntityService()
        self.ticket_service = TicketService()
        self.response_service = ResponseService()

    async def process_message(self, message: str) -> dict:
        """
        Main workflow method.
        """

        # 1️⃣ Classification Phase
        classification = await self.classifier.classify(message)

        intent = classification.get("intent", "general_inquiry")
        urgency = classification.get("urgency", "Medium")
        is_complaint = classification.get("is_complaint", False)

        # 2️⃣ Entity Extraction Phase
        entities = await self.entity_service.extract(message)

        # 3️⃣ Ticket Creation Phase (Only if complaint)
        ticket = None

        if is_complaint:
            resolution_days = self.ticket_service.map_resolution_days(urgency)

            ticket = await self.ticket_service.create_ticket(
                intent=intent,
                urgency=urgency,
                resolution_days=resolution_days,
                entities=entities
            )

        # 4️⃣ Draft Response Generation
        draft_reply = await self.response_service.generate(
            message=message,
            classification={
                "intent": intent,
                "urgency": urgency,
                "is_complaint": is_complaint
            },
            entities=entities,
            ticket=ticket
        )

        # 5️⃣ Final Structured Response
        return {
            "intent": intent,
            "urgency": urgency,
            "is_complaint": is_complaint,
            "entities": entities,
            "ticket": ticket,
            "draft_reply": draft_reply
        }
