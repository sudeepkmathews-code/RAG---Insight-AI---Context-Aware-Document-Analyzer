import requests
from config import MESHAPI_API_KEY, MESHAPI_BASE_URL, CHAT_MODEL


def ask_meshapi(question, context):
    prompt = f"""
You are an intelligent document assistant.

If the document is a technical paper, explain concepts clearly

If the document is a backup report, then:

Use ONLY the context below.
If the user asks about a server, identify:
- all pages where the server appears
- backup job name if visible
- status for each occurrence
- start time
- end time
- performance rate
- whether there are Success, Warning, or Error entries

Do not answer from only one occurrence if multiple rows are present.

If the answer is not in the context, say so clearly.

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        f"{MESHAPI_BASE_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {MESHAPI_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": CHAT_MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2,
        },
        timeout=60,
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]