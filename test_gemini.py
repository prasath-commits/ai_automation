import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).resolve().parent / "configs" / ".env")
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Give me a 3-bullet checklist for connecting an AI agent safely to an Obsidian Markdown vault.",
)
print(response.text)