from pymongo import MongoClient

from config import URI


def create_mongo_db(db_name: str):
    client = MongoClient(URI)
    db = client[db_name]
    collection = db["avishai"]
    try:
        collection.insert_one({"avishai": "avishai"})
        return 0
    except Exception as e:
        print(f"unabl to connect to MongoDB: {e}")
        return -1