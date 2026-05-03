import requests
from config import MESHAPI_API_KEY, MESHAPI_BASE_URL, EMBEDDING_MODEL

def get_embedding(text):
    response = requests.post(
        f"{MESHAPI_BASE_URL}/embeddings",
        headers={
            "Authorization": f"Bearer {MESHAPI_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": EMBEDDING_MODEL,
            "input": text,
        },
        timeout=60,
    )

    response.raise_for_status()
    return response.json()["data"][0]["embedding"]