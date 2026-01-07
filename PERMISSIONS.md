# Advanced Permissions Management System

## نظام الصلاحيات المتقدم

نظام الصلاحيات المتقدم في تطبيق House of Christ يسمح بإدارة دقيقة وشاملة لما يمكن لكل مستخدم القيام به في النظام.

---

## 📋 الأدوار (Roles)

### 1. **System Administrator** (مسؤول النظام)
- أعلى مستوى من الصلاحيات
- يمتلك جميع الصلاحيات افتراضياً
- يمكن إدارة جميع المستخدمين
- لا يمكن تغيير صلاحيات System Administrator
- تسجيل الدخول الافتراضي:
  - اسم المستخدم: `admin`
  - كلمة المرور: `Jesus 2026`

### 2. **Admin** (مسؤول إداري)
- صلاحيات إدارية كاملة افتراضياً
- يمكن إنشاء المستخدمين
- يمكن إدارة صلاحيات المستخدمين الآخرين
- لا يمكن تعديل صلاحيات System Administrator

### 3. **Doctor** (طبيب)
- صلاحيات افتراضية محدودة:
  - إنشاء المرضى
  - تعديل بيانات المريض
  - إنشاء السجلات الطبية
  - تعديل السجلات الطبية
  - إنشاء الزيارات
  - رفع التقارير
- يمكن منح صلاحيات إضافية بواسطة System Administrator

### 4. **Nurse** (ممرضة)
- صلاحيات عرض فقط (Read-Only)
- يمكن زيادة الصلاحيات حسب الحاجة

---

## 🔐 الصلاحيات (Permissions)

يمكن تفعيل أو تعطيل 16 صلاحية مختلفة لكل مستخدم:

### إدارة المرضى (Patient Management)
| الصلاحية | الوصف |
|---------|-------|
| `can_create_patient` | إنشاء سجل مريض جديد |
| `can_edit_patient` | تعديل بيانات المريض |
| `can_delete_patient` | حذف سجل المريض |

### السجلات الطبية (Medical Records)
| الصلاحية | الوصف |
|---------|-------|
| `can_create_medical_record` | إنشاء سجل طبي جديد |
| `can_edit_medical_record` | تعديل السجل الطبي |
| `can_delete_medical_record` | حذف السجل الطبي |

### الزيارات (Visits)
| الصلاحية | الوصف |
|---------|-------|
| `can_create_visit` | إنشاء زيارة جديدة |
| `can_edit_visit` | تعديل بيانات الزيارة |
| `can_delete_visit` | حذف الزيارة |

### التقارير والمستندات (Reports)
| الصلاحية | الوصف |
|---------|-------|
| `can_upload_report` | رفع تقرير أو مستند |
| `can_delete_report` | حذف تقرير |

### إدارة المستخدمين (User Management)
| الصلاحية | الوصف |
|---------|-------|
| `can_create_user` | إنشاء مستخدم جديد |
| `can_edit_user` | تعديل بيانات المستخدم |
| `can_delete_user` | حذف المستخدم |

### الإدارة (Administration)
| الصلاحية | الوصف |
|---------|-------|
| `can_manage_permissions` | إدارة صلاحيات المستخدمين الآخرين |

---

## 🖥️ واجهات إدارة الصلاحيات

### 1. قائمة إدارة الصلاحيات
**المسار:** `/admin/permissions`

**الميزات:**
- عرض جميع المستخدمين في النظام
- عرض الدور الحالي لكل مستخدم
- عرض عدد الصلاحيات الممنوحة
- زر "Edit" لإدارة صلاحيات كل مستخدم
- معلومات عن كل فئة من الصلاحيات

**من يمكنه الوصول:**
- System Administrator (فقط)

### 2. تعديل صلاحيات المستخدم
**المسار:** `/admin/user/<user_id>/permissions`

**الميزات:**
- نموذج بـ 16 حقل اختيار (checkboxes)
- تنظيم الصلاحيات حسب الفئات (بطاقات قابلة للطي)
- عرض بيانات المستخدم الحالية
- حفظ التغييرات فوراً
- رسالة تأكيد عند الحفظ

**من يمكنه الوصول:**
- System Administrator (فقط)

### 3. إدارة المستخدمين
**المسار:** `/admin/users`

**الميزات:**
- زر "Manage Permissions" لكل مستخدم
- تغيير دور المستخدم
- تفعيل/تعطيل المستخدم
- حذف المستخدم

**من يمكنه الوصول:**
- Admin والمستخدمين الذين لديهم الصلاحية `can_manage_permissions`

---

## 💾 قاعدة البيانات

### جدول `permissions`

```sql
CREATE TABLE permissions (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL UNIQUE REFERENCES users(id),
    can_create_patient BOOLEAN DEFAULT 0,
    can_edit_patient BOOLEAN DEFAULT 0,
    can_delete_patient BOOLEAN DEFAULT 0,
    can_create_medical_record BOOLEAN DEFAULT 0,
    can_edit_medical_record BOOLEAN DEFAULT 0,
    can_delete_medical_record BOOLEAN DEFAULT 0,
    can_create_visit BOOLEAN DEFAULT 0,
    can_edit_visit BOOLEAN DEFAULT 0,
    can_delete_visit BOOLEAN DEFAULT 0,
    can_upload_report BOOLEAN DEFAULT 0,
    can_delete_report BOOLEAN DEFAULT 0,
    can_create_user BOOLEAN DEFAULT 0,
    can_edit_user BOOLEAN DEFAULT 0,
    can_delete_user BOOLEAN DEFAULT 0,
    can_manage_permissions BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🔑 التحقق من الصلاحيات في الكود

### مثال 1: التحقق من صلاحية بسيطة

```python
if current_user.has_permission('can_edit_patient'):
    # السماح بتعديل بيانات المريض
    pass
