import streamlit as st
import os
from pathlib import Path

# Load Gemini API key from Streamlit Cloud secrets or local environment.
try:
    if not os.getenv("GEMINI_API_KEY"):
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

# Build FAISS vector store if it does not exist.
if not (
    Path("data/vector_store/index.faiss").exists()
    and Path("data/vector_store/chunks.json").exists()
):
    from app.retriever import build_vector_store
    build_vector_store()

from app.generator import generate_answer

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="RAG Answer Quality Lab",
    page_icon="📚",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F8F6FC;
}

/* Header */
.main-title {
    color: #7041A6 !important;
    font-size: 38px;
    font-weight: 750;
}

.subtitle {
    color: #77718A !important;
    font-size: 17px;
}

/* General text */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] strong,
.stApp [data-testid="stMarkdownContainer"] h1,
.stApp [data-testid="stMarkdownContainer"] h2,
.stApp [data-testid="stMarkdownContainer"] h3 {
    color: #30243D !important;
}

/* Answer container */
.stApp [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D8C9E8 !important;
    border-radius: 12px !important;
}

/* Question input */
.stApp textarea {
    background-color: #FFFFFF !important;
    color: #30243D !important;
    border: 1px solid #D8C9E8 !important;
    border-radius: 10px !important;
    -webkit-text-fill-color: #30243D !important;
}

.stApp textarea::placeholder {
    color: #887D96 !important;
    -webkit-text-fill-color: #887D96 !important;
}

/* Buttons */
.stApp div.stButton > button {
    background-color: #7041A6 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 10px !important;
}

.stApp div.stButton > button p,
.stApp div.stButton > button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stApp div.stButton > button:hover {
    background-color: #583184 !important;
}

/* Section headings */
.answer-heading,
.source-heading {
    color: #7041A6 !important;
    font-size: 23px;
    font-weight: bold;
}

/* Expanders */
.stApp [data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D8C9E8 !important;
    border-radius: 10px !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F0EAF8 !important;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CALLBACKS
# --------------------------------------------------

def select_question(question):
    st.session_state["question_input"] = question


def clear_chat():
    st.session_state.pop("rag_result", None)
    st.session_state["question_input"] = ""


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📚 RAG Answer Quality Lab</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask questions and get answers grounded in your knowledge base.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("About the Project")

    st.write(
        "A Retrieval-Augmented Generation system that retrieves "
        "relevant documents and generates context-grounded answers."
    )

    st.subheader("Technologies")

    st.markdown("""
    - Python
    - Sentence Transformers
    - FAISS
    - Google Gemini
    - Streamlit
    """)

    st.divider()

    st.subheader("Evaluation Results")

    st.metric("Retrieval Hit Rate", "100%")
    st.metric("Answer Faithfulness", "100%")

    st.caption("Evaluated using 30 test questions.")

    st.divider()

    st.caption("RAG Answer Quality Lab | 2026")


# --------------------------------------------------
# SAMPLE QUESTIONS
# --------------------------------------------------

st.subheader("Try a Sample Question")

st.caption("Click any question to add it to the input box.")

col1, col2 = st.columns(2)

with col1:
    st.button(
        "What is cross-validation?",
        use_container_width=True,
        on_click=select_question,
        args=("What is cross-validation in machine learning?",)
    )

    st.button(
        "Explain Python decorators",
        use_container_width=True,
        on_click=select_question,
        args=("What are decorators in Python?",)
    )

with col2:
    st.button(
        "Precision vs Recall",
        use_container_width=True,
        on_click=select_question,
        args=("What is the difference between precision and recall?",)
    )

    st.button(
        "What is FastAPI?",
        use_container_width=True,
        on_click=select_question,
        args=("What is FastAPI and what are its main features?",)
    )


# --------------------------------------------------
# QUESTION INPUT
# --------------------------------------------------

st.subheader("Ask Your Question")

question = st.text_area(
    "Enter your question:",
    height=110,
    placeholder="Type your question here...",
    label_visibility="collapsed",
    key="question_input"
)

col_generate, col_clear = st.columns([3, 1])

with col_generate:

    generate_button = st.button(
        "✨ Generate Answer",
        type="primary",
        use_container_width=True
    )

with col_clear:

    st.button(
        "🗑️ Clear Chat",
        use_container_width=True,
        on_click=clear_chat
    )


# --------------------------------------------------
# GENERATE ANSWER
# --------------------------------------------------

if generate_button:

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        st.session_state.pop("rag_result", None)

        try:

            with st.spinner(
                "Retrieving documents and generating your answer..."
            ):

                result = generate_answer(question.strip())

                st.session_state["rag_result"] = result

        except Exception as error:

            st.error(f"Unable to generate an answer: {error}")


# --------------------------------------------------
# DISPLAY GENERATED ANSWER
# --------------------------------------------------

if "rag_result" in st.session_state:

    result = st.session_state["rag_result"]

    st.divider()

    st.markdown(
        '<div class="answer-heading">💡 Generated Answer</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        st.markdown(result["answer"])

    # --------------------------------------------------
    # RETRIEVED SOURCES
    # --------------------------------------------------

    st.markdown(
        '<div class="source-heading">📖 Retrieved Sources</div>',
        unsafe_allow_html=True
    )

    sources = result.get("sources", [])

    if sources:

        for source in sources:

            with st.expander(
                f'{source["source_id"]} — {source["title"]}'
            ):

                st.write("Category:", source["category"])

                st.write("Chunk ID:", source["chunk_id"])

                st.metric(
                    "Similarity Score",
                    f'{source["similarity_score"]:.4f}'
                )

                if source.get("url"):
                    st.markdown(
                        f'[Open Source Document]({source["url"]})'
                    )

    else:

        st.info("No relevant sources were retrieved.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Powered by Python, FAISS, Sentence Transformers and Google Gemini. "
    "Answers are generated using retrieved documents."
)

