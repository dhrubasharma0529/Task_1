import json
from groq import Groq
from services.booking_interview import get_booking_tool_properties, book_interview
from services.memory_chat import get_chat_history, save_chat_history
from dotenv import load_dotenv
import os

load_dotenv()

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run_agent(user_text: str, session_id: str, booking_details=None):
    """
    Universal agent for both RAG queries and booking interviews.
    Detects booking intent automatically and routes to the correct tool.
    
    booking_details: dict like {"name": ..., "email": ..., "date": ..., "time": ...}
    """

    # finding the booking intent
    intent_prompt = f"Does the user want to book an interview? Answer yes or no.\nUser: {user_text}"
    intent_response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": intent_prompt}]
    )
    intent = intent_response.choices[0].message.content.lower()

    
    history = get_chat_history(session_id)
    system_context = {
        "role": "system",
        "content": "You are a helpful AI assistant. You can answer questions using RAG and book interviews using a tool."
    }
    user_context = {
        "role": "user",
        "content": user_text
    }
    messages = [system_context] + history + [user_context]

    # tools to be called if the match is found.
    tools = [get_booking_tool_properties()]
    available_functions = {
        "book_interview": book_interview
    }

   
    llm_response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        tools=tools,
        tool_choice="auto",
        max_completion_tokens=2000
    )

    llm_answer = llm_response.choices[0].message
    tools_calls = llm_answer.tool_calls

    # finding the mathcing tools and right intent.
    if booking_details and "yes" in intent:
        
        tool_response = book_interview(**booking_details)

        # Append tool response to history
        tool_context = {
            "role": "tool",
            "name": "book_interview",
            "content": tool_response
        }
        messages.append(tool_context)

        # Call LLM again to generate final response
        llm_response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_completion_tokens=2000
        )
        llm_answer_content = llm_response.choices[0].message.content

        # Save history
        history.append(user_context)
        history.append(tool_context)
        history.append({"role": "assistant", "content": llm_answer_content})
        save_chat_history(session_id, history)

        return llm_answer_content

    
    if tools_calls:
        for tool_call in tools_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)

            tool_response = available_functions[function_name](**function_args)

            tool_context = {
                "tool_call_id": tool_call.id,
                "role": "tool",
                "name": function_name,
                "content": tool_response
            }
            messages.append(tool_context)

            llm_response = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                max_completion_tokens=2000
            )
            llm_answer_content = llm_response.choices[0].message.content

            history.append(user_context)
            history.append(tool_context)
            history.append({"role": "assistant", "content": llm_answer_content})
            save_chat_history(session_id, history)

            return llm_answer_content

   
    llm_answer_content = llm_answer.content
    history.append(user_context)
    history.append({"role": "assistant", "content": llm_answer_content})
    save_chat_history(session_id, history)

    return llm_answer_content
