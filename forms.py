from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DateField, IntegerField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange, EqualTo

class RegisterUserForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Konfirmasi Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Daftar Akun')

class LoginUserForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    # Data Siswa
    nama = StringField('Nama', validators=[DataRequired(), Length(max=100)])
    jenis_kelamin = SelectField('Jenis Kelamin', choices=[('Laki-laki', 'Laki-laki'), ('Perempuan', 'Perempuan')], validators=[DataRequired()])
    nisn = StringField('NISN', validators=[DataRequired(), Length(max=20)])
    tempat_lahir = StringField('Tempat Lahir', validators=[DataRequired(), Length(max=50)])
    tanggal_lahir = DateField('Tanggal Lahir', validators=[DataRequired()])
    nik = StringField('NIK', validators=[DataRequired(), Length(max=20)])
    agama = SelectField('Agama', choices=[('Islam', 'Islam'), ('Kristen', 'Kristen'), ('Hindu', 'Hindu'), ('Budha', 'Budha'), ('Konghucu', 'Konghucu')], validators=[DataRequired()])
    alamat = TextAreaField('Alamat', validators=[DataRequired()])
    rt = StringField('RT', validators=[DataRequired(), Length(max=5)])
    rw = StringField('RW', validators=[DataRequired(), Length(max=5)])
    desa = StringField('Desa', validators=[DataRequired(), Length(max=50)])
    kecamatan = StringField('Kecamatan', validators=[DataRequired(), Length(max=50)])
    alat_transportasi = SelectField('Alat Transportasi', choices=[('Jalan Kaki', 'Jalan Kaki'), ('Sepeda', 'Sepeda'), ('Motor', 'Motor'), ('Mobil', 'Mobil'), ('Angkutan Umum', 'Angkutan Umum')], validators=[DataRequired()])
    no_hp = StringField('No HP', validators=[DataRequired(), Length(max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    sekolah_asal = StringField('Sekolah Asal', validators=[DataRequired(), Length(max=100)])
    # Data Ayah
    nama_ayah = StringField('Nama Ayah', validators=[DataRequired(), Length(max=100)])
    tahun_lahir_ayah = IntegerField('Tahun Lahir Ayah', validators=[DataRequired(), NumberRange(min=1900, max=2023)])
    jenjang_pendidikan_ayah = SelectField('Jenjang Pendidikan Ayah', choices=[('SD', 'SD'), ('SMP', 'SMP'), ('SMA', 'SMA'), ('Diploma', 'Diploma'), ('Sarjana', 'Sarjana')], validators=[DataRequired()])
    pekerjaan_ayah = StringField('Pekerjaan Ayah', validators=[DataRequired(), Length(max=50)])
    penghasilan_ayah = SelectField('Penghasilan Ayah', choices=[('<1 Juta', '<1 Juta'), ('1-3 Juta', '1-3 Juta'), ('3-5 Juta', '3-5 Juta'), ('>5 Juta', '>5 Juta')], validators=[DataRequired()])
    nik_ayah = StringField('NIK Ayah', validators=[DataRequired(), Length(max=20)])
    # Data Ibu
    nama_ibu = StringField('Nama Ibu', validators=[DataRequired(), Length(max=100)])
    tahun_lahir_ibu = IntegerField('Tahun Lahir Ibu', validators=[DataRequired(), NumberRange(min=1900, max=2023)])
    jenjang_pendidikan_ibu = SelectField('Jenjang Pendidikan Ibu', choices=[('SD', 'SD'), ('SMP', 'SMP'), ('SMA', 'SMA'), ('Diploma', 'Diploma'), ('Sarjana', 'Sarjana')], validators=[DataRequired()])
    pekerjaan_ibu = StringField('Pekerjaan Ibu', validators=[DataRequired(), Length(max=50)])
    penghasilan_ibu = SelectField('Penghasilan Ibu', choices=[('<1 Juta', '<1 Juta'), ('1-3 Juta', '1-3 Juta'), ('3-5 Juta', '3-5 Juta'), ('>5 Juta', '>5 Juta')], validators=[DataRequired()])
    nik_ibu = StringField('NIK Ibu', validators=[DataRequired(), Length(max=20)])
    submit = SubmitField('Daftar')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')