import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = "Say hello!"
    response = model.generate_content([prompt])
    print("Gemini API response:", response.text)
except Exception as e:
    print("Error calling Gemini API:", e)
