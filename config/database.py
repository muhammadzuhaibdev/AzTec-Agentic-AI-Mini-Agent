import os
from dotenv import load_dotenv
load_dotenv()
from pymongo import MongoClient
from pymongo.errors import PyMongoError

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")


mongo_client = MongoClient(MONGODB_URI)
database = mongo_client[DB_NAME]
students_collection = database[COLLECTION_NAME]


def connect_database() -> bool:
    """Check MongoDB connection and create a unique email index."""
    try:
        mongo_client.admin.command("ping")
        students_collection.create_index("email", unique=True)
        print("MongoDB connected successfully!")
        return True
    except PyMongoError as error:
        print(f"MongoDB connection failed: {error}")
        return False


def close_database() -> None:
    """Close the MongoDB client."""
    mongo_client.close()