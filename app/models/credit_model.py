import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor

CLASSIFIER_PATH = "app/models/classifier.pkl"
REGRESSOR_PATH = "app/models/regressor.pkl"
ENCODER_PATH = "app/models/encoder.pkl"

def train_model(X_train, y_train_class, y_train_reg):
	clf = RandomForestClassifier(n_estimators=100, random_state=42)
	clf.fit(X_train, y_train_class)

	reg = RandomForestRegressor(n_estimators=100, random_state=42)
	reg.fit(X_train, y_train_reg)

	# Save models
	joblib.dump(clf, CLASSIFIER_PATH)
	joblib.dump(reg, REGRESSOR_PATH)