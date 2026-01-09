from database.redis_db import get_redis_client
import json
from typing import List, Dict

redis_client = get_redis_client()

def get_chat_history(session_id: str) -> List[Dict[str, str]]:
    if not redis_client:
        return []

    data = redis_client.get(session_id)
    return json.loads(data) if data else []

def save_chat_history(session_id: str, history: List[Dict[str, str]]) -> None:
    if not redis_client:
        return

    redis_client.set(
        session_id,
        json.dumps(history),
        ex=3600  
    )

