import os
import requests
import json
from memory import memory, save_memory
from dotenv import load_dotenv

load_dotenv("api.env")

HF_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
HF_MODEL = "EleutherAI/gpt-neo-1.3B"

if not HF_TOKEN:
    raise RuntimeError("HUGGINGFACE_TOKEN not set")

def ai_response(prompt):
    context_text = ""
    if 'name' in memory:
        context_text += f"The user's name is {memory['name']}\n"
    for c in memory['conversation']:
        context_text += f"{c['role']}: {c['text']}\n"
    full_prompt = context_text + f"User: {prompt}\nAssistant:"

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": full_prompt}

    try:
        response = requests.post(
            f"https://api-inference.huggingface.co/models/{HF_MODEL}",
            headers=headers, json=payload
        )
        data = response.json()
        reply = data[0]['generated_text'].strip()

        memory['conversation'].append({"role": "user", "text": prompt})
        memory['conversation'].append({"role": "assistant", "text": reply})
        save_memory()
        return reply
    except:
        return "Sorry, I cannot respond."
