import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

print("MODEL AKTIF:", model.model_name)

def ask_gemini(context, question):

    prompt = f"""
    Anda adalah asisten akademik dan reviewer jurnal.

    Gunakan context berikut untuk menjawab pertanyaan.

    Context:
    {context}

    Pertanyaan:
    {question}

    Jawab dengan bahasa Indonesia yang jelas,
    ringkas, dan akademis.
    """

    try:

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception as e:

        return f"""
Gemini API Error

{str(e)}

Kemungkinan:
1. Kuota Gemini habis
2. API Key tidak valid
3. Koneksi internet bermasalah

Silakan coba lagi nanti.
"""