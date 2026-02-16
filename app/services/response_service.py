import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class ResponseService:
    """
    Generates professional, empathetic support responses.
    """

    async def generate(self, message, classification, entities, ticket):

        prompt = f"""
You are a professional support assistant for a non-profit donation platform.

Original Message:
{message}

Detected Intent: {classification.get("intent")}
Urgency Level: {classification.get("urgency")}

Extracted Details:
{entities}

Ticket Information:
{ticket}

Instructions:
- Be polite and empathetic.
- Do not hallucinate missing data.
- Do not invent ticket numbers.
- Keep response concise and professional.
- If ticket exists, mention ticket_id clearly.
- Do not promise unrealistic resolution guarantees.
"""

        try:
            response = model.generate_content(prompt)
            return response.text.strip()

        except Exception:
            return "Thank you for reaching out. Our team is reviewing your request and will respond shortly."
