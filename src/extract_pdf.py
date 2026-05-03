import pdfplumber


def extract_text_from_pdf(uploaded_file):
    """
    Extract text page by page from any uploaded PDF file.
    Works with Streamlit uploaded_file objects.
    Returns one combined text string with page markers.
    """

    all_text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page_no, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text(
                x_tolerance=1,
                y_tolerance=3,
                layout=True
            )

            all_text += f"\n\n--- Page {page_no} ---\n"

            if page_text:
                all_text += page_text
            else:
                all_text += "[No extractable text found on this page]"

    return all_text


def extract_pages_from_pdf(uploaded_file):
    """
    Extract text page by page.
    Returns a list of dictionaries:
    [
      {"page_no": 1, "text": "..."},
      {"page_no": 2, "text": "..."}
    ]
    """

    pages = []

    with pdfplumber.open(uploaded_file) as pdf:
        for page_no, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text(
                x_tolerance=1,
                y_tolerance=3,
                layout=True
            )

            pages.append({
                "page_no": page_no,
                "text": page_text if page_text else "[No extractable text found on this page]"
            })

    return pages