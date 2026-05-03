🚀 InsightDoc AI — Context-Aware Document Analyzer

InsightDoc AI is a Retrieval-Augmented Generation (RAG) powered application that allows users to upload PDF documents and ask natural language questions, with answers grounded in the document content.


📌 Problem Statement:

Organizations deal with large volumes of documents such as reports, logs, and technical papers. Extracting meaningful insights manually is time-consuming and error-prone.

In real-world scenarios where you handle critical information such as,

* Research Documents
* Financial Reports
* Server-level backup status Reports

is scattered across multiple pages. Traditional search is inefficient, and standard AI models may hallucinate without context.

👉 This project solves that by combining exact search + RAG-based AI reasoning.

🏗️ Architecture (RAG Pipeline Flow)
User Query
   ↓
PDF Upload (Streamlit UI)
   ↓
PDF Extraction (pdfplumber)
   ↓
Page-based Chunking
   ↓
Exact Match Search (for Terminologies/server/job names)
   ↓
IF match found → Aggregate all occurrences
   ↓
ELSE → TF-IDF Retrieval (Top K chunks)
   ↓
Context sent to MeshAPI (LLM)
   ↓
Answer Generation
   ↓
Display Answer + Source Sections


⚙️ Tech Stack
* Frontend/UI: Streamlit
* PDF Processing: pdfplumber
* Retrieval: TF-IDF (scikit-learn)
* LLM Integration: MeshAPI (OpenAI-compatible API)
* Language: Python 3.12
* Environment: Virtual Environment (.venv)

🛠️ Setup & Installation:

1. Clone the repository
git clone <your-repo-link>
cd pdfreader

2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Configure environment variables
Create a .env file:
MESHAPI_API_KEY=your_api_key_here
MESHAPI_BASE_URL=https://api.meshapi.ai/v1
CHAT_MODEL=openai/gpt-4o-mini

▶️ How to Run Locally
streamlit run src/app.py

Then it opens:
http://localhost:8501

💡 Features

* Upload any PDF document
* Ask natural language questions
* Exact match search for structured data (e.g., server names, job IDs)
* Handles multi-page occurrences of same entity
* RAG-based contextual answering
* Displays supporting document sections for transparency
* Works for:
    * Backup reports
    * Research papers
    * Audit/financial reports
    * Logs and structured documents

🎥 Demo Video

👉 (Add your demo video link here)

👥 Team Members

* Sudeep Koshy Mathews (Team Leader)

⚠️ Limitations

* Table-heavy PDFs may have imperfect text extraction
* TF-IDF retrieval may miss semantically similar content
* Performance depends on PDF formatting quality
* No persistent storage (session-based processing)
* Large PDFs may increase processing time

🚀 Future Scope

* Use embedding-based retrieval instead of TF-IDF
* Add vector database (e.g., FAISS / Qdrant)
* Table-aware extraction for structured reports
* Highlight answers inside PDF
* Chat-style conversational UI
* Multi-document comparison
* Auto-detect document type (report vs research paper)
* Export summarized insights

🏁 Final Notes

InsightDoc AI demonstrates how combining:

* Exact search (precision)
* RAG (context awareness)
* LLM (reasoning)

can solve real-world document intelligence problems effectively.