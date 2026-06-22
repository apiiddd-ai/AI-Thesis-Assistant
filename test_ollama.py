import ollama

print("STEP 1")

client = ollama.Client()

print("STEP 2")

response = client.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": "Halo"
        }
    ]
)

print("STEP 3")

print(response)