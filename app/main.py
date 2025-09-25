from fastapi import FastAPI
from app.services.migrate import run_migration
from app.services.seed import seed_data
from app.services.post_preprocessing.run_all import run_all_preprocessing
from app.services.post_preprocessing.customer_segments_features import build_customer_segments_features
from app.services.post_preprocessing.customer_churn_features import build_customer_churn_features

app = FastAPI(title="Vehicle Credit ML API")

@app.get("/")
def root():
	return {"message": "Vehicle Credit ML API"}

@app.get("/migrate")
def migrate():
	return run_migration()

@app.get("/seed")
def seed():
	return seed_data()

@app.get("/preprocess")
def preprocess():
	try:
		run_all_preprocessing()
		return {"status": "success", "message": "Pre-processing selesai. File disimpan di data/processed"}
	except Exception as e:
		return {"status": "error", "message": str(e)}
	
@app.get("/preprocess/customer_segments_features")
def preprocess_customer_segments_features():
	try:
		count = build_customer_segments_features()
		return {"status": "success", "rows_inserted": count}
	except Exception as e:
		return {"status": "error", "message": str(e)}
	
@app.get("/preprocess/customer_churn_features")
def preprocess_customer_churn_features():
	try:
		count = build_customer_churn_features()
		return {"status": "success", "rows_inserted": count}
	except Exception as e:
		return {"status": "error", "message": str(e)}