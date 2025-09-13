from motor.motor_asyncio import AsyncIOMotorClient
import os

# connection string (default to localhost MongoDB)
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")

# create client
client = AsyncIOMotorClient(MONGO_URL)

# use the assessment_db database
db = client["assessment_db"]

# employees collection
employees_col = db["employees"]

