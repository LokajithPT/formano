# app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bloodbank.db'
db = SQLAlchemy(app)
# ---------------- Models ---------------- #
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    blood_group = db.Column(db.String(5))
    hospital = db.Column(db.String(200))
    needed_units = db.Column(db.Integer)
    contact_info = db.Column(db.String(200))

class Donor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    blood_group = db.Column(db.String(5))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=True)

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password_hash = db.Column(db.String(200))

# ---------------- Routes ---------------- #
@app.route('/')
def home():
    patients = Patient.query.all()
    donors = Donor.query.all()
    return render_template('home.html', patients=patients, donors=donors)

@app.route('/register-patient', methods=['GET', 'POST'])
def register_patient():
    if request.method == 'POST':
        new_patient = Patient(
            name=request.form['name'],
            blood_group=request.form['blood_group'],
            hospital=request.form['hospital'],
            needed_units=request.form['needed_units'],
            contact_info=request.form['contact_info']
        )
        db.session.add(new_patient)
        db.session.commit()
        flash("Patient registered successfully!", "success")
        return redirect(url_for('home'))
    return render_template('register_patient.html')

@app.route('/become-donor', methods=['GET', 'POST'])
def become_donor():
    if request.method == 'POST':
        new_donor = Donor(
            name=request.form['name'],
            blood_group=request.form['blood_group'],
            phone=request.form['phone'],
            email=request.form['email']
        )
        db.session.add(new_donor)
        db.session.commit()
        flash("Donor added successfully!", "success")
        return redirect(url_for('home'))
    return render_template('register_donor.html', patient_id=None)

@app.route('/register-donor/<int:patient_id>', methods=['GET', 'POST'])
def register_donor_for_patient(patient_id):
    if request.method == 'POST':
        new_donor = Donor(
            name=request.form['name'],
            blood_group=request.form['blood_group'],
            phone=request.form['phone'],
            email=request.form['email'],
            patient_id=patient_id
        )
        db.session.add(new_donor)
        db.session.commit()
        flash("Donor registered for patient!", "success")
        return redirect(url_for('home'))
    return render_template('register_donor.html', patient_id=patient_id)

@app.route('/donors')
def donor_list():
    blood_group = request.args.get('blood_group')
    if blood_group:
        donors = Donor.query.filter(Donor.blood_group.ilike(f'%{blood_group}%')).all()
    else:
        donors = Donor.query.all()
    return render_template('donors.html', donors=donors)

@app.route('/donor/<int:id>')
def donor_detail(id):
    donor = Donor.query.get_or_404(id)
    return f"Contact: {donor.phone} | Email: {donor.email} | Patient ID: {donor.patient_id or 'General'}"

# ---------------- Admin Routes ---------------- #
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'mano' and password == 'chillin':
            session['admin'] = username
            flash('Welcome, Mano!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password', 'danger')

    return render_template('admin_login.html')


@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin' not in session:
        flash('Please log in first', 'warning')
        return redirect(url_for('admin_login'))
    return render_template('admin_dashboard.html')
@app.route('/admin/add-patient', methods=['POST'])
def admin_add_patient():
    if 'admin' in session:
        new_patient = Patient(
            name=request.form['name'],
            blood_group=request.form['blood_group'],
            hospital=request.form['hospital'],
            needed_units=request.form['needed_units'],
            contact_info=request.form['contact_info']
        )
        db.session.add(new_patient)
        db.session.commit()
        flash("Patient added!", "success")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/add-donor', methods=['POST'])
def admin_add_donor():
    if 'admin' in session:
        new_donor = Donor(
            name=request.form['name'],
            blood_group=request.form['blood_group'],
            phone=request.form['phone'],
            email=request.form['email']
        )
        db.session.add(new_donor)
        db.session.commit()
        flash("Donor added!", "success")
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

        # Only create admin if it doesn't exist yet
        if not Admin.query.filter_by(username='admin').first():
            admin = Admin(username='admin', password_hash=generate_password_hash('admin'))
            db.session.add(admin)
            db.session.commit()

    app.run(debug=True)

