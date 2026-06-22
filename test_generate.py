import requests

print("STEP 1")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Apa itu research gap?",
        "stream": False
    },
    timeout=300
)

print("STEP 2")

data = response.json()

print(data["response"])