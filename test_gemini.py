
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: API key not found.")
    raise SystemExit(1)

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply with: Gemini API connection successful."
    )

    print("API TEST: PASSED")
    print(response.text)

except Exception as error:
    print("API TEST: FAILED")
    print("Error type:", type(error).__name__)
    print("Status code:", getattr(error, "code", "Unknown"))
