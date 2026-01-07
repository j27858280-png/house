from flask import Blueprint, render_template, redirect, url_for, flash, request, send_file
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
import os
from datetime import datetime

from app.models import db, User, Patient, MedicalRecord, Visit, Report, Permission
from app.forms import (LoginForm, RegisterForm, PatientForm, MedicalRecordForm, 
                       VisitForm, ReportUploadForm, UpdateMedicalRecordForm, CreateUserForm, ManagePermissionsForm)

bp = Blueprint('main', __name__)

# Helper function for role checking
def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('You do not have permission to access this page.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Home and Authentication Routes
@bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('main.login'))


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password', 'danger')
            return redirect(url_for('main.login'))
        
        if not user.is_active:
            flash('Your account has been deactivated by admin', 'danger')
            return redirect(url_for('main.login'))
        
        login_user(user)
        next_page = request.args.get('next')
        if not next_page or url_parse(next_page).netloc != '':
            next_page = url_for('main.dashboard')
        return redirect(next_page)
    
    return render_template('login.html', form=form)


@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data, role=form.role.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Your account needs admin approval.', 'success')
        return redirect(url_for('main.login'))
    
    return render_template('register.html', form=form)


@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.login'))


# Dashboard
@bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.is_admin():
        total_users = User.query.count()
        total_patients = Patient.query.count()
        total_visits = Visit.query.count()
        recent_patients = Patient.query.order_by(Patient.created_at.desc()).limit(5).all()
        
        return render_template('admin_dashboard.html', 
                             total_users=total_users,
                             total_patients=total_patients,
                             total_visits=total_visits,
                             recent_patients=recent_patients)
    else:
        total_patients = Patient.query.filter_by(created_by=current_user.id).count() if current_user.is_doctor() else 0
        recent_patients = Patient.query.order_by(Patient.created_at.desc()).limit(5).all()
        
        return render_template('dashboard.html', 
                             total_patients=total_patients,
                             recent_patients=recent_patients)


# Patient Management
@bp.route('/patients', methods=['GET'])
@login_required
def patients_list():
    search = request.args.get('search', '')
    if search:
        patients = Patient.query.filter(
            (Patient.first_name.ilike(f'%{search}%')) |
            (Patient.last_name.ilike(f'%{search}%')) |
            (Patient.patient_id.ilike(f'%{search}%'))
        ).all()
    else:
        patients = Patient.query.all()
    
    return render_template('patients_list.html', patients=patients, search=search)


@bp.route('/patient/create', methods=['GET', 'POST'])
@login_required
def create_patient():
    if not (current_user.is_doctor() or current_user.is_admin()):
        flash('Only doctors can create patient records', 'danger')
        return redirect(url_for('main.dashboard'))
    
    form = PatientForm()
    if form.validate_on_submit():
        # Check if patient_id already exists
        existing_patient = Patient.query.filter_by(patient_id=form.patient_id.data).first()
        if existing_patient:
            flash('Patient ID already exists', 'danger')
            return redirect(url_for('main.create_patient'))
        
        patient = Patient(
            patient_id=form.patient_id.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            date_of_birth=form.date_of_birth.data,
            gender=form.gender.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            emergency_contact=form.emergency_contact.data,
            emergency_phone=form.emergency_phone.data,
            created_by=current_user.id
        )
        db.session.add(patient)
        db.session.commit()
        
        flash(f'Patient {patient.first_name} {patient.last_name} created successfully', 'success')
        return redirect(url_for('main.patient_detail', patient_id=patient.id))
    
    return render_template('create_patient.html', form=form)


