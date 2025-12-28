from flask import Flask, render_template, redirect, url_for, flash, request, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, logout_user, login_required, current_user  # Hapus login_user dari import global
from models import db, User, Student
from forms import RegisterUserForm, LoginUserForm, RegistrationForm, LoginForm
from datetime import datetime
import os
import csv
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret_key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login_user'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register_user', methods=['GET', 'POST'])
def register_user():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = RegisterUserForm()
    if form.validate_on_submit():
        user = User(email=form.email.data, role='siswa')  # Hapus username
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Akun berhasil dibuat! Silakan login.', 'success')
        return redirect(url_for('login_user'))
    return render_template('register_user.html', form=form)

@app.route('/login_user', methods=['GET', 'POST'])
def login_user():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = LoginUserForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data) and user.role == 'siswa':
            from flask_login import login_user  # Import lokal
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Email atau password salah.', 'error')
    return render_template('login_user.html', form=form)

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'siswa':
        return redirect(url_for('index'))
    student = Student.query.filter_by(user_id=current_user.id).first()
    return render_template('dashboard.html', student=student)

@app.route('/register', methods=['GET', 'POST'])
@login_required
def register():
    if current_user.role != 'siswa':
        return redirect(url_for('index'))
    existing = Student.query.filter_by(user_id=current_user.id).first()
    if existing:
        flash('Anda sudah mendaftar.', 'info')
        return redirect(url_for('dashboard'))
    form = RegistrationForm()
    if form.validate_on_submit():
        student = Student(
            user_id=current_user.id,
            nama=form.nama.data,
            jenis_kelamin=form.jenis_kelamin.data,
            nisn=form.nisn.data,
            tempat_lahir=form.tempat_lahir.data,
            tanggal_lahir=form.tanggal_lahir.data,
            nik=form.nik.data,
            agama=form.agama.data,
            alamat=form.alamat.data,
            rt=form.rt.data,
            rw=form.rw.data,
            desa=form.desa.data,
            kecamatan=form.kecamatan.data,
            alat_transportasi=form.alat_transportasi.data,
            no_hp=form.no_hp.data,
            email=form.email.data,
            sekolah_asal=form.sekolah_asal.data,
            nama_ayah=form.nama_ayah.data,
            tahun_lahir_ayah=form.tahun_lahir_ayah.data,
            jenjang_pendidikan_ayah=form.jenjang_pendidikan_ayah.data,
            pekerjaan_ayah=form.pekerjaan_ayah.data,
            penghasilan_ayah=form.penghasilan_ayah.data,
            nik_ayah=form.nik_ayah.data,
            nama_ibu=form.nama_ibu.data,
            tahun_lahir_ibu=form.tahun_lahir_ibu.data,
            jenjang_pendidikan_ibu=form.jenjang_pendidikan_ibu.data,
            pekerjaan_ibu=form.pekerjaan_ibu.data,
            penghasilan_ibu=form.penghasilan_ibu.data,
            nik_ibu=form.nik_ibu.data
        )
        db.session.add(student)
        db.session.commit()
        flash('Pendaftaran berhasil!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('register.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logout berhasil.', 'info')
    return redirect(url_for('index'))

@app.route('/status/<int:student_id>')
def status(student_id):
    student = Student.query.get_or_404(student_id)
    return render_template('status.html', student=student)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated and current_user.role == 'admin':
        return redirect(url_for('admin_dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data) and user.role == 'admin':
            from flask_login import login_user  # Import lokal untuk hindari konflik
            login_user(user)
            return redirect(url_for('admin_dashboard'))
        flash('Username atau password salah.', 'error')
    return render_template('login.html', form=form)

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if not current_user.is_authenticated or current_user.role != 'admin':
        flash('Akses ditolak.', 'error')
        return redirect(url_for('index'))
    try:
        students = Student.query.all()
        print(f"Found {len(students)} students")  # Debug
        return render_template('admin_dashboard.html', students=students)
    except Exception as e:
        print(f"Error in admin_dashboard: {e}")  # Debug
        flash('Terjadi kesalahan database.', 'error')
        return redirect(url_for('index'))
    
@app.route('/admin/update_status/<int:student_id>', methods=['POST'])
@login_required
def update_status(student_id):
    if current_user.role != 'admin':
        return redirect(url_for('index'))
    student = Student.query.get_or_404(student_id)
    student.status = request.form['status']
    db.session.commit()
    flash('Status diperbarui.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/export_csv')
@login_required
def export_csv():
    if current_user.role != 'admin':
        return redirect(url_for('index'))
    students = Student.query.all()
    with open('students.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'nama', 'jenis_kelamin', 'nisn', 'tempat_lahir', 'tanggal_lahir', 'nik', 'agama', 'alamat', 'rt', 'rw', 'desa', 'kecamatan', 'alat_transportasi', 'no_hp', 'email', 'sekolah_asal', 'nama_ayah', 'tahun_lahir_ayah', 'jenjang_pendidikan_ayah', 'pekerjaan_ayah', 'penghasilan_ayah', 'nik_ayah', 'nama_ibu', 'tahun_lahir_ibu', 'jenjang_pendidikan_ibu', 'pekerjaan_ibu', 'penghasilan_ibu', 'nik_ibu', 'status']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            writer.writerow({
                'id': student.id,
                'nama': student.nama,
                'jenis_kelamin': student.jenis_kelamin,
                'nisn': student.nisn,
                'tempat_lahir': student.tempat_lahir,
                'tanggal_lahir': student.tanggal_lahir,
                'nik': student.nik,
                'agama': student.agama,
                'alamat': student.alamat,
                'rt': student.rt,
                'rw': student.rw,
                'desa': student.desa,
                'kecamatan': student.kecamatan,
                'alat_transportasi': student.alat_transportasi,
                'no_hp': student.no_hp,
                'email': student.email,
                'sekolah_asal': student.sekolah_asal,
                'nama_ayah': student.nama_ayah,
                'tahun_lahir_ayah': student.tahun_lahir_ayah,
                'jenjang_pendidikan_ayah': student.jenjang_pendidikan_ayah,
                'pekerjaan_ayah': student.pekerjaan_ayah,
                'penghasilan_ayah': student.penghasilan_ayah,
                'nik_ayah': student.nik_ayah,
                'nama_ibu': student.nama_ibu,
                'tahun_lahir_ibu': student.tahun_lahir_ibu,
                'jenjang_pendidikan_ibu': student.jenjang_pendidikan_ibu,
                'pekerjaan_ibu': student.pekerjaan_ibu,
                'penghasilan_ibu': student.penghasilan_ibu,
                'nik_ibu': student.nik_ibu,
                'status': student.status
            })
    return send_file('students.csv', as_attachment=True)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    with app.app_context():
        try:
            db.create_all()
            print("Database created successfully")  # Debug
        except Exception as e:
            print(f"Error creating database: {e}")  # Debug
            import traceback
            traceback.print_exc()  # Print full error

    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)