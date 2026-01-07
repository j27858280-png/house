# House of Christ - نشر على الإنترنت

## الخطوات المطلوبة للنشر:

### 1. استخدام Render.com (الأسهل والمجاني)

#### الخطوة 1: إعداد مستودع Git
```bash
cd medical_records_system
git init
git add .
git commit -m "Initial commit - House of Christ"
```

#### الخطوة 2: إنشاء حساب على Render
1. اذهب إلى https://render.com
2. اشترك بحساب جديد (يمكنك استخدام GitHub)

#### الخطوة 3: إنشاء Web Service
1. في لوحة التحكم، اضغط "New +"
2. اختر "Web Service"
3. اربط مستودع GitHub الخاص بك
4. ملء البيانات:
   - **Name:** house-of-christ
   - **Environment:** Python 3
   - **Build Command:** pip install -r requirements.txt
   - **Start Command:** gunicorn run:app
5. أضف المتغيرات البيئية:
   - KEY: `SECRET_KEY` → VALUE: `your-secret-key-here` (احفظ مفتاح طويل عشوائي)
   - KEY: `DATABASE_URL` → VALUE: اترك فارغة (سيستخدم SQLite)

#### الخطوة 4: الانتظار والتحقق
- Render سيبدأ بناء التطبيق تلقائياً
- بعد انتهاء البناء، ستحصل على رابط مثل: `https://house-of-christ-xxxx.onrender.com`

---

### 2. استخدام PythonAnywhere (بديل سهل)

#### الخطوة 1: إنشاء حساب
1. اذهب إلى https://www.pythonanywhere.com
2. اشترك بحساب مجاني

#### الخطوة 2: رفع الملفات
1. استخدم الكونسول لتحميل الملفات
2. أو استخدم SFTP

#### الخطوة 3: إعداد تطبيق Flask
1. في لوحة التحكم، اضغط "Add a new web app"
2. اختر Python 3.x ثم Flask
3. استكمل الإعداد

#### الخطوة 4: إعدادات الويب
1. عدّل ملف WSGI:
```python
import sys
path = '/home/yourusername/house_of_christ'
if path not in sys.path:
    sys.path.append(path)

from run import app as application
```

2. في قسم Virtual env، أنشئ بيئة وثبت المتطلبات:
```bash
pip install -r requirements.txt
```

3. أعد تحميل التطبيق

---

### 3. استخدام Railway.app

#### الخطوة 1: إنشاء حساب
1. اذهب إلى https://railway.app
2. اشترك باستخدام GitHub

#### الخطوة 2: النشر
1. اضغط "New Project"
2. اختر "Deploy from GitHub"
3. اختر مستودعك
4. Railway سيكتشف تلقائياً أنه مشروع Python

#### الخطوة 3: المتغيرات البيئية
في إعدادات المشروع:
- `SECRET_KEY`: مفتاح سري قوي
- `FLASK_ENV`: production

---

## بيانات الدخول الافتراضية للاختبار:

**المسؤول الأول (Admin):**
- Username: `admin`
- Password: `Jesus 2026`

**طبيب:**
- Username: `doctor`
- Password: `doctor123`

**ممرضة:**
- Username: `nurse`
- Password: `nurse123`

---

## ملاحظات الأمان الهامة ⚠️

قبل النشر على الإنترنت:

1. **غير SECRET_KEY** إلى قيمة عشوائية قوية:
```python
import secrets
print(secrets.token_hex(32))
```

2. **استخدم قاعدة بيانات احترافية** (PostgreSQL بدلاً من SQLite):
   - Render توفر PostgreSQL مجاني
   - استخدم رابط الاتصال في DATABASE_URL

3. **عطّل DEBUG mode:**
```python
app.run(debug=False)
```

4. **استخدم HTTPS فقط:**
   - جميع المنصات المذكورة توفر HTTPS مجاني

5. **قم بتأمين كلمات مرور الحسابات:**
   - غير جميع كلمات المرور الافتراضية بعد الدخول

---

## الملفات المضافة للنشر:
- ✅ `Procfile` - لتشغيل التطبيق على Heroku/Render
- ✅ `requirements.txt` - تحديث مع gunicorn
- ✅ `config_prod.py` - إعدادات الإنتاج

---

## الرابط النهائي:
بعد النشر، سيكون الموقع متاح على رابط مثل:
- `https://house-of-christ-xxxx.onrender.com` (Render)
- `https://yourusername.pythonanywhere.com` (PythonAnywhere)
- `https://yourapp.up.railway.app` (Railway)

**تم النشر بنجاح! 🚀**
