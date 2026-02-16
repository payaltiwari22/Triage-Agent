import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class ClassificationService:
    """
    Handles:
    - Intent Detection
    - Urgency Detection
    - Complaint Identification
    """

    ALLOWED_INTENTS = [
        "donation_confirmation",
        "receipt_not_received",
        "payment_failure",
        "double_deduction",
        "refund_request",
        "general_inquiry",
        "appreciation"
    ]

    async def classify(self, message: str) -> dict:

        prompt = f"""
You are a strict JSON API.

Classify the following donation support message.

Rules:
- intent MUST be one of: {self.ALLOWED_INTENTS}
- urgency MUST be one of: High, Medium, Low
- is_complaint MUST be true or false

Return ONLY valid JSON.
Do NOT wrap in markdown.
Do NOT explain.
Do NOT add extra text.

Format exactly:

{{
  "intent": "",
  "urgency": "",
  "is_complaint": true
}}

Message:
{message}
"""

        try:
            response = model.generate_content(prompt)
            text = response.text.strip()

            # 🔥 Clean markdown formatting
            clean_text = (
                text.replace("```json", "")
                    .replace("```", "")
                    .strip()
            )

            result = json.loads(clean_text)

            # ✅ Field Validation
            intent = result.get("intent")
            urgency = result.get("urgency")
            is_complaint = result.get("is_complaint")

            if intent not in self.ALLOWED_INTENTS:
                intent = "general_inquiry"

            if urgency not in ["High", "Medium", "Low"]:
                urgency = "Medium"

            if not isinstance(is_complaint, bool):
                is_complaint = False

            return {
                "intent": intent,
                "urgency": urgency,
                "is_complaint": is_complaint
            }

        except Exception:
            # Safe fallback
            return {
                "intent": "general_inquiry",
                "urgency": "Medium",
                "is_complaint": False
            }
