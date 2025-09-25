import pandas as pd
from app.db.connection import SessionLocal
from app.models.db_models import Customer, CustomerFeatures, Vehicle, VehicleCreditApplication, ApplicationFeatures

def preprocess_application_features():
	session = SessionLocal()

	# Load data dari database
	customers = pd.read_sql(session.query(Customer).statement, session.bind)
	customer_features = pd.read_sql(session.query(CustomerFeatures).statement, session.bind)
	vehicles = pd.read_sql(session.query(Vehicle).statement, session.bind)
	applications = pd.read_sql(session.query(VehicleCreditApplication).statement, session.bind)

	session.close()

	# Join data
	df = applications \
		.merge(customers, left_on="customer_id", right_on="id", suffixes=("", "_customer")) \
		.merge(customer_features, left_on="customer_id", right_on="customer_id", suffixes=("", "_features")) \
		.merge(vehicles, left_on="vehicle_id", right_on="id", suffixes=("", "_vehicle"))
	
	# Feature engineering tambahan
	df["rasio_cicilan_harga"] = df["cicilan_bulanan"] * df["tenor"] / df["harga"]

	# Pilih kolom yang mau disimpan (supaya tabel rapi)
	selected = df[[
		"id", # application_id
		"customer_id",
		"vehicle_id",
		"status_kredit",
		"umur",
		"penghasilan",
		"lama_kerja",
		"penghasilan_per_tahun",
		"penghasilan_per_bulan",
		"harga",
		"tenor",
		"cicilan_bulanan",
		"rasio_cicilan_harga"
	]]

	return selected

def save_application_features(df: pd.DataFrame):
	session = SessionLocal()
	session.query(ApplicationFeatures).delete() # kosongkan tabel

	for _, row in df.iterrows():
		session.add(ApplicationFeatures(
			application_id = row["id"],
			customer_id = row["customer_id"],
			vehicle_id = row["vehicle_id"],
			status_kredit = row["status_kredit"],
			umur = row["umur"],
			penghasilan = row["penghasilan"],
			lama_kerja = row["lama_kerja"],
			penghasilan_per_tahun = row["penghasilan_per_tahun"],
			penghasilan_per_bulan = row["penghasilan_per_bulan"],
			harga = row["harga"],
			tenor = row["tenor"],
			cicilan_bulanan = row["cicilan_bulanan"],
			rasio_cicilan_harga = row["rasio_cicilan_harga"]
		))

	session.commit()
	session.close()
