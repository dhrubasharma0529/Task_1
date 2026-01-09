
# from openai import OpenAI
from google import genai 
from dotenv import load_dotenv
load_dotenv()
import os

google_client = genai.Client(api_key = os.getenv("GEMINI_API"))
# oc = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embedded_text (text):
    response = google_client.models.embed_content(
        model = "gemini-embedding-001",
        contents = text,
        config={
            "output_dimensionality" : 768
        }
    )

    vector = response.embeddings[0].values
    return vector