@bp.route('/patient/<int:patient_id>/update', methods=['GET', 'POST'])
@login_required
def update_patient(patient_id):
    if not (current_user.is_doctor() or current_user.is_admin()):
        flash('Only doctors can update patient records', 'danger')
        return redirect(url_for('main.dashboard'))
    
    patient = Patient.query.get_or_404(patient_id)
    
    form = PatientForm()
    form.submit.label.text = 'Update Patient'
    
    if form.validate_on_submit():
        # Check if patient_id already exists for another patient
        existing_patient = Patient.query.filter_by(patient_id=form.patient_id.data).first()
        if existing_patient and existing_patient.id != patient_id:
            flash('Patient ID already exists', 'danger')
            return redirect(url_for('main.update_patient', patient_id=patient_id))
        
        patient.patient_id = form.patient_id.data
        patient.first_name = form.first_name.data
        patient.last_name = form.last_name.data
        patient.date_of_birth = form.date_of_birth.data
        patient.gender = form.gender.data
        patient.phone = form.phone.data
        patient.email = form.email.data
        patient.address = form.address.data
        patient.emergency_contact = form.emergency_contact.data
        patient.emergency_phone = form.emergency_phone.data
        
        db.session.commit()
        
        flash(f'Patient {patient.first_name} {patient.last_name} updated successfully', 'success')
        return redirect(url_for('main.patient_detail', patient_id=patient.id))
    
    # Pre-fill form with existing data
    if request.method == 'GET':
        form.patient_id.data = patient.patient_id
        form.first_name.data = patient.first_name
        form.last_name.data = patient.last_name
        form.date_of_birth.data = patient.date_of_birth
        form.gender.data = patient.gender
        form.phone.data = patient.phone
        form.email.data = patient.email
        form.address.data = patient.address
        form.emergency_contact.data = patient.emergency_contact
        form.emergency_phone.data = patient.emergency_phone
    
    return render_template('update_patient.html', form=form, patient=patient)


