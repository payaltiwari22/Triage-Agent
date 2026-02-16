import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class EntityService:
    """
    Extracts structured donation-related entities.
    """

    async def extract(self, message: str) -> dict:

        prompt = f"""
You are a strict JSON extractor.

Extract the following fields from the message.
If a field is not found, return null.

Fields:
- donation_id
- amount
- date
- name
- contact

Return ONLY valid JSON.
Do NOT wrap in markdown.
Do NOT explain.
Do NOT add extra text.

Format exactly:

{{
  "donation_id": null,
  "amount": null,
  "date": null,
  "name": null,
  "contact": null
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

            return {
                "donation_id": result.get("donation_id"),
                "amount": result.get("amount"),
                "date": result.get("date"),
                "name": result.get("name"),
                "contact": result.get("contact")
            }

        except Exception:
            # Safe fallback
            return {
                "donation_id": None,
                "amount": None,
                "date": None,
                "name": None,
                "contact": None
            }
