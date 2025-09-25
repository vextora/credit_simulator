import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def load_data(csv_path: str):
	df = pd.read_csv(csv_path)
	return df

def preprocess_features(df: pd.DataFrame, fit_encoder=True, encoder: OneHotEncoder = None):
	# Pisahkan fitur dan target
	X = df.drop(columns=["status_kredit", "cicilan_bulanan"])
	y_class = df["status_kredit"] # klasifikasi
	y_reg = df["cicilan_bulanan"] # regresi

	# Encode fitur kategorikal
	cat_cols = ["jenis_asuransi", "zona_wilayah"]
	if fit_encoder:
		encoder = OneHotEncoder(sparse=False, handle_unknown="ignore")
		X_cat = encoder.fit_transform(X[cat_cols])
	else:
		X_cat = encoder.transform(X[cat_cols])

	X_encoded = pd.DataFrame(
		X_cat,
		columns=encoder.get_feature_names_out(cat_cols)
	).reset_index(drop=True)

	# Gabungkan dengan numeric features
	X_numeric = X.drop(columns=cat_cols).reset_index(drop=True)
	X_final = pd.concat([X_numeric, X_encoded], axis=1)

	return X_final, y_class, y_reg, encoder