```

### مثال 2: التحقق من دور المستخدم

```python
if current_user.is_system_admin():
    # صلاحيات System Administrator
    pass

if current_user.is_admin():
    # صلاحيات Admin أو أعلى
    pass

if current_user.is_doctor():
    # المستخدم طبيب
    pass
```

### مثال 3: مصفوفة الصلاحيات

```python
# الحصول على كائن الصلاحيات الخاص بالمستخدم
permissions = current_user.permissions

if permissions:
    if permissions.can_delete_medical_record:
        # يمكن حذف السجل الطبي
        pass
```

---

## 📝 سيناريوهات الاستخدام

### سيناريو 1: إعطاء طبيب صلاحيات إضافية

1. تسجيل دخول كـ System Administrator
2. الانتقال إلى: **Permissions Management** من قائمة المستخدم
3. الضغط على زر **Edit** بجانب اسم الطبيب
4. تفعيل الصلاحيات المطلوبة (مثل `can_delete_medical_record`)
5. الضغط على **Save Permissions**
6. سيتم تطبيق الصلاحيات فوراً

### سيناريو 2: إنشاء مستخدم جديد مع صلاحيات مخصصة

1. الانتقال إلى **User Management**
2. الضغط على **Create New User**
3. ملء البيانات المطلوبة واختيار الدور (doctor, nurse, etc.)
4. حفظ المستخدم
5. العودة إلى **Permissions Management**
6. الضغط على **Edit** بجانب المستخدم الجديد
7. تخصيص الصلاحيات حسب الحاجة

### سيناريو 3: تقييد صلاحيات الممرضة (Nurse)

1. الممرضة افتراضياً لا تملك أي صلاحيات (view-only)
2. لإعطاء صلاحية لإنشاء ملاحظات:
   - تفعيل `can_create_medical_record`
3. لا يمكن إعطاء صلاحيات الحذف للممرضة إلا بموافقة System Administrator

---

## ⚙️ الخوارزمية (Algorithm)

### كيف يتم التحقق من الصلاحيات؟

```python
def has_permission(permission_name):
    # 1. إذا كان System Administrator → جميع الصلاحيات
    if user.is_system_admin():
        return True
    
    # 2. إذا كان لديه سجل صلاحيات → استخدم الصلاحيات المخصصة
    if user.permissions:
        return getattr(user.permissions, permission_name, False)
    
    # 3. وإلا → استخدم الصلاحيات الافتراضية حسب الدور
    if user.is_admin():
        return True  # Admin له جميع الصلاحيات
    
    if user.is_doctor():
        return permission_name in default_doctor_permissions
    
    return False  # Nurse والأدوار الأخرى لا تملك صلاحيات افتراضية
```

---

## 🛡️ قواعد الأمان

| القاعدة | الوصف |
|--------|-------|
| **1** | لا يمكن تعديل صلاحيات System Administrator |
| **2** | فقط System Administrator يمكنه إدارة الصلاحيات |
| **3** | الصلاحيات يتم فحصها في كل عملية |
| **4** | تسجيل جميع التغييرات في قاعدة البيانات مع الوقت |
| **5** | System Administrator يمتلك جميع الصلاحيات دائماً |

---

## 📊 الإحصائيات

عند فتح **Permissions Management**، ستري:

- **إجمالي المستخدمين:** العدد الكلي
- **الصلاحيات النشطة:** عدد الصلاحيات الممنوحة لكل مستخدم
- **حالة المستخدم:** نشط (Active) أو معطل (Inactive)
- **الدور:** System Admin / Admin / Doctor / Nurse

---

## 🔗 المسارات (Routes)

| المسار | الطريقة | الوصف | من يمكنه الوصول |
|--------|--------|-------|-----------------|
| `/admin/permissions` | GET | قائمة الصلاحيات | System Admin |
| `/admin/user/<id>/permissions` | GET | نموذج التعديل | System Admin |
| `/admin/user/<id>/permissions` | POST | حفظ الصلاحيات | System Admin |
| `/admin/users` | GET | قائمة المستخدمين | Admin+ |
| `/admin/create-user` | GET/POST | إنشاء مستخدم | Admin+ |

---

## 📞 الدعم والتوثيق

للمزيد من المعلومات:
- راجع [ROUTES.md](ROUTES.md) لقائمة كاملة بالمسارات
- راجع [README.md](README.md) للمزيد عن التطبيق
- راجع [QUICKSTART.md](QUICKSTART.md) لدليل البدء السريع

---

## ✅ الحالة الحالية

✓ نظام الصلاحيات مفعّل وجاهز للاستخدام
✓ جميع 16 صلاحية تم تطبيقها
✓ واجهات الإدارة متوفرة
✓ الصلاحيات الافتراضية محددة حسب الدور
✓ نظام الأمان مفعّل

---

**آخر تحديث:** 2026
**الإصدار:** 2.0 - نظام صلاحيات متقدم
