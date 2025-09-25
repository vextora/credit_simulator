import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env.development")

DB_USER = os.getenv("POSTGRES_USER")
DB_PSWD = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST")
DB_NAME = os.getenv("POSTGRES_DB")
DB_PORT = os.getenv("POSTGRES_PORT")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
DATA_PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
ML_MODEL_DIR = os.path.join(BASE_DIR, "models", "ml")

DATABASE_CONFIG = f"postgresql+psycopg2://{DB_USER}:{DB_PSWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
DATABASE_URL = os.getenv("DATABASE_URL", DATABASE_CONFIG)