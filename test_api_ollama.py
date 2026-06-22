import requests

print("STEP 1")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Halo"
    },
    timeout=120
)

print("STEP 2")

print(response.status_code)

print(response.text[:500])