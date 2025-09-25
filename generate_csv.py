import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from faker import Faker
import os
import random

# Buat folder data kalau belum ada
os.makedirs("app/data", exist_ok=True)

fake = Faker()

# -----------------------
# 1. Customers (200)
# -----------------------
n_customers = 200
customers = pd.DataFrame({
    "id": range(1, n_customers+1),
    "nama": [fake.name() for _ in range(n_customers)],
    "umur": np.random.randint(20, 60, n_customers),
    "penghasilan": np.random.randint(5000000, 25000000, n_customers),
    "lama_kerja": np.random.randint(1, 30, n_customers)
})
customers.to_csv("app/data/customers.csv", index=False)

# -----------------------
# 2. Vehicles (100)
# -----------------------
brands = ["Toyota", "Honda", "Suzuki", "Yamaha", "Kawasaki", "Ford", "BMW"]
models_motor = ["Vario", "NMAX", "CBR", "RX King", "Beat", "Vixion"]
models_mobil = ["Avanza", "Jazz", "Civic", "Fortuner", "X5", "Mustang"]

n_vehicles = 100
vehicles = []
for i in range(1, 101):
	vehicle_type = random.choice(["Motor", "Mobil"])
	if vehicle_type == "Motor":
		name = f"{random.choice(brands)} {random.choice(models_motor)}"
	else:
		name = f"{random.choice(brands)} {random.choice(models_mobil)}"
	price = np.random.randint(50000000, 250000000)
	vehicles.append((i, name, price, vehicle_type))

vehicles_df = pd.DataFrame(vehicles, columns=["id", "nama", "harga", "type"])
vehicles_df.to_csv("app/data/vehicles.csv", index=False)

# -----------------------
# 3. Insurance Types (3)
# -----------------------
insurance_types = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Comprehensive", "TLO", "All Risk"]
})
insurance_types.to_csv("app/data/insurance_types.csv", index=False)

# -----------------------
# 4. Vehicle Credit Applications (300)
# -----------------------
n_applications = 300
applications = pd.DataFrame({
    "id": range(1, n_applications+1),
    "customer_id": np.random.randint(1, n_customers+1, n_applications),
    "vehicle_id": np.random.randint(1, n_vehicles+1, n_applications),
    "insurance_id": np.random.randint(1, 4, n_applications),
    "uang_muka": np.random.randint(5000000, 80000000, n_applications),
    "cicilan_bulanan": np.random.randint(1000000, 10000000, n_applications),
    "status_kredit": np.random.choice(["Lancar", "Macet"], n_applications, p=[0.8,0.2]),
    "application_date": [datetime.now().date() - timedelta(days=np.random.randint(0,60)) for _ in range(n_applications)]
})
applications.to_csv("app/data/vehicle_credit_applications.csv", index=False)

# -----------------------
# 5. ML Predictions (300)
# -----------------------
ml_predictions = pd.DataFrame({
    "id": range(1, n_applications+1),
    "application_id": applications["id"],
    "prediction_date": [datetime.now().date() for _ in range(n_applications)],
    "predicted_status": np.random.choice(["Lancar", "Macet"], n_applications, p=[0.8,0.2]),
    "predicted_cicilan": (applications["cicilan_bulanan"] * np.random.uniform(0.85, 1.15, n_applications)).round(0),
    "model_version": ["v1"]*n_applications
})
ml_predictions.to_csv("app/data/ml_predictions.csv", index=False)

print("Semua CSV versi besar berhasil dibuat di folder app/data/")