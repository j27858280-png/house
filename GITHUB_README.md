# 🏥 House of Christ - Medical Records Management System

## 📍 المستودع الرسمي
- **GitHub:** https://github.com/propack98-collab/House-of-Christ
- **Live Demo:** https://house-of-christ-xxxx.onrender.com

---

## 📋 نظرة عامة

House of Christ هو نظام متقدم لإدارة السجلات الطبية والمرضى، مصمم للمستشفيات والعيادات الطبية.

**اللغة:** العربية 🇸🇦  
**التقنيات:** Flask, SQLAlchemy, Bootstrap  
**الإصدار:** 1.0  
**آخر تحديث:** يناير 2026  

---

## ✨ الميزات الرئيسية

### 🔐 نظام الأمان
- ✅ مصادقة آمنة للمستخدمين
- ✅ إدارة الصلاحيات المتقدمة
- ✅ حماية ضد الهجمات الشائعة

### 👥 إدارة المستخدمين
- ✅ ثلاث أدوار: Admin, Doctor, Nurse
- ✅ إنشاء وحذف الحسابات (للمسؤول)
- ✅ تغيير الأدوار والصلاحيات

### 🏥 إدارة المرضى
- ✅ إنشاء ملف شامل للمريض
- ✅ تتبع البيانات الشخصية والطبية
- ✅ جهات الاتصال الطوارئ

### 📋 السجلات الطبية
- ✅ إنشاء وتحديث السجلات
- ✅ تسجيل التشخيص والعلاجات
- ✅ قائمة الأدوية والحساسيات
- ✅ الأمراض المزمنة والملاحظات

### 📅 الزيارات
- ✅ تسجيل زيارات المريض
- ✅ تاريخ وتوقيت الزيارة
- ✅ التشخيص والعلاج المقترح
- ✅ ملاحظات طبية

### 📄 التقارير الطبية
- ✅ رفع التقارير الطبية
- ✅ دعم ملفات PDF و DOC
- ✅ تحميل وحذف التقارير
- ✅ تصنيف التقارير (Lab, X-Ray, CT, MRI, إلخ)

---

## 🎯 الأدوار والصلاحيات

### 👨‍💼 Admin (مسؤول النظام)
- ✅ إنشاء حسابات المستخدمين
- ✅ إدارة الصلاحيات
- ✅ تعديل وحذف أي بيانات
- ✅ إدارة شاملة للنظام

### 👨‍⚕️ Doctor (الطبيب)
- ✅ إنشاء ملفات المرضى
- ✅ إضافة السجلات الطبية
- ✅ تسجيل الزيارات
- ✅ رفع التقارير

### 👩‍⚕️ Nurse (الممرضة)
- ✅ عرض البيانات
- ✅ مساعدة في إدارة السجلات
- ✅ تحديث المعلومات الأساسية

---

## 🚀 البدء السريع

### المتطلبات
- Python 3.8+
- pip
- Git

### التثبيت المحلي
```bash
# استنساخ المستودع
git clone https://github.com/propack98-collab/House-of-Christ.git
cd House-of-Christ

# إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل التطبيق
python run.py
```

### الوصول
- العنوان: `http://localhost:5000`
- Username: `admin`
- Password: `Jesus 2026`

---

## 📦 بنية المشروع

```
House-of-Christ/
├── app/
│   ├── __init__.py
│   ├── models.py           # نماذج قاعدة البيانات
│   ├── forms.py            # نماذج Flask-WTF
│   ├── routes.py           # المسارات والتحكم
│   ├── static/
│   │   ├── css/           # ملفات CSS
│   │   └── uploads/       # الملفات المرفوعة
│   └── templates/         # قوالب HTML
├── requirements.txt       # المتطلبات
├── run.py                # نقطة الدخول
├── config.py             # الإعدادات
├── Procfile              # للنشر على Heroku
├── render.yaml           # للنشر على Render
└── README.md             # هذا الملف
```

---

## 🌐 النشر على الإنترنت

### Render.com (الموصى به)
1. انتقل إلى https://render.com
2. قم بربط GitHub الخاص بك
3. اختر هذا المستودع
4. اتبع الخطوات التلقائية

### PythonAnywhere
1. انتقل إلى https://www.pythonanywhere.com
2. اتبع تعليمات النشر في `DEPLOYMENT.md`

### Railway
1. انتقل إلى https://railway.app
2. ربط GitHub والنشر التلقائي

---

## 🔐 بيانات الدخول الافتراضية

| الدور | Username | Password |
|------|----------|----------|
| Admin | admin | Jesus 2026 |
| Doctor | doctor | doctor123 |
| Nurse | nurse | nurse123 |

**⚠️ غير جميع كلمات المرور بعد الدخول الأول!**

---

## 📚 الوثائق

- [DEPLOY_QUICK_START.md](DEPLOY_QUICK_START.md) - دليل النشر السريع
- [DEPLOYMENT.md](DEPLOYMENT.md) - تعليمات النشر المفصلة
- [ADMIN_FEATURES.md](ADMIN_FEATURES.md) - ميزات الإدمين
- [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md) - قائمة الإطلاق

---

## 🛠️ التقنيات المستخدمة

- **Backend:** Flask 2.3.0
- **Database:** SQLAlchemy
- **Authentication:** Flask-Login
- **Forms:** Flask-WTF
- **Frontend:** Bootstrap 5.3
- **Validation:** WTForms, email-validator

---

## 📋 المتطلبات

```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
Flask-Login==0.6.2
Flask-WTF==1.1.1
WTForms==3.0.1
email-validator==2.0.0
Werkzeug==2.3.0
gunicorn==21.2.0
python-dotenv==1.0.0
```

---

## 📝 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام التعليمي والتجاري.

---

## 📞 التواصل والدعم

للمزيد من المعلومات أو الدعم الفني:
- GitHub Issues: https://github.com/propack98-collab/House-of-Christ/issues
- البريد الإلكتروني: support@houseofchrist.com

---

## 🙏 شكر خاص

شكر لجميع المساهمين والمطورين الذين ساهموا في هذا المشروع.

---

**© 2026 House of Christ Management System. All rights reserved.**

Made with ❤️ by the development team
