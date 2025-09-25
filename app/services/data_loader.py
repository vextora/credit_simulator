import os
import pandas as pd
from app.config import DATA_RAW_DIR

def load_customers():
	return pd.read_csv(os.path.join(DATA_RAW_DIR, "customers.csv"))

def load_vehicles():
	return pd.read_csv(os.path.join(DATA_RAW_DIR, "vehicles.csv"))

def load_insurance_types():
	return pd.read_csv(os.path.join(DATA_RAW_DIR, "insurance_types.csv"))

def load_vehicle_credit_applications():
	return pd.read_csv(os.path.join(DATA_RAW_DIR, "vehicle_credit_applications.csv"))