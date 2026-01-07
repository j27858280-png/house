from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class Permission(db.Model):
    __tablename__ = 'permissions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    can_create_patient = db.Column(db.Boolean, default=False)
    can_edit_patient = db.Column(db.Boolean, default=False)
    can_delete_patient = db.Column(db.Boolean, default=False)
    can_create_medical_record = db.Column(db.Boolean, default=False)
    can_edit_medical_record = db.Column(db.Boolean, default=False)
    can_delete_medical_record = db.Column(db.Boolean, default=False)
    can_create_visit = db.Column(db.Boolean, default=False)
    can_edit_visit = db.Column(db.Boolean, default=False)
    can_delete_visit = db.Column(db.Boolean, default=False)
    can_upload_report = db.Column(db.Boolean, default=False)
    can_delete_report = db.Column(db.Boolean, default=False)
    can_create_user = db.Column(db.Boolean, default=False)
    can_edit_user = db.Column(db.Boolean, default=False)
    can_delete_user = db.Column(db.Boolean, default=False)
    can_manage_permissions = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # system_admin, admin, doctor, nurse
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    permissions = db.relationship('Permission', backref='user', uselist=False, cascade='all, delete-orphan')
    medical_records = db.relationship('MedicalRecord', backref='created_by_user', foreign_keys='MedicalRecord.created_by')
    visits = db.relationship('Visit', backref='visited_by_user', foreign_keys='Visit.visited_by')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_system_admin(self):
        return self.role == 'system_admin'
    
    def is_admin(self):
        return self.role == 'admin' or self.is_system_admin()
    
    def is_doctor(self):
        return self.role == 'doctor'
    
    def is_nurse(self):
        return self.role == 'nurse'
    
    def has_permission(self, permission_name):
        """Check if user has specific permission"""
        if self.is_system_admin():
            return True
        
        if self.permissions:
            return getattr(self.permissions, permission_name, False)
        
        # Default permissions based on role
        if self.is_admin():
            return True
        if self.is_doctor():
            default_doctor_perms = [
                'can_create_patient', 'can_edit_patient',
                'can_create_medical_record', 'can_edit_medical_record',
                'can_create_visit', 'can_upload_report'
            ]
            return permission_name in default_doctor_perms
        
        return False


class Patient(db.Model):
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.String(20), unique=True, nullable=False, index=True)  # Medical ID
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.String(255))
    emergency_contact = db.Column(db.String(120))
    emergency_phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Relationships
    created_by_user = db.relationship('User', backref='patients', foreign_keys='Patient.created_by')
    medical_records = db.relationship('MedicalRecord', backref='patient', cascade='all, delete-orphan')
    visits = db.relationship('Visit', backref='patient', cascade='all, delete-orphan')
    reports = db.relationship('Report', backref='patient', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Patient {self.first_name} {self.last_name}>'


class MedicalRecord(db.Model):
    __tablename__ = 'medical_records'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    diagnosis = db.Column(db.Text, nullable=False)
    treatment = db.Column(db.Text)
    medications = db.Column(db.Text)
    allergies = db.Column(db.Text)
    chronic_diseases = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<MedicalRecord for Patient {self.patient_id}>'


class Visit(db.Model):
    __tablename__ = 'visits'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    visit_date = db.Column(db.DateTime, default=datetime.utcnow)
    visit_type = db.Column(db.String(100))  # Checkup, Emergency, Follow-up, etc.
    symptoms = db.Column(db.Text)
    diagnosis = db.Column(db.Text)
    treatment_plan = db.Column(db.Text)
    notes = db.Column(db.Text)
    visited_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Visit Patient {self.patient_id} on {self.visit_date}>'


class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    report_type = db.Column(db.String(100), nullable=False)  # Lab, X-Ray, CT Scan, etc.
    file_name = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    uploader = db.relationship('User', backref='reports')
    
    def __repr__(self):
        return f'<Report {self.report_type} for Patient {self.patient_id}>'
