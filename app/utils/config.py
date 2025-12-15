from dotenv import load_dotenv
from dotenv import load_dotenv
import os
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm_model = os.getenv("llm_model")
UPLOAD_DIR = "app/storage/files"
VECTOR_DIR = "app/storage/vectors"
