import pandas as pd
from app.db.connection import SessionLocal
from app.models.db_models import CustomerSegmentsFeatures

def build_customer_segments_features():
	session = SessionLocal()

	try:
		# Ambil data dari DB
		query = """
			SELECT
				cs.id AS customer_id,
				COUNT(vca.id) AS total_applications,
				AVG(af.tenor) AS avg_tenor,
				AVG(af.cicilan_bulanan) AS avg_cicilan,
				AVG(af.rasio_cicilan_harga) AS avg_rasio_cicilan_harga,
				AVG(af.penghasilan_per_bulan) AS penghasilan_per_bulan,
				AVG(af.penghasilan_per_tahun) AS penghasilan_per_tahun,
				AVG(v.harga) AS rata_harga_kendaraan
			FROM customers cs
			LEFT JOIN vehicle_credit_applications vca ON cs.id = vca.customer_id
			LEFT JOIN vehicles v ON vca.vehicle_id = v.id
			LEFT JOIN application_features af ON vca.id = af.application_id
			GROUP BY cs.id;
		"""

		df = pd.read_sql(query, con=session.bind)
		session.query(CustomerSegmentsFeatures).delete()

		# Insert hasil aggregasi
		session.bulk_insert_mappings(CustomerSegmentsFeatures, df.to_dict(orient="records"))
		session.commit()

		return len(df)
	finally:
		session.close()