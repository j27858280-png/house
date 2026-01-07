# Routes Overview | نظرة عامة على المسارات

## تسجيل الدخول والتسجيل | Authentication Routes

### POST /login
- **الوصف:** تسجيل الدخول
- **المتطلبات:** username, password
- **الردود:** قبول/رفض + إعادة توجيه

### GET /register
### POST /register
- **الوصف:** تسجيل مستخدم جديد
- **المتطلبات:** username, email, password, role (doctor/nurse)
- **الملاحظات:** يتطلب موافقة المسؤول

### GET /logout
- **الوصف:** تسجيل الخروج
- **الوصول:** جميع المستخدمين المصرحين

---

## لوحة التحكم | Dashboard Routes

### GET /
- **الوصف:** الصفحة الرئيسية
- **الإعادة:** تحويل إلى /dashboard إذا تم تسجيل الدخول

### GET /dashboard
- **الوصف:** لوحة التحكم الرئيسية
- **الوصول:** جميع المستخدمين المصرحين
- **الإظهار:** محتوى مختلف حسب الدور (Admin/Doctor/Nurse)

---

## إدارة المرضى | Patient Routes

### GET /patients?search=keyword
- **الوصف:** قائمة جميع المرضى مع خيار البحث
- **الوصول:** جميع المستخدمين المصرحين
- **البحث:** بالاسم أو رقم المريض

### GET /patient/create
### POST /patient/create
- **الوصف:** إنشاء ملف مريض جديد
- **الوصول:** Doctor, Admin فقط
- **المتطلبات:** first_name, last_name, patient_id, date_of_birth, gender, ...

### GET /patient/<patient_id>
- **الوصف:** عرض تفاصيل المريض والسجلات
- **الوصول:** جميع المستخدمين المصرحين
- **الإظهار:** المعلومات الشخصية + السجلات + الزيارات + التقارير

### POST /admin/patient/<patient_id>/delete
- **الوصف:** حذف المريض وجميع السجلات
- **الوصول:** Admin فقط
- **تحذير:** عملية لا رجعة فيها

---

## السجلات الطبية | Medical Record Routes

### GET /patient/<patient_id>/medical-record/create
### POST /patient/<patient_id>/medical-record/create
- **الوصف:** إنشاء سجل طبي جديد
- **الوصول:** Doctor, Admin فقط
- **المتطلبات:** diagnosis, treatment, medications, allergies, ...

### GET /medical-record/<record_id>/update
### POST /medical-record/<record_id>/update
- **الوصف:** تحديث سجل طبي موجود
- **الوصول:** Doctor, Admin فقط
- **المعدل:** جميع الحقول

---

## الزيارات | Visit Routes

### GET /patient/<patient_id>/visit/create
### POST /patient/<patient_id>/visit/create
- **الوصف:** تسجيل زيارة مريض جديدة
- **الوصول:** Doctor, Admin فقط
- **المتطلبات:** visit_type, symptoms, diagnosis, treatment_plan
- **أنواع الزيارات:**
  - Checkup (فحص عام)
  - Emergency (طوارئ)
  - Follow-up (متابعة)
  - Surgery (جراحة)
  - Consultation (استشارة)

---

## التقارير | Report Routes

### GET /patient/<patient_id>/report/upload
### POST /patient/<patient_id>/report/upload
- **الوصف:** رفع تقرير طبي أو فحص
- **الوصول:** جميع المستخدمين المصرحين
- **المتطلبات:** report_type, file, description (اختياري)
- **صيغ الملفات:** PDF, JPG, PNG, DOC, DOCX, TXT
- **الحد الأقصى:** 50MB
- **أنواع التقارير:**
  - Lab (اختبار معملي)
  - X-Ray (أشعة سينية)
  - CT Scan (أشعة طبقية)
  - MRI (رنين مغناطيسي)
  - Ultrasound (موجات فوق صوتية)
  - ECG (رسم القلب)
  - Other (أخرى)

### GET /report/<report_id>/download
- **الوصف:** تحميل ملف التقرير
- **الوصول:** جميع المستخدمين المصرحين

### POST /admin/report/<report_id>/delete
- **الوصف:** حذف التقرير والملف
- **الوصول:** Admin فقط

---

## إدارة المستخدمين | User Management Routes

### GET /admin/users
- **الوصف:** قائمة جميع المستخدمين
- **الوصول:** Admin فقط
- **الإظهار:** الاسم، البريد، الدور، الحالة

### POST /admin/user/<user_id>/toggle-status
- **الوصف:** تنشيط/تعطيل حساب المستخدم
- **الوصول:** Admin فقط
- **التأثير:** يؤثر على قدرة المستخدم على تسجيل الدخول

### POST /admin/user/<user_id>/update-role
- **الوصف:** تغيير دور المستخدم
- **الوصول:** Admin فقط
- **الأدوار المتاحة:** admin, doctor, nurse

### POST /admin/user/<user_id>/delete
- **الوصف:** حذف المستخدم من النظام
- **الوصول:** Admin فقط
- **التحذير:** عملية لا رجعة فيها

---

## أكواد الأخطاء | Error Codes

| الكود | المعنى | الإجراء |
|------|--------|--------|
| 200 | نجح | العملية مكتملة |
| 302 | إعادة توجيه | تحويل إلى صفحة أخرى |
| 400 | بيانات غير صحيحة | تحقق من الإدخال |
| 401 | غير مصرح | سجل دخولك |
| 403 | ممنوع | ليس لديك صلاحية |
| 404 | غير موجود | الصفحة/السجل غير متوفر |
| 500 | خطأ الخادم | اتصل بالدعم |

---

## أمثلة الاستخدام | Usage Examples

### إنشاء مريض جديد
```
POST /patient/create
Data: {
  "first_name": "محمد",
  "last_name": "أحمد",
  "patient_id": "PAT001",
  "date_of_birth": "1990-01-15",
  "gender": "M",
  "phone": "0551234567"
}
```

### تسجيل زيارة
```
POST /patient/1/visit/create
Data: {
  "visit_type": "Checkup",
  "symptoms": "ألم في الرأس",
  "diagnosis": "صداع نصفي",
  "treatment_plan": "الراحة والأدوية"
}
```

### رفع تقرير
```
POST /patient/1/report/upload
Data: {
  "report_type": "Lab",
  "description": "اختبار دم عام",
  "file": [ملف PDF]
}
```

---

## ملاحظات أمنية | Security Notes

⚠️ جميع المسارات محمية بـ login_required
⚠️ التحقق من الصلاحيات على كل عملية
⚠️ تحقق من CSRF على جميع الطلبات POST
⚠️ تشفير كلمات المرور على مستوى عالي
⚠️ حد أقصى لحجم الملفات
⚠️ التحقق من نوع الملف

---

**آخر تحديث:** يناير 2026
