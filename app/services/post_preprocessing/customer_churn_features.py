import pandas as pd
from sqlalchemy.sql import text
from app.db.connection import SessionLocal
from app.models.db_models import CustomerChurnFeatures
from datetime import date

def build_customer_churn_features():
	session = SessionLocal()
	try:
		query = text("""
			SELECT
			   cs.id AS customer_id,
			   COUNT(vca.id) AS total_applications,
			   SUM(CASE WHEN vca.status_kredit = 'Lancar' THEN 1 ELSE 0 END) AS total_lancar,
			   SUM(CASE WHEN vca.status_kredit = 'Macet' THEN 1 ELSE 0 END) AS total_macet,
			   AVG(vca.cicilan_bulanan) AS avg_cicilan,
			   AVG(vca.tenor) AS avg_tenor,
			   DATE_PART('day', NOW() - MAX(vca.application_date)) AS last_application_days_ago
			FROM customers cs
			LEFT JOIN vehicle_credit_applications vca ON cs.id = vca.customer_id
			GROUP BY cs.id;
		""")

		df = pd.read_sql(query, con=session.bind)

		# Hapus isi lama
		session.query(CustomerChurnFeatures).delete()

		# Masukkan hasil baru
		session.bulk_insert_mappings(CustomerChurnFeatures, df.to_dict(orient="records"))
		session.commit()

		return len(df)
	finally:
		session.close()