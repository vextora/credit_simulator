from app.db.connection import engine, Base
from sqlalchemy.exc import SQLAlchemyError
from app.models import db_models

def run_migration():
	try:
		Base.metadata.create_all(bind=engine)
		return {"status": "success", "message": "Migrasi berhasil"}
	except SQLAlchemyError as e:
		return {"status": "error", "message": str(e)}