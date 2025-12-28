from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=True)  # Hapus unique=True untuk hindari konflik NULL
    email = db.Column(db.String(150), unique=True, nullable=True)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(50), default='siswa')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    jenis_kelamin = db.Column(db.String(10), nullable=False)
    nisn = db.Column(db.String(20), nullable=False, unique=True)
    tempat_lahir = db.Column(db.String(50), nullable=False)
    tanggal_lahir = db.Column(db.Date, nullable=False)
    nik = db.Column(db.String(20), nullable=False, unique=True)
    agama = db.Column(db.String(20), nullable=False)
    alamat = db.Column(db.Text, nullable=False)
    rt = db.Column(db.String(5), nullable=False)
    rw = db.Column(db.String(5), nullable=False)
    desa = db.Column(db.String(50), nullable=False)
    kecamatan = db.Column(db.String(50), nullable=False)
    alat_transportasi = db.Column(db.String(50), nullable=False)
    no_hp = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    sekolah_asal = db.Column(db.String(100), nullable=False)
    nama_ayah = db.Column(db.String(100), nullable=False)
    tahun_lahir_ayah = db.Column(db.Integer, nullable=False)
    jenjang_pendidikan_ayah = db.Column(db.String(50), nullable=False)
    pekerjaan_ayah = db.Column(db.String(50), nullable=False)
    penghasilan_ayah = db.Column(db.String(50), nullable=False)
    nik_ayah = db.Column(db.String(20), nullable=False)
    nama_ibu = db.Column(db.String(100), nullable=False)
    tahun_lahir_ibu = db.Column(db.Integer, nullable=False)
    jenjang_pendidikan_ibu = db.Column(db.String(50), nullable=False)
    pekerjaan_ibu = db.Column(db.String(50), nullable=False)
    penghasilan_ibu = db.Column(db.String(50), nullable=False)
    nik_ibu = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(50), default='Pending')