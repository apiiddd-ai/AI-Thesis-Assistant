from modules.gemini_agent import ask_gemini


def detect_research_gap(context):

    question = """
    Analisis jurnal berikut.

    Berikan:

    1. Research Gap
    2. Keterbatasan Penelitian
    3. Peluang Penelitian Lanjutan

    Jawab dalam poin-poin.
    """

    return ask_gemini(context, question)


def calculate_novelty(context):

    question = """
    Analisis jurnal berikut.

    Berikan:

    1. Novelty Score (0-100)
    2. Kategori:
       - Rendah
       - Sedang
       - Tinggi
    3. Alasan Penilaian

    Format rapi.
    """

    return ask_gemini(context, question)


def generate_thesis_topics(context):

    question = """
    Berdasarkan jurnal berikut.

    Buat:

    1. 5 Judul Skripsi
    2. Metode yang Disarankan
    3. Alasan Pemilihan Topik

    Gunakan bahasa akademik.
    """

    return ask_gemini(context, question)


def generate_bab1(context):

    question = """
    Berdasarkan jurnal berikut.

    Buat draft BAB I:

    1. Latar Belakang
    2. Rumusan Masalah
    3. Tujuan Penelitian
    4. Manfaat Penelitian

    Gunakan bahasa akademik Indonesia.
    """

    return ask_gemini(context, question)


def recommend_dataset(context):

    question = """
    Berdasarkan jurnal berikut.

    Rekomendasikan dataset yang cocok.

    Sertakan:
    - Nama dataset
    - Alasan penggunaan
    - Sumber dataset
    """

    return ask_gemini(context, question)