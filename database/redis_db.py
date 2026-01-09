# database/redis_client.py
import redis
import os
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

def get_redis_client() -> Optional[redis.Redis]:
    """
    Returns a Redis client connected to the Redis Cloud instance.
    Returns None if connection fails.
    """
    REDIS_HOST = os.getenv("REDIS_HOST")
    REDIS_PORT = int(os.getenv("REDIS_PORT"))
    REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

    try:
        client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            password=REDIS_PASSWORD,
            decode_responses=True
        )
        # Test the connection
        client.ping()
        print("Connected to Redis!")
        return client
    except redis.ConnectionError:
        print("Failed to connect to Redis")
        return None
