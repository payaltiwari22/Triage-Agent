from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import os

MONGO_URL = "your_mongodb_connection_string_here"

client = AsyncIOMotorClient(MONGO_URL)
database = client["donation_triage_db"]
ticket_collection = database["tickets"]
