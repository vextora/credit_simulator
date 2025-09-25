import os
import pandas as pd
from sqlalchemy import delete, text
from sqlalchemy.orm import Session
from app.db.connection import SessionLocal
from app.models.db_models import Customer, Vehicle, InsuranceType, VehicleCreditApplication, MLPrediction

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")

def seed_data():
	with SessionLocal() as session:
		try:
			session.execute(text("TRUNCATE ml_predictions, vehicle_credit_applications, vehicles, insurance_types, customers RESTART IDENTITY CASCADE"))

			customers_df = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
			session.bulk_insert_mappings(Customer, customers_df.to_dict(orient="records"))

			vehicles_df = pd.read_csv(os.path.join(DATA_DIR, "vehicles.csv"))
			session.bulk_insert_mappings(Vehicle, vehicles_df.to_dict(orient="records"))

			insurance_df = pd.read_csv(os.path.join(DATA_DIR, "insurance_types.csv"))
			session.bulk_insert_mappings(InsuranceType, insurance_df.to_dict(orient="records"))

			apps_df = pd.read_csv(os.path.join(DATA_DIR, "vehicle_credit_applications.csv"))
			session.bulk_insert_mappings(VehicleCreditApplication, apps_df.to_dict(orient="records"))

			ml_df = pd.read_csv(os.path.join(DATA_DIR, "ml_predictions.csv"))
			session.bulk_insert_mappings(MLPrediction, ml_df.to_dict(orient="records"))

			session.commit()
			session.close()
			return {
				"status": "success",
				"message": "Seeding selesai",
				"counts": {
					"customers": len(customers_df),
					"vehicles": len(vehicles_df),
					"insurance_types": len(insurance_df),
					"applications": len(apps_df),
					"ml_predictions": len(ml_df),
				}
			}
		except Exception as e:
			session.rollback()
			return {"status": "error", "message": str(e)}