# نظام إدارة السجلات الطبية
# Medical Records Management System

نظام ويب شامل لإدارة السجلات الطبية للمرضى مع إمكانية الوصول المتعدد من قبل الأطباء والممرضات.

A comprehensive web-based system for managing patient medical records with multi-user access for doctors and nurses.

## المميزات الرئيسية | Key Features

### 1. **نظام تسجيل الدخول المحمي | Secure Login System**
   - تسجيل دخول آمن للمستخدمين
   - إدارة كلمات المرور باستخدام Werkzeug
   - جلسات عمل آمنة مع Flask-Login

### 2. **إدارة المستخدمين | User Management**
   - ثلاث أدوار: **Admin** (المسؤول)، **Doctor** (الطبيب)، **Nurse** (الممرضة)
   - المسؤول يمكنه:
     - تعديل صلاحيات المستخدمين
     - تنشيط/تعطيل حسابات المستخدمين
     - حذف المستخدمين والسجلات الطبية

### 3. **ملفات المرضى | Patient Records**
   - إنشاء ملفات شاملة للمرضى
   - معلومات شاملة:
     - البيانات الشخصية
     - تاريخ الميلاد والجنس
     - معلومات الاتصال
     - جهات الاتصال في الحالات الطارئة

### 4. **السجلات الطبية | Medical Records**
   - إنشاء وتحديث السجلات الطبية
   - تسجيل:
     - التشخيص
     - العلاج والأدوية
     - الحساسيات المعروفة
     - الأمراض المزمنة
     - ملاحظات إضافية

### 5. **تاريخ الزيارات والتشخيص | Visit History**
   - تسجيل جميع زيارات المريض
   - تصنيف الزيارات (فحص عام، طوارئ، متابعة، جراحة، استشارة)
   - تسجيل الأعراض والتشخيص وخطة العلاج

### 6. **رفع التقارير والفحوصات | Report Management**
   - رفع التقارير الطبية والفحوصات
   - أنواع التقارير:
     - اختبارات المختبر
     - أشعات سينية
     - أشعات الرنين المغناطيسي
     - التصوير بالموجات فوق الصوتية
     - رسم القلب
   - تحميل الملفات (PDF, JPG, PNG, DOC, DOCX, TXT)
   - الحد الأقصى لحجم الملف: 50MB

## متطلبات التثبيت | Installation Requirements

### البرامج المطلوبة:
- Python 3.7 أو أحدث
- pip (مدير حزم Python)

### المكتبات المطلوبة:
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
Flask-Login==0.6.2
Flask-WTF==1.1.1
WTForms==3.0.1
email-validator==2.0.0
Werkzeug==2.3.0
```

## خطوات التثبيت والتشغيل | Setup Instructions

### 1. **نسخ المشروع**
```bash
cd medical_records_system
```

### 2. **إنشاء بيئة افتراضية (اختياري لكن موصى به)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. **تثبيت المكتبات المطلوبة**
```bash
pip install -r requirements.txt
```

### 4. **تشغيل التطبيق**
```bash
python run.py
```

التطبيق سيبدأ على: `http://localhost:5000`

## معلومات المسؤول الافتراضي | Default Admin Credentials

عند بدء التطبيق لأول مرة، يتم إنشاء حساب مسؤول افتراضي:

**اسم المستخدم:** `admin`
**كلمة المرور:** `admin123`

⚠️ **تنبيه أمني:** غيّر كلمة المرور الافتراضية فور تسجيل الدخول!

## دليل الاستخدام | User Guide

### للمسؤول (Admin):
1. **تسجيل الدخول** باستخدام بيانات المسؤول
2. **لوحة التحكم** - عرض إحصائيات النظام
3. **إدارة المستخدمين** - تعديل الأدوار والصلاحيات
4. **إدارة المرضى** - حذف ملفات المرضى والسجلات

### للطبيب (Doctor):
1. **إنشاء ملف مريض جديد**
2. **إضافة السجلات الطبية**
3. **تسجيل زيارات المرضى**
4. **رفع التقارير والفحوصات**
5. **تحديث السجلات الطبية**

### للممرضة (Nurse):
1. **عرض ملفات المرضى**
2. **رفع التقارير والفحوصات**
3. **عرض السجلات الطبية**
4. تسجيل الزيارات (إذا تم منحها هذه الصلاحية)

## هيكل قاعدة البيانات | Database Structure

### جداول قاعدة البيانات:

**1. Users (المستخدمون)**
- id, username, email, password_hash, role, is_active, created_at

**2. Patients (المرضى)**
- id, patient_id, first_name, last_name, date_of_birth, gender
- phone, email, address, emergency_contact, emergency_phone
- created_by, created_at

**3. Medical Records (السجلات الطبية)**
- id, patient_id, diagnosis, treatment, medications, allergies
- chronic_diseases, notes, created_by, created_at, updated_at

**4. Visits (الزيارات)**
- id, patient_id, visit_date, visit_type, symptoms, diagnosis
- treatment_plan, notes, visited_by, created_at

**5. Reports (التقارير)**
- id, patient_id, report_type, file_name, file_path
- uploaded_by, description, created_at

## بنية المشروع | Project Structure

```
medical_records_system/
├── app/
│   ├── __init__.py          # تهيئة التطبيق
│   ├── models.py            # نماذج قاعدة البيانات
│   ├── forms.py             # نماذج WTForms
│   ├── routes.py            # المسارات والمتحكمات
│   ├── templates/           # قوالب HTML
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── admin_dashboard.html
│   │   ├── patients_list.html
│   │   ├── create_patient.html
│   │   ├── patient_detail.html
│   │   ├── create_medical_record.html
│   │   ├── update_medical_record.html
│   │   ├── create_visit.html
│   │   ├── upload_report.html
│   │   └── admin_users.html
│   └── static/
│       ├── css/
│       └── uploads/         # مجلد رفع الملفات
├── config.py                # إعدادات التطبيق
├── run.py                   # ملف التشغيل الرئيسي
├── requirements.txt         # المكتبات المطلوبة
└── README.md               # هذا الملف
```

## الميزات الأمنية | Security Features

✅ تشفير كلمات المرور باستخدام Werkzeug
✅ حماية CSRF مع Flask-WTF
✅ إدارة جلسات العمل الآمنة
✅ التحقق من صلاحيات المستخدم
✅ حد أقصى لحجم الملف المرفوع (50MB)
✅ التحقق من صيغ الملفات المسموح بها

## الدعم والمساهمة | Support

للإبلاغ عن مشاكل أو اقتراح تحسينات، يرجى الاتصال بقسم تطوير النظم.

## الترخيص | License

هذا المشروع متاح للاستخدام الداخلي فقط.

---

**آخر تحديث:** يناير 2026
**الإصدار:** 1.0
