from motor.motor_asyncio import AsyncIOMotorClient

# Agar aapke laptop mein MongoDB Compass installed hai toh ye URL kaam karega
MONGO_DETAILS = "mongodb://localhost:27017"

client = AsyncIOMotorClient(MONGO_DETAILS)

# Database ka naam 'ai_multimedia_db' rakhte hain
database = client.ai_multimedia_db

# Files ki details aur Chat ki history ke liye collections (Tables)
files_collection = database.get_collection("files_data")
chat_collection = database.get_collection("chat_history")

print("MongoDB connection setup successfully!")