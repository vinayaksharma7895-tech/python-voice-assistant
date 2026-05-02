import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv("api.env")

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ai_response(prompt):
    try:
        chat_completion = client.chat.completions.create( messages=[{"role": "user", "content": prompt}],model="llama-3.1-8b-instant")
        return chat_completion.choices[0].message.content
    except Exception as e:
        print("AI ERROR:", e)
        return "Sorry, I cannot respond."