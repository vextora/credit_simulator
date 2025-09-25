import os
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
from app.config import DATABASE_URL

#load_dotenv(dotenv_path=".env.development")

#DB_USER = os.getenv("POSTGRES_USER")
#DB_PSWD = os.getenv("POSTGRES_PASSWORD")
#DB_HOST = os.getenv("POSTGRES_HOST")
#DB_NAME = os.getenv("POSTGRES_DB")
#DB_PORT = os.getenv("POSTGRES_PORT")

#DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PSWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# Validasi koneksi
def check_connection():
	try:
		with engine.connect() as conn:
			conn.execute(text("SELECT 1"))
		print("✅ Koneksi database berhasil")
	except SQLAlchemyError as e:
		print("❌ Gagal konek ke database: ", e)
		raise