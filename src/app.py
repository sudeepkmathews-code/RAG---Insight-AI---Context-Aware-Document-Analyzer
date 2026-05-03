import re
import streamlit as st

from extract_pdf import extract_pages_from_pdf
from retriever import retrieve
from llm import ask_meshapi


st.set_page_config(page_title="InsightDoc AI", layout="wide")

st.title("InsightDoc AI")
st.caption("Intelligent Document Analyzer powered by MeshAPI")

st.markdown(
    "Upload any PDF and ask questions. "
    "Works for reports, logs, research papers, backup reports, and more."
)
uploaded_file = st.file_uploader("Upload your document (PDF)", type=["pdf"])

if uploaded_file is None:
    st.info("Please upload a PDF to begin.")
    st.stop()


# ---------------- PDF extraction ----------------
pages = extract_pages_from_pdf(uploaded_file)

chunks = [
    f"--- Page {page['page_no']} ---\n{page['text']}"
    for page in pages
]

st.write(f"Document sections indexed: {len(chunks)}")


# ---------------- Helpers ----------------
def normalize_text(text):
    return re.sub(r"[^a-zA-Z0-9]", "", str(text)).lower()


def extract_search_terms(query):
    """
    Extract likely server/job names from the user's query.
    Examples:
    - RMGPTAPPLS001
    - NPRD_CCK_RSS-DELL-DS01_PII
    - CCKWINVEMP001.RESOURCE.CORP.ROOT
    """
    raw_words = query.replace(",", " ").replace("?", " ").split()
    candidates = []

    for word in raw_words:
        cleaned = re.sub(r"[^a-zA-Z0-9_\-.]", "", word)

        normalized = normalize_text(cleaned)

        # likely server/job identifiers: long enough and contains digit
        if len(normalized) >= 8 and any(ch.isdigit() for ch in normalized):
            candidates.append(cleaned)

    return list(dict.fromkeys(candidates))


def find_all_matches(search_term, chunks):
    matches = []
    normalized_term = normalize_text(search_term)

    for chunk in chunks:
        if normalized_term in normalize_text(chunk):
            matches.append(chunk)

    return matches


# ---------------- User query ----------------
query = st.text_input("Ask a question about your document")

if query:
    search_terms = extract_search_terms(query)

    # ---------------- Exact full-report search first ----------------
    if search_terms:
        all_matches = []

        for term in search_terms:
            matches = find_all_matches(term, chunks)

            for match in matches:
                all_matches.append((term, match))

        if all_matches:
            st.subheader("Server / Job Found Across Report")
            st.write(f"Search term(s): `{', '.join(search_terms)}`")
            st.write(f"Total matching page/chunk(s): {len(all_matches)}")

            context = "\n\n".join([match for _, match in all_matches])

            with st.spinner("Summarizing all matching pages using MeshAPI..."):
                try:
                    answer = ask_meshapi(query, context)
                except Exception as e:
                    st.error(f"MeshAPI Error: {e}")
                    st.stop()

            st.subheader("Summary")
            st.write(answer)

            with st.expander("View Supporting Document Sections"):
                for i, (term, match) in enumerate(all_matches, start=1):
                    st.markdown(f"### Match {i} for `{term}`")
                    st.write(match)

            st.stop()

    # ---------------- Fallback RAG search ----------------
    results = retrieve(query, chunks, top_k=5)
    context = "\n\n".join([chunk for _, chunk in results])

    with st.spinner("Generating answer using MeshAPI..."):
        try:
            answer = ask_meshapi(query, context)
        except Exception as e:
            st.error(f"MeshAPI Error: {e}")
            st.stop()

    st.subheader("AI Answer")
    st.write(answer)

    with st.expander("View Retrieved Source Chunks"):
        for i, (score, chunk) in enumerate(results, start=1):
            st.markdown(f"### Source {i} — Similarity Score: `{score:.4f}`")
            st.write(chunk)