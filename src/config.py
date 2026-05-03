import os
from dotenv import load_dotenv

load_dotenv()

MESHAPI_API_KEY = os.getenv("MESHAPI_API_KEY")
MESHAPI_BASE_URL = os.getenv("MESHAPI_BASE_URL")

CHAT_MODEL = os.getenv("CHAT_MODEL")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")