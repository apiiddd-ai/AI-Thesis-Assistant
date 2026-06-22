import ollama

def ask_llama(context, question):

    prompt = f"""
    Anda adalah asisten akademik dan reviewer jurnal.

    Context:
    {context}

    Pertanyaan:
    {question}

    Jawab dalam bahasa Indonesia akademik.
    """

    try:

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"""
Llama Error

{str(e)}
"""