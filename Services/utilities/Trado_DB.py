import os
from urllib.parse import quote_plus

import pymongo
from bson import ObjectId
from dotenv import load_dotenv

load_dotenv()


DEFAULT_USER_ID = "641af6d2b9ef3304a16725de"


def create_mongo_connection(user_name=None, password=None, db_name=None):
    """Create a MongoDB connection from explicit values or environment variables."""
    user_name = user_name or os.getenv("TRADO_MONGO_USER")
    password = password or os.getenv("TRADO_MONGO_PASSWORD")
    db_name = db_name or os.getenv("TRADO_MONGO_DB", "trado_qa")

    if not user_name or not password:
        raise RuntimeError(
            "MongoDB credentials are required: set TRADO_MONGO_USER and "
            "TRADO_MONGO_PASSWORD"
        )

    mongo_uri = os.getenv("TRADO_MONGO_URI")
    if mongo_uri:
        client = pymongo.MongoClient(mongo_uri)
    else:
        host = os.getenv("TRADO_MONGO_HOST", "cluster0.qnr3p.mongodb.net")
        client = pymongo.MongoClient(
            f"mongodb+srv://{quote_plus(user_name)}:{quote_plus(password)}"
            f"@{host}/{db_name}"
            "?retryWrites=true&w=majority"
        )
    return client[db_name]


def get_specific_key_value(db, collection_name, document_id, key):
    collection = db[collection_name]
    document = collection.find_one({'_id': ObjectId(document_id)})
    if document:
        value = document.get(key)
        return value
    else:
        return None


def alex_SMS_code():
    db = create_mongo_connection()
    try:
        user_id = os.getenv("TRADO_TEST_USER_ID", DEFAULT_USER_ID)
        code_numbers = get_specific_key_value(db, "users", user_id, "loginCode")
        return str(code_numbers) if code_numbers is not None else None
    finally:
        db.client.close()
