import os, requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("XAI_API_KEY")
print("🔍 Using API key starting with:", key[:10])

headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
data = {
    "model": "grok-2",
    "messages": [{"role": "user", "content": "Hello Grok, respond with one word."}]
}

try:
    response = requests.post("https://api.x.ai/v1/chat/completions", headers=headers, json=data, timeout=30)
    print("✅ Response code:", response.status_code)
    print("🧠 Response:", response.text)
except Exception as e:
    print("❌ Error:", e)
