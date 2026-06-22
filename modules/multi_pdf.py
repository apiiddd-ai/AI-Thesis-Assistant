from modules.gemini_agent import ask_gemini

def compare_papers(context):

    question = """
    Bandingkan seluruh jurnal berikut.

    Berikan:

    1. Kesamaan penelitian
    2. Perbedaan penelitian
    3. Research Gap yang ditemukan
    4. Peluang penelitian baru

    Gunakan format yang rapi.
    """

    return ask_gemini(
        context,
        question
    )