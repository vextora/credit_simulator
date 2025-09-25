from .customer_features import preprocess_customers, save_processed_customers
from .application_features import preprocess_application_features, save_application_features

def run_all_preprocessing():
	# Customer
	customers = preprocess_customers()
	save_processed_customers(customers, to_db=True, to_csv=False)

	# Applications
	applications = preprocess_application_features()
	save_application_features(applications)

	print("Semua preprocessing selesai")