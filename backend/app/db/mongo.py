from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase
from app.core.config import settings


class MongoManager:
    client: AsyncMongoClient | None = None
    db: AsyncDatabase | None = None
    last_error: str | None = None


mongo = MongoManager()


async def connect_to_mongo() -> None:
    if "<db_password>" in settings.MONGODB_URI or "<cluster>" in settings.MONGODB_URI:
        mongo.last_error = "Placeholder MONGODB_URI detected in backend/.env. Replace it with your Atlas URI."
        print(f"[WARNING] {mongo.last_error}")
        return

    try:
        mongo.client = AsyncMongoClient(settings.MONGODB_URI, serverSelectionTimeoutMS=5000)
        mongo.db = mongo.client[settings.MONGODB_DB_NAME]
        await mongo.client.admin.command("ping")
        mongo.last_error = None
        print("[OK] Connected to MongoDB Atlas!")
    except Exception as exc:
        mongo.last_error = str(exc)
        print(f"[ERROR] MongoDB connection failed: {mongo.last_error}")


async def close_mongo_connection() -> None:
    if mongo.client is not None:
        await mongo.client.close()
        mongo.client = None
        mongo.db = None


def get_db() -> AsyncDatabase:
    if mongo.db is None:
        raise RuntimeError(
            mongo.last_error or "Database is not connected. Check backend/.env MONGODB_URI."
        )
    return mongo.db