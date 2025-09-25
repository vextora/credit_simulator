from sqlalchemy import Column, Integer, String, BigInteger, Date, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.connection import Base

class Customer(Base):
	__tablename__ = "customers"

	id = Column(Integer, primary_key=True, index=True)
	nama = Column(String, nullable=False)
	umur = Column(Integer)
	penghasilan = Column(BigInteger)
	lama_kerja = Column(Integer)
	applications = relationship("VehicleCreditApplication", back_populates="customer")

class Vehicle(Base):
	__tablename__ = "vehicles"

	id = Column(Integer, primary_key=True, index=True)
	nama = Column(String, nullable=False)
	harga = Column(BigInteger)
	type = Column(String)
	applications = relationship("VehicleCreditApplication", back_populates="vehicle")

class InsuranceType(Base):
	__tablename__ = "insurance_types"

	id = Column(Integer, primary_key=True, index=True)
	name = Column(String, nullable=False)
	applications = relationship("VehicleCreditApplication", back_populates="insurance")

class VehicleCreditApplication(Base):
	__tablename__ = "vehicle_credit_applications"

	id = Column(Integer, primary_key=True, index=True)
	customer_id = Column(Integer, ForeignKey("customers.id"))
	vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
	insurance_id = Column(Integer, ForeignKey("insurance_types.id"))
	uang_muka = Column(BigInteger)
	cicilan_bulanan = Column(BigInteger)
	status_kredit = Column(String)
	tenor = Column(Integer)
	application_date = Column(Date)

	customer = relationship("Customer", back_populates="applications")
	vehicle = relationship("Vehicle", back_populates="applications")
	insurance = relationship("InsuranceType", back_populates="applications")
	predictions = relationship("MLPrediction", back_populates="applications")

class MLPrediction(Base):
	__tablename__ = "ml_predictions"

	id = Column(Integer, primary_key=True, index=True)
	application_id = Column(Integer, ForeignKey("vehicle_credit_applications.id"))
	prediction_date = Column(Date)
	predicted_status = Column(String)
	predicted_cicilan = Column(BigInteger)
	model_version = Column(String)

	applications = relationship("VehicleCreditApplication", back_populates="predictions")

class CustomerFeatures(Base):
	__tablename__ = "customer_features"

	id = Column(Integer, primary_key=True, index=True)
	customer_id = Column(Integer, index=True, nullable=False)
	umur = Column(Integer, nullable=True)
	penghasilan = Column(Float, nullable=True)
	lama_kerja = Column(Integer, nullable=True)
	penghasilan_per_tahun = Column(Float, nullable=True)
	penghasilan_per_bulan = Column(Float, nullable=True)

class ApplicationFeatures(Base):
	__tablename__ = "application_features"

	id = Column(Integer, primary_key=True, autoincrement=True)
	application_id = Column(Integer)
	customer_id = Column(Integer, ForeignKey("customers.id"))
	vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
	status_kredit = Column(String)
	umur = Column(Float)
	penghasilan = Column(Float)
	lama_kerja = Column(Float)
	penghasilan_per_tahun = Column(Float)
	penghasilan_per_bulan = Column(Float)
	harga = Column(Float)
	tenor = Column(Integer)
	cicilan_bulanan = Column(Float)
	rasio_cicilan_harga = Column(Float)

class CustomerSegmentsFeatures(Base):
	__tablename__ = "customer_segments_features"

	id = Column(Integer, primary_key=True, autoincrement=True)
	customer_id = Column(Integer, ForeignKey("customers.id"))
	total_applications = Column(Integer)
	avg_tenor = Column(Float)
	avg_cicilan = Column(Float)
	avg_rasio_cicilan_harga = Column(Float)
	penghasilan_per_bulan = Column(Float)
	penghasilan_per_tahun = Column(Float)
	rata_harga_kendaraan = Column(Float)

class CustomerChurnFeatures(Base):
	__tablename__ = "customer_churn_features"

	id = Column(Integer, primary_key=True, autoincrement=True)
	customer_id = Column(Integer, ForeignKey("customers.id"))
	total_applications = Column(Integer)
	total_lancar = Column(Integer)
	total_macet = Column(Integer)
	avg_cicilan = Column(Float)
	avg_tenor = Column(Float)
	last_application_days_ago = Column(Float)