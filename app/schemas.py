from pydantic import BaseModel

class CreditInput(BaseModel):
	harga_kendaraan: float
	uang_muka: float
	jenis_asuransi: float
	zona_wilayah: float
	umur_pemohon: float
	penghasilan_bulanan: float
	lama_kerja: int
	cicilan_bulanan: float