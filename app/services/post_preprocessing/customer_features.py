import os
import pandas as pd
from app.config import DATA_PROCESSED_DIR
from ..common import clean_string, fill_missing
from ..data_loader import load_customers
from app.db.connection import SessionLocal
from app.models.db_models import CustomerFeatures

def preprocess_customers():
	df = load_customers()

	# Pre-processing
	df = clean_string(df, ["nama"])
	df = fill_missing(df, {
		"umur": df["umur"].median(),
		"penghasilan": 0
	})

	# Feature Engineering
	df["penghasilan_per_tahun"] = df["penghasilan"] / df["lama_kerja"].replace(0, 1)
	df["penghasilan_per_bulan"] = df["penghasilan_per_tahun"] / 12

	return df

def save_processed_customers(df: pd.DataFrame, to_db=True, to_csv=False):
	if to_db:
		session = SessionLocal()
		session.query(CustomerFeatures).delete() #kosongkan tabel sebelum insert baru
		for _, row in df.iterrows():
			session.add(CustomerFeatures(
				customer_id = row["id"],
				umur = row["umur"],
				penghasilan = row["penghasilan"],
				lama_kerja = row["lama_kerja"],
				penghasilan_per_tahun = row["penghasilan_per_tahun"],
				penghasilan_per_bulan = row["penghasilan_per_bulan"]
			))
		
		session.commit()
		session.close()

	if to_csv:
		os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)
		df.to_csv(DATA_PROCESSED_DIR + "/customers_processed.csv", index=False)