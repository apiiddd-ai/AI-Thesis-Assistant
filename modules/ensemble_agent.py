from modules.gemini_agent import ask_gemini
from modules.llama_agent import ask_llama

def ask_ensemble(context, question):

    try:

        gemini_answer = ask_gemini(
            context,
            question
        )

    except Exception:

        gemini_answer = "Gemini tidak tersedia atau quota habis."

    try:

        llama_answer = ask_llama(
            context,
            question
        )

    except Exception:

        llama_answer = "Llama 3 tidak tersedia."

    return f"""
========================
HASIL GEMINI
========================

{gemini_answer}

========================
HASIL LLAMA 3
========================

{llama_answer}
"""