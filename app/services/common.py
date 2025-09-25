import pandas as pd

def clean_string(df: pd.DataFrame, cols: list):
	for col in cols:
		df[col] = df[col].astype(str).str.strip().str.lower()
	return df

def fill_missing(df: pd.DataFrame, col_fill_map: dict):
	for col, value in col_fill_map.items():
		df[col] = df[col].fillna(value)
	return df

def one_hot_encode(df: pd.DataFrame, cols: list):
	return pd.get_dummies(df, columns=cols, drop_first=True)