from database.redis_db import get_redis_client
import json

def book_interview(name: str, email: str, date: str, time: str, session_id: str) -> str:
    """
    Saves booking info in Redis and returns a confirmation message.
    """
    redis_client = get_redis_client()
    redis_client.hset(f"booking:{session_id}", mapping={
        "name": name,
        "email": email,
        "date": date,
        "time": time
    })
    return f"Thank you {name}! Your interview has been scheduled on {date} at {time}. A confirmation will be sent to {email}."


def get_booking_tool_properties():
    """
    Tool metadata for the LLM to know how to call this booking tool.
    """
    return {
        "type": "function",
        "function": {
            "name": "book_interview",
            "description": "Schedules an interview by saving name, email, date, and time.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Full name of the candidate"},
                    "email": {"type": "string", "description": "Email address of the candidate"},
                    "date": {"type": "string", "description": "Date of interview in YYYY-MM-DD format"},
                    "time": {"type": "string", "description": "Time of interview in HH:MM format"},
                    "session_id": {"type": "string", "description": "Session ID for the user"}
                },
                "required": ["name", "email", "date", "time", "session_id"]
            }
        }
    }