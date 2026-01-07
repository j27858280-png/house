# 🚀 نشر House of Christ على الإنترنت

## 📍 المستودع الرسمي:
**GitHub Repository:** https://github.com/propack98-collab/House-of-Christ

## الطريقة الأسرع والأسهل: Render.com

### الخطوات:

#### 1️⃣ إنشاء حساب GitHub
```bash
# إنشاء مستودع جديد على GitHub
# ثم رفع الملفات:
git init
git add .
git commit -m "House of Christ - Medical System"
git remote add origin https://github.com/yourusername/house-of-christ.git
git push -u origin main
```

#### 2️⃣ الدخول إلى Render.com
- اذهب إلى: https://render.com
- اضغط Sign Up
- اختر GitHub للمصادقة

#### 3️⃣ نشر التطبيق
```
1. اضغط "New +"
2. اختر "Web Service"
3. اختر المستودع "house-of-christ"
4. ملء البيانات:
   - Name: house-of-christ
   - Environment: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: gunicorn run:app
5. اضغط "Create Web Service"
```

#### 4️⃣ إضافة متغيرات البيئة
```
في صفحة الإعدادات، أضف:
- SECRET_KEY: (اترك Render يولده تلقائياً)
- FLASK_ENV: production
```

#### 5️⃣ الانتظار والفتح
- سيستغرق 2-5 دقائق
- ستحصل على رابط مثل: `https://house-of-christ-xxxx.onrender.com`

---

## الطريقة 2: PythonAnywhere (أسهل)

### الخطوات:

#### 1️⃣ إنشاء حساب
- اذهب إلى: https://www.pythonanywhere.com
- اشترك بحساب مجاني

#### 2️⃣ رفع الملفات
```bash
# استخدم لوحة التحكم لرفع الملفات
# أو استخدم SFTP
```

#### 3️⃣ إنشاء تطبيق ويب
```
في لوحة التحكم:
1. Web → Add a new web app
2. Choose a Python version: 3.11
3. Choose a framework: Flask
4. Next steps سيعطيك الإعدادات
```

#### 4️⃣ تثبيت المتطلبات
```bash
mkvirtualenv --python=/usr/bin/python3.11 house-of-christ
pip install -r requirements.txt
```

#### 5️⃣ تشغيل التطبيق
```
في Web tab:
- Reload the web app
```

---

## بيانات الدخول المؤقتة:

| الدور | اسم المستخدم | كلمة المرور |
|------|-------------|-----------|
| Admin | admin | Jesus 2026 |
| Doctor | doctor | doctor123 |
| Nurse | nurse | nurse123 |

**⚠️ غير كلمات المرور بعد الدخول مباشرة!**

---

## الملفات المضافة للنشر:

✅ `Procfile` - تشغيل التطبيق
✅ `requirements.txt` - المتطلبات (محدث)
✅ `runtime.txt` - إصدار Python
✅ `render.yaml` - إعدادات Render
✅ `wsgi.py` - نقطة دخول WSGI
✅ `.gitignore` - الملفات المتجاهلة
✅ `.env.example` - متغيرات البيئة
✅ `DEPLOYMENT.md` - تعليمات مفصلة

---

## رابط الموقع النهائي:

بعد النشر، سيكون متاح على:
```
https://house-of-christ-xxxx.onrender.com
```

**🎉 تم النشر بنجاح!**
