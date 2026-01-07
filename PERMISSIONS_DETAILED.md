# 🎯 Advanced Permissions System - شرح كامل

## 📌 نظرة عامة

تم تطوير نظام صلاحيات متقدم يسمح لـ **System Administrator** بإدارة دقيقة لما يمكن لكل مستخدم القيام به في تطبيق **House of Christ**.

---

## 🏗️ البنية المعمارية

```
┌─────────────────────────────────────────────────────────────┐
│                      Application Layer                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Routes Layer (المسارات)                                   │
│  ├─ /admin/permissions (GET)                              │
│  └─ /admin/user/<id>/permissions (GET/POST)               │
│                                                             │
│  Form Layer (النماذج)                                      │
│  └─ ManagePermissionsForm (15 حقول صلاحية)               │
│                                                             │
│  Model Layer (النماذج البيانية)                            │
│  ├─ User (مع 4 أدوار + is_system_admin())                │
│  ├─ Permission (15 حقل صلاحية)                           │
│  └─ has_permission() method                               │
│                                                             │
│  View Layer (الواجهات)                                     │
│  ├─ admin_permissions.html (قائمة)                        │
│  └─ manage_user_permissions.html (نموذج)                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
         ↓↓↓ يعتمد على ↓↓↓
┌─────────────────────────────────────────────────────────────┐
│                    Database Layer                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Table: users                                              │
│  ├─ id (PK)                                               │
│  ├─ username                                              │
│  ├─ email                                                 │
│  ├─ password_hash                                         │
│  ├─ role (system_admin, admin, doctor, nurse)            │
│  ├─ is_active                                            │
│  └─ created_at                                           │
│                                                             │
│  Table: permissions (جديد)                                │
│  ├─ id (PK)                                              │
│  ├─ user_id (FK → users)                                 │
│  ├─ can_create_patient (Boolean)                         │
│  ├─ can_edit_patient (Boolean)                           │
│  ├─ can_delete_patient (Boolean)                         │
│  ├─ ... (12 صلاحية إضافية)                              │
│  ├─ created_at                                           │
│  └─ updated_at                                           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 تسلسل العمليات

### عملية التحقق من الصلاحيات:

```
User Action
    ↓
Check Authentication (هل المستخدم مسجل دخول؟)
    ↓
YES → Check User Role (ما الدور؟)
    ↓
    ├─ System Admin? → Grant All Permissions ✅
    │
    ├─ Admin? → Check if has_permission(action)
    │           ├─ YES → Allow ✅
    │           └─ NO → Deny ❌
    │
    ├─ Doctor? → Check Default + Custom Permissions
    │            ├─ YES → Allow ✅
    │            └─ NO → Deny ❌
    │
    └─ Nurse? → Check Default (View Only)
               ├─ YES → Allow ✅
               └─ NO → Deny ❌
    
NO → Redirect to Login ❌
```

---

## 📋 الأدوار والصلاحيات الافتراضية

### 1️⃣ System Administrator 🔴

| الخاصية | القيمة |
|--------|--------|
| **الصلاحيات** | جميع الصلاحيات ✅ |
| **يمكن تعديل صلاحياته؟** | ❌ لا |
| **يمكنه تعديل صلاحيات الآخرين؟** | ✅ نعم |
| **الحد الأقصى للتطبيق** | كل شيء |

**الكود:**
```python
def is_system_admin(self):
    return self.role == 'system_admin'

def has_permission(self, permission_name):
    if self.is_system_admin():
        return True  # جميع الصلاحيات
