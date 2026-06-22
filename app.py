import streamlit as st

from modules.pdf_reader import extract_pdf_text

from modules.rag_engine import (
    split_text,
    store_chunks,
    retrieve_context
)

from modules.gemini_agent import ask_gemini

from modules.recommendation import (
    detect_research_gap,
    calculate_novelty,
    generate_thesis_topics,
    generate_bab1,
    recommend_dataset
)

from modules.multi_pdf import compare_papers

st.set_page_config(
    page_title="AI Thesis Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Thesis Assistant")

with st.sidebar:

    st.header("AI Thesis Assistant")

    st.info(
        """
        Fitur:

         Multi PDF Analysis

         Research Gap

         Novelty Score

         Thesis Recommendation

         BAB 1 Generator

         Dataset Recommendation

         RAG Chat
        """
    )

uploaded_files = st.file_uploader(
    "Upload Jurnal PDF",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    combined_text = ""

    for file in uploaded_files:

        pdf_text = extract_pdf_text(file)

        combined_text += (
            "\n\n===== DOKUMEN BARU =====\n\n"
            + pdf_text
        )

    text = combined_text

    chunks = split_text(text)

    store_chunks(chunks)

    st.success("PDF berhasil diproses")

    # DASHBOARD
    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Jumlah PDF",
            len(uploaded_files)
        )

    with metric2:
        st.metric(
            "Jumlah Chunk",
            len(chunks)
        )

    with metric3:
        st.metric(
            "Karakter Dokumen",
            len(text)
        )

    st.divider()

    st.subheader("📄 Preview Dokumen")

    st.text_area(
        "Isi Dokumen",
        text[:3000],
        height=300
    )

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📚 Analisis",
            "🎓 Skripsi",
            "📈 Multi PDF",
            "💬 Chat"
        ]
    )

    # TAB ANALISIS
    with tab1:

        if st.button("Research Gap"):

            with st.spinner(
                "Menganalisis research gap..."
            ):

                result = detect_research_gap(
                    text[:10000]
                )

            st.write(result)

        if st.button("Novelty Score"):

            with st.spinner(
                "Menghitung novelty..."
            ):

                result = calculate_novelty(
                    text[:10000]
                )

            st.write(result)

    # TAB SKRIPSI
    with tab2:

        if st.button("Judul Skripsi"):

            with st.spinner(
                "Membuat rekomendasi..."
            ):

                result = generate_thesis_topics(
                    text[:10000]
                )

            st.write(result)

        if st.button("Generate BAB 1"):

            with st.spinner(
                "Membuat BAB 1..."
            ):

                result = generate_bab1(
                    text[:10000]
                )

            st.write(result)

        if st.button("Dataset Recommendation"):

            with st.spinner(
                "Mencari dataset..."
            ):

                result = recommend_dataset(
                    text[:10000]
                )

            st.write(result)

    # TAB MULTI PDF
    with tab3:

        if st.button("Multi PDF Analysis"):

            with st.spinner(
                "Membandingkan jurnal..."
            ):

                result = compare_papers(
                    text[:15000]
                )

            st.write(result)

    # TAB CHAT
    with tab4:

        question = st.text_input(
            "Masukkan pertanyaan"
        )

        if question:

            with st.spinner(
                "Mencari context..."
            ):

                context = retrieve_context(
                    question
                )

            with st.spinner(
                "Gemini sedang berpikir..."
            ):

                answer = ask_gemini(
                    context,
                    question
                )

            st.subheader(
                "Jawaban AI"
            )

            st.write(answer)

            with st.expander(
                "Lihat Context"
            ):
                st.write(context)