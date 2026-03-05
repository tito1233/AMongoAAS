from pymongo import MongoClient
import os

def create_mongo_db(db_name: str):
    mongo_host = os.getenv("MONGO_HOST", "localhost")
    uri = f"mongodb://avishai:12345@{mongo_host}:27017/?authSource=admin"
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    db = client[db_name]
    collection = db["avishai"]
    try:
        collection.insert_one({"avishai": "avishai"})
        return 0
    except Exception as e:
        print(f"unabl to connect to MongoDB: {e}")
        return -1