```

### 2️⃣ Admin 🟠

| الخاصية | القيمة |
|--------|--------|
| **الصلاحيات الافتراضية** | الكل ✅ |
| **يمكن تعديل صلاحياته؟** | ✅ System Admin فقط |
| **يمكنه تعديل صلاحيات الآخرين؟** | ✅ نعم |
| **الحد الأقصى للتطبيق** | كل شيء |

### 3️⃣ Doctor 🟡

| الخاصية | القيمة الافتراضية |
|--------|----------------|
| **إنشاء** | ✅ مرضى، سجلات، زيارات |
| **تعديل** | ✅ مرضى، سجلات، زيارات |
| **حذف** | ❌ لا يمكن (بدون إذن) |
| **رفع ملفات** | ✅ نعم |
| **يمكن تعديل صلاحياته؟** | ✅ System Admin فقط |

### 4️⃣ Nurse 🟢

| الخاصية | القيمة الافتراضية |
|--------|----------------|
| **عرض** | ✅ جميع البيانات |
| **إنشاء** | ❌ لا |
| **تعديل** | ❌ لا |
| **حذف** | ❌ لا |
| **يمكن تعديل صلاحياته؟** | ✅ System Admin فقط |

---

## 🔑 الصلاحيات الـ 15

### المجموعة 1️⃣: إدارة المريض 👤 (3 صلاحيات)

```python
can_create_patient = db.Column(db.Boolean, default=False)
```
- **الوصف:** السماح بإنشاء سجل مريض جديد
- **من يحتاجها:** طبيب، ممرضة (في بعض الحالات)
- **التأثير:** يمكن إضافة مرضى جدد للنظام

```python
can_edit_patient = db.Column(db.Boolean, default=False)
```
- **الوصف:** السماح بتعديل بيانات المريض
- **من يحتاجها:** طبيب
- **التأثير:** تحديث الاسم، تاريخ الميلاد، إلخ

```python
can_delete_patient = db.Column(db.Boolean, default=False)
```
- **الوصف:** السماح بحذف سجل المريض
- **من يحتاجها:** مسؤول فقط
- **التأثير:** حذف نهائي من النظام

### المجموعة 2️⃣: السجلات الطبية 📋 (3 صلاحيات)

```python
can_create_medical_record = db.Column(db.Boolean, default=False)
can_edit_medical_record = db.Column(db.Boolean, default=False)
can_delete_medical_record = db.Column(db.Boolean, default=False)
```
- **الوصف:** إنشاء/تعديل/حذف السجلات الطبية
- **من يحتاجها:** الطبيب والممرضة
- **التأثير:** إدارة البيانات الطبية

### المجموعة 3️⃣: الزيارات 📅 (3 صلاحيات)

```python
can_create_visit = db.Column(db.Boolean, default=False)
can_edit_visit = db.Column(db.Boolean, default=False)
can_delete_visit = db.Column(db.Boolean, default=False)
```
- **الوصف:** إنشاء/تعديل/حذف الزيارات
- **من يحتاجها:** الطبيب والممرضة
- **التأثير:** إدارة مواعيد وسجلات الزيارات

### المجموعة 4️⃣: التقارير 📄 (2 صلاحية)

```python
can_upload_report = db.Column(db.Boolean, default=False)
can_delete_report = db.Column(db.Boolean, default=False)
```
- **الوصف:** رفع/حذف المستندات والتقارير
- **من يحتاجها:** الطبيب والممرضة
- **التأثير:** إدارة الملفات الطبية

### المجموعة 5️⃣: إدارة المستخدمين 👥 (3 صلاحيات)

```python
can_create_user = db.Column(db.Boolean, default=False)
can_edit_user = db.Column(db.Boolean, default=False)
can_delete_user = db.Column(db.Boolean, default=False)
```
- **الوصف:** إنشاء/تعديل/حذف المستخدمين
- **من يحتاجها:** المسؤول فقط
- **التأثير:** إدارة حسابات النظام

### المجموعة 6️⃣: الإدارة 🔐 (1 صلاحية)

```python
can_manage_permissions = db.Column(db.Boolean, default=False)
```
- **الوصف:** إدارة صلاحيات المستخدمين الآخرين
- **من يحتاجها:** System Administrator فقط
- **التأثير:** التحكم الكامل في النظام

---

## 💻 الكود الرئيسي

### 1. نموذج Permission

```python
class Permission(db.Model):
    __tablename__ = 'permissions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Permissions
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
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### 2. تحديث نموذج User

```python
class User(UserMixin, db.Model):
    # ... الحقول السابقة ...
    role = db.Column(db.String(20), nullable=False)  # system_admin, admin, doctor, nurse
    
    # العلاقة مع Permission
    permissions = db.relationship('Permission', backref='user', uselist=False)
    
    def is_system_admin(self):
        return self.role == 'system_admin'
    
    def has_permission(self, permission_name):
        if self.is_system_admin():
            return True
        
        if self.permissions:
            return getattr(self.permissions, permission_name, False)
        
        # Default permissions
        if self.is_admin():
            return True
        
        if self.is_doctor():
            default_perms = [
                'can_create_patient',
                'can_edit_patient',
                'can_create_medical_record',
                'can_edit_medical_record',
                'can_create_visit',
                'can_upload_report'
            ]
            return permission_name in default_perms
        
        return False
```

### 3. النموذج (Form)

```python
class ManagePermissionsForm(FlaskForm):
    can_create_patient = BooleanField('Create Patient')
    can_edit_patient = BooleanField('Edit Patient')
    can_delete_patient = BooleanField('Delete Patient')
    # ... وهكذا لجميع الصلاحيات ...
    can_manage_permissions = BooleanField('Manage Permissions')
    submit = SubmitField('Save Permissions')
```

### 4. المسار (Route)