@bp.route('/patient/<int:patient_id>')
@login_required
def patient_detail(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    medical_records = MedicalRecord.query.filter_by(patient_id=patient_id).order_by(MedicalRecord.updated_at.desc()).all()
    visits = Visit.query.filter_by(patient_id=patient_id).order_by(Visit.visit_date.desc()).all()
    reports = Report.query.filter_by(patient_id=patient_id).order_by(Report.created_at.desc()).all()
    
    return render_template('patient_detail.html', 
                         patient=patient, 
                         medical_records=medical_records,
                         visits=visits,
                         reports=reports)


# Medical Records
@bp.route('/patient/<int:patient_id>/medical-record/create', methods=['GET', 'POST'])
@login_required
def create_medical_record(patient_id):
    if not (current_user.is_doctor() or current_user.is_admin()):
        flash('Only doctors can create medical records', 'danger')
        return redirect(url_for('main.dashboard'))
    
    patient = Patient.query.get_or_404(patient_id)
    form = MedicalRecordForm()
    
    if form.validate_on_submit():
        medical_record = MedicalRecord(
            patient_id=patient_id,
            diagnosis=form.diagnosis.data,
            treatment=form.treatment.data,
            medications=form.medications.data,
            allergies=form.allergies.data,
            chronic_diseases=form.chronic_diseases.data,
            notes=form.notes.data,
            created_by=current_user.id
        )
        db.session.add(medical_record)
        db.session.commit()
        
        flash('Medical record created successfully', 'success')
        return redirect(url_for('main.patient_detail', patient_id=patient_id))
    
    return render_template('create_medical_record.html', form=form, patient=patient)


@bp.route('/medical-record/<int:record_id>/update', methods=['GET', 'POST'])
@login_required
def update_medical_record(record_id):
    record = MedicalRecord.query.get_or_404(record_id)
    patient = record.patient
    
    if not (current_user.is_doctor() or current_user.is_admin()):
        flash('You do not have permission to edit this record', 'danger')
        return redirect(url_for('main.patient_detail', patient_id=patient.id))
    
    form = UpdateMedicalRecordForm()
    
    if form.validate_on_submit():
        record.diagnosis = form.diagnosis.data
        record.treatment = form.treatment.data
        record.medications = form.medications.data
        record.allergies = form.allergies.data
        record.chronic_diseases = form.chronic_diseases.data
        record.notes = form.notes.data
        record.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Medical record updated successfully', 'success')
        return redirect(url_for('main.patient_detail', patient_id=patient.id))
    
    elif request.method == 'GET':
        form.diagnosis.data = record.diagnosis
        form.treatment.data = record.treatment
        form.medications.data = record.medications
        form.allergies.data = record.allergies
        form.chronic_diseases.data = record.chronic_diseases
        form.notes.data = record.notes
    
    return render_template('update_medical_record.html', form=form, record=record, patient=patient)


@bp.route('/medical-record/<int:record_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_medical_record(record_id):
    record = MedicalRecord.query.get_or_404(record_id)
    patient_id = record.patient_id
    
    db.session.delete(record)
    db.session.commit()
    
    flash('Medical record has been deleted', 'success')
    return redirect(url_for('main.patient_detail', patient_id=patient_id))


# Visits
@bp.route('/patient/<int:patient_id>/visit/create', methods=['GET', 'POST'])
@login_required
def create_visit(patient_id):
    if not (current_user.is_doctor() or current_user.is_admin()):
        flash('Only doctors can record visits', 'danger')
        return redirect(url_for('main.dashboard'))
    
    patient = Patient.query.get_or_404(patient_id)
    form = VisitForm()
    
    if form.validate_on_submit():
        visit = Visit(
            patient_id=patient_id,
            visit_type=form.visit_type.data,
            symptoms=form.symptoms.data,
            diagnosis=form.diagnosis.data,
            treatment_plan=form.treatment_plan.data,
            notes=form.notes.data,
            visited_by=current_user.id
        )
        db.session.add(visit)
        db.session.commit()
        
        flash('Visit recorded successfully', 'success')
        return redirect(url_for('main.patient_detail', patient_id=patient_id))
    
    return render_template('create_visit.html', form=form, patient=patient)


@bp.route('/visit/<int:visit_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_visit(visit_id):
    visit = Visit.query.get_or_404(visit_id)
    patient_id = visit.patient_id
    
    db.session.delete(visit)
    db.session.commit()
    
    flash('Visit record has been deleted', 'success')
    return redirect(url_for('main.patient_detail', patient_id=patient_id))


# Reports
@bp.route('/patient/<int:patient_id>/report/upload', methods=['GET', 'POST'])
@login_required
def upload_report(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    form = ReportUploadForm()
    
    if form.validate_on_submit():
        file = form.file.data
        if file:
            from config import Config
            filename = secure_filename(file.filename)
            # Add timestamp to filename to make it unique
            timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S_')
            filename = timestamp + filename
            file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
            
            report = Report(
                patient_id=patient_id,
                report_type=form.report_type.data,
                file_name=file.filename,
                file_path=filename,
                uploaded_by=current_user.id,
                description=form.description.data
            )
            db.session.add(report)
            db.session.commit()
            
            flash('Report uploaded successfully', 'success')
            return redirect(url_for('main.patient_detail', patient_id=patient_id))
        else:
            flash('Please select a file to upload', 'danger')
    
    return render_template('upload_report.html', form=form, patient=patient)


@bp.route('/report/<int:report_id>/download')
@login_required
def download_report(report_id):
    report = Report.query.get_or_404(report_id)
    from config import Config
    file_path = os.path.join(Config.UPLOAD_FOLDER, report.file_path)
    
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True, download_name=report.file_name)
    else:
        flash('File not found', 'danger')
        return redirect(url_for('main.patient_detail', patient_id=report.patient_id))


# Admin Routes
@bp.route('/admin/users')
@login_required
@admin_required
def manage_users():
    users = User.query.all()
    return render_template('admin_users.html', users=users)


@bp.route('/admin/user/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_user():
    form = CreateUserForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data, role=form.role.data, is_active=True)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        
        flash(f'User {user.username} created successfully as {user.role}', 'success')
        return redirect(url_for('main.manage_users'))
    
    return render_template('create_user.html', form=form)


@bp.route('/admin/user/<int:user_id>/toggle-status', methods=['POST'])
@login_required
@admin_required
def toggle_user_status(user_id):
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        flash('You cannot deactivate your own account', 'danger')
        return redirect(url_for('main.manage_users'))
    
    user.is_active = not user.is_active
    db.session.commit()
    
    status = 'activated' if user.is_active else 'deactivated'
    flash(f'User {user.username} has been {status}', 'success')
    return redirect(url_for('main.manage_users'))


@bp.route('/admin/user/<int:user_id>/update-role', methods=['POST'])
@login_required
@admin_required
def update_user_role(user_id):
    user = User.query.get_or_404(user_id)
    new_role = request.form.get('role')
    
    if new_role not in ['admin', 'doctor', 'nurse']:
        flash('Invalid role', 'danger')
        return redirect(url_for('main.manage_users'))
    
    user.role = new_role
    db.session.commit()
    
    flash(f'User {user.username} role updated to {new_role}', 'success')
    return redirect(url_for('main.manage_users'))


@bp.route('/admin/user/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        flash('You cannot delete your own account', 'danger')
        return redirect(url_for('main.manage_users'))
    
    username = user.username
    db.session.delete(user)
    db.session.commit()
    
    flash(f'User {username} has been deleted', 'success')
    return redirect(url_for('main.manage_users'))


@bp.route('/admin/patient/<int:patient_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    patient_name = f'{patient.first_name} {patient.last_name}'
    
    db.session.delete(patient)
    db.session.commit()
    
    flash(f'Patient {patient_name} and all related records have been deleted', 'success')
    return redirect(url_for('main.patients_list'))


@bp.route('/admin/report/<int:report_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_report(report_id):
    report = Report.query.get_or_404(report_id)
    patient_id = report.patient_id
    
    from config import Config
    file_path = os.path.join(Config.UPLOAD_FOLDER, report.file_path)
    if os.path.exists(file_path):
        os.remove(file_path)
    
    db.session.delete(report)
    db.session.commit()
    
    flash('Report has been deleted', 'success')
    return redirect(url_for('main.patient_detail', patient_id=patient_id))


# Permissions Management Routes
@bp.route('/admin/permissions', methods=['GET'])
@login_required
def manage_permissions_list():
    if not (current_user.is_system_admin() or current_user.is_admin()):
        flash('You do not have permission to access this page', 'danger')
        return redirect(url_for('main.dashboard'))
    
    users = User.query.all()
    return render_template('admin_permissions.html', users=users)


@bp.route('/admin/user/<int:user_id>/permissions', methods=['GET', 'POST'])
@login_required
def manage_user_permissions(user_id):
    if not current_user.is_system_admin():
        flash('Only System Administrator can manage permissions', 'danger')
        return redirect(url_for('main.dashboard'))
    
    user = User.query.get_or_404(user_id)
    
    # System Admin cannot have their permissions changed
    if user.is_system_admin():
        flash('Cannot modify System Administrator permissions', 'danger')
        return redirect(url_for('main.manage_permissions_list'))
    
    form = ManagePermissionsForm()
    
    # Get or create permissions
    if not user.permissions:
        permissions = Permission(user_id=user.id)
        db.session.add(permissions)
        db.session.commit()
        user.permissions = permissions
    
    if form.validate_on_submit():
        user.permissions.can_create_patient = form.can_create_patient.data
        user.permissions.can_edit_patient = form.can_edit_patient.data
        user.permissions.can_delete_patient = form.can_delete_patient.data
        user.permissions.can_create_medical_record = form.can_create_medical_record.data
        user.permissions.can_edit_medical_record = form.can_edit_medical_record.data
        user.permissions.can_delete_medical_record = form.can_delete_medical_record.data
        user.permissions.can_create_visit = form.can_create_visit.data
        user.permissions.can_edit_visit = form.can_edit_visit.data
        user.permissions.can_delete_visit = form.can_delete_visit.data
        user.permissions.can_upload_report = form.can_upload_report.data
        user.permissions.can_delete_report = form.can_delete_report.data
        user.permissions.can_create_user = form.can_create_user.data
        user.permissions.can_edit_user = form.can_edit_user.data
        user.permissions.can_delete_user = form.can_delete_user.data
        user.permissions.can_manage_permissions = form.can_manage_permissions.data
        user.permissions.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash(f'Permissions updated for {user.username}', 'success')
        return redirect(url_for('main.manage_permissions_list'))
    
    elif request.method == 'GET':
        if user.permissions:
            form.can_create_patient.data = user.permissions.can_create_patient
            form.can_edit_patient.data = user.permissions.can_edit_patient
            form.can_delete_patient.data = user.permissions.can_delete_patient
            form.can_create_medical_record.data = user.permissions.can_create_medical_record
            form.can_edit_medical_record.data = user.permissions.can_edit_medical_record
            form.can_delete_medical_record.data = user.permissions.can_delete_medical_record
            form.can_create_visit.data = user.permissions.can_create_visit
            form.can_edit_visit.data = user.permissions.can_edit_visit
            form.can_delete_visit.data = user.permissions.can_delete_visit
            form.can_upload_report.data = user.permissions.can_upload_report
            form.can_delete_report.data = user.permissions.can_delete_report
            form.can_create_user.data = user.permissions.can_create_user
            form.can_edit_user.data = user.permissions.can_edit_user
            form.can_delete_user.data = user.permissions.can_delete_user
            form.can_manage_permissions.data = user.permissions.can_manage_permissions
    
    return render_template('manage_user_permissions.html', form=form, user=user)
