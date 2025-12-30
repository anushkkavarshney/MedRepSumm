from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
import ssl
import os

load_dotenv()


# accept multiple possible env var names for robustness
MONGO_URI = os.getenv("MONGODB_URI") or os.getenv("MONGO_URI") or os.getenv("MONGODB_URL") or os.getenv("MONGO_URI_STRING")
DB_NAME = os.getenv("DB_NAME") or os.getenv("MONGO_DB") or "medical_summarizer"


if not MONGO_URI:
    raise RuntimeError("MongoDB connection string not found in environment. Set MONGO_URI or MONGODB_URI in .env")


MONGO_URI = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(
    MONGO_URI,
    tls=True,
    tlsAllowInvalidCertificates=True
)

database = client["medical_summarizer"]


async def init_db():
    # create useful indexes
    await database["users"].create_index([("email", ASCENDING)], unique=True)
    await database["patients"].create_index([("user_id", ASCENDING)])
    await database["reports"].create_index([("patient_id", ASCENDING)])