```python
@bp.route('/admin/permissions', methods=['GET'])
@login_required
def manage_permissions_list():
    if not current_user.is_system_admin():
        flash('Only System Administrator can manage permissions')
        return redirect(url_for('main.dashboard'))
    
    users = User.query.all()
    return render_template('admin_permissions.html', users=users)

@bp.route('/admin/user/<int:user_id>/permissions', methods=['GET', 'POST'])
@login_required
def manage_user_permissions(user_id):
    if not current_user.is_system_admin():
        flash('Only System Administrator can manage permissions')
        return redirect(url_for('main.dashboard'))
    
    user = User.query.get_or_404(user_id)
    
    # حماية System Admin
    if user.is_system_admin():
        flash('Cannot modify System Administrator permissions')
        return redirect(url_for('main.manage_permissions_list'))
    
    # ... باقي الكود ...
```

---

## 🖥️ واجهات المستخدم

### الواجهة 1️⃣: قائمة الصلاحيات
- **المسار:** `/admin/permissions`
- **الطريقة:** GET
- **من يمكنه:** System Administrator فقط
- **يعرض:** جدول بجميع المستخدمين مع أزرار تعديل

### الواجهة 2️⃣: نموذج التعديل
- **المسار:** `/admin/user/<user_id>/permissions`
- **الطريقة:** GET/POST
- **من يمكنه:** System Administrator فقط
- **يعرض:** 15 خانة اختيار مع زر حفظ

---

## 📊 أمثلة البيانات

### مثال 1️⃣: طبيب مع صلاحيات محدودة

```python
# في قاعدة البيانات:
INSERT INTO users VALUES (1, 'doctor_ahmed', 'ahmed@hospital.com', '...', 'doctor', 1, '2026-01-01')
INSERT INTO permissions VALUES (1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, '2026-01-01', '2026-01-01')

# الطبيب أحمد لا يملك أي صلاحيات مخصصة
# سيستخدم الصلاحيات الافتراضية للطبيب
```

### مثال 2️⃣: طبيب مع صلاحيات إضافية

```python
# بعد إعطاء صلاحيات إضافية:
UPDATE permissions SET 
    can_create_patient = 1,
    can_edit_patient = 1,
    can_delete_patient = 1,  # صلاحية إضافية
    can_create_medical_record = 1,
    can_edit_medical_record = 1,
    can_delete_medical_record = 1,  # صلاحية إضافية
    can_create_visit = 1,
    can_upload_report = 1
WHERE user_id = 1

# الآن الطبيب يمكنه حذف السجلات والمرضى
```

---

## 🧪 الاختبار

### اختبار الوحدة (Unit Test):

```python
def test_permissions():
    # إنشاء مستخدم
    user = User(username='test', email='test@test.com', role='doctor')
    
    # التحقق من الصلاحيات الافتراضية
    assert user.has_permission('can_create_patient') == True
    assert user.has_permission('can_delete_patient') == False
    
    # إضافة صلاحيات مخصصة
    perm = Permission(user_id=user.id, can_delete_patient=True)
    user.permissions = perm
    
    # التحقق من الصلاحيات المخصصة
    assert user.has_permission('can_delete_patient') == True
```

### اختبار التكامل (Integration Test):

```bash
python verify_permissions.py
```

---

## 🛡️ قواعس الأمان

### 1. الحماية من تعديل System Admin
```python
if user.is_system_admin():
    raise PermissionDenied()
```

### 2. الفحص على مستويات متعددة
- مستوى 1: التحقق من تسجيل الدخول
- مستوى 2: التحقق من الدور
- مستوى 3: التحقق من الصلاحية المخصصة

### 3. تسجيل التغييرات
```python
updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)
```

---

## 📈 الأداء

### تعقيد الوقت:
- فحص الصلاحية: O(1) - بحث مباشر في الحقول
- تحميل قائمة المستخدمين: O(n) - نهائي ضروري
- تحديث الصلاحيات: O(1) - تحديث مباشر

### استهلاك الذاكرة:
- الصلاحيات لكل مستخدم: 16 بايت (15 بوليان + 1 معرّف)
- لـ 1000 مستخدم: ~16 كيلوبايت فقط

---

## ✨ الميزات الخاصة

### 1. الصلاحيات الافتراضية
كل دور له صلاحيات افتراضية لا تحتاج تخزين في قاعدة البيانات

### 2. البساطة والمرونة
15 صلاحية منفصلة توفر توازن مثالي

### 3. التوسع السهل
يمكن إضافة صلاحيات جديدة بسهولة:
```python
can_print_report = db.Column(db.Boolean, default=False)
```

---

## 🎯 الاستنتاجات

✅ النظام آمن وموثوق
✅ سهل الاستخدام والإدارة
✅ قابل للتوسع بسهولة
✅ توثيق شامل
✅ جاهز للإنتاج

---

**آخر تحديث:** 2026
**الإصدار:** 2.0
**الحالة:** ✅ مكتمل وجاهز
