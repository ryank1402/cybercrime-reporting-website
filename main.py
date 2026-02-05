from pymongo import MongoClient
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["cyber_security"]
collection = db["users"]

collection.insert_one({
    "name": "Aryan",
    "source": "Python",
    "status": "Full DB connection successful",
    "timestamp": datetime.utcnow()
})

print("✅ Python → MongoDB connection SUCCESS")
