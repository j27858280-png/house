from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, SelectField, TextAreaField, DateField, FileField, BooleanField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Length
from app.models import User

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Sign In')


class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('Role', choices=[('doctor', 'Doctor'), ('nurse', 'Nurse')], validators=[DataRequired()])
    submit = SubmitField('Register')
    
    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Username already exists')
    
    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Email already registered')


class CreateUserForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('Role', choices=[('admin', 'Admin'), ('doctor', 'Doctor'), ('nurse', 'Nurse')], validators=[DataRequired()])
    submit = SubmitField('Create User')
    
    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Username already exists')
    
    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Email already registered')


class ManagePermissionsForm(FlaskForm):
    # Patient permissions
    can_create_patient = BooleanField('Create Patient')
    can_edit_patient = BooleanField('Edit Patient')
    can_delete_patient = BooleanField('Delete Patient')
    
    # Medical Record permissions
    can_create_medical_record = BooleanField('Create Medical Record')
    can_edit_medical_record = BooleanField('Edit Medical Record')
    can_delete_medical_record = BooleanField('Delete Medical Record')
    
    # Visit permissions
    can_create_visit = BooleanField('Create Visit')
    can_edit_visit = BooleanField('Edit Visit')
    can_delete_visit = BooleanField('Delete Visit')
    
    # Report permissions
    can_upload_report = BooleanField('Upload Report')
    can_delete_report = BooleanField('Delete Report')
    
    # User management permissions
    can_create_user = BooleanField('Create User')
    can_edit_user = BooleanField('Edit User')
    can_delete_user = BooleanField('Delete User')
    can_manage_permissions = BooleanField('Manage Permissions')
    
    submit = SubmitField('Save Permissions')


class PatientForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    patient_id = StringField('Patient ID', validators=[DataRequired()])
    date_of_birth = DateField('Date of Birth', validators=[DataRequired()])
    gender = SelectField('Gender', choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], validators=[DataRequired()])
    phone = StringField('Phone Number')
    email = StringField('Email', validators=[Email()])
    address = StringField('Address')
    emergency_contact = StringField('Emergency Contact Name')
    emergency_phone = StringField('Emergency Contact Phone')
    submit = SubmitField('Create Patient')


class MedicalRecordForm(FlaskForm):
    diagnosis = TextAreaField('Diagnosis', validators=[DataRequired()])
    treatment = TextAreaField('Treatment')
    medications = TextAreaField('Medications')
    allergies = TextAreaField('Allergies')
    chronic_diseases = TextAreaField('Chronic Diseases')
    notes = TextAreaField('Additional Notes')
    submit = SubmitField('Save Medical Record')


class VisitForm(FlaskForm):
    visit_type = SelectField('Visit Type', choices=[
        ('Checkup', 'Checkup'),
        ('Emergency', 'Emergency'),
        ('Follow-up', 'Follow-up'),
        ('Surgery', 'Surgery'),
        ('Consultation', 'Consultation')
    ], validators=[DataRequired()])
    symptoms = TextAreaField('Symptoms')
    diagnosis = TextAreaField('Diagnosis', validators=[DataRequired()])
    treatment_plan = TextAreaField('Treatment Plan')
    notes = TextAreaField('Additional Notes')
    submit = SubmitField('Record Visit')


class ReportUploadForm(FlaskForm):
    report_type = SelectField('Report Type', choices=[
        ('Lab', 'Lab Test'),
        ('X-Ray', 'X-Ray'),
        ('CT Scan', 'CT Scan'),
        ('MRI', 'MRI'),
        ('Ultrasound', 'Ultrasound'),
        ('ECG', 'ECG'),
        ('Other', 'Other')
    ], validators=[DataRequired()])
    description = TextAreaField('Description')
    file = FileField('Upload File', validators=[
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'doc', 'docx', 'txt'], 'Files only allowed')
    ])
    submit = SubmitField('Upload Report')


class UpdateMedicalRecordForm(FlaskForm):
    diagnosis = TextAreaField('Diagnosis', validators=[DataRequired()])
    treatment = TextAreaField('Treatment')
    medications = TextAreaField('Medications')
    allergies = TextAreaField('Allergies')
    chronic_diseases = TextAreaField('Chronic Diseases')
    notes = TextAreaField('Additional Notes')
    submit = SubmitField('Update Medical Record')
