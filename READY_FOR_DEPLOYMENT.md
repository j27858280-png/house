# 🌐 نشر House of Christ على الإنترنت

## 📍 المستودع الرسمي:
**GitHub:** https://github.com/propack98-collab/House-of-Christ

## ✅ تم إعداد التطبيق للنشر!

جميع الملفات المطلوبة لنشر التطبيق على الإنترنت **جاهزة الآن**.

---

## 🚀 أسرع طريقة للنشر: Render.com (مجاني)

### الخطوات الأساسية:

1. **إنشاء حساب GitHub** (إذا لم يكن لديك)
   - اذهب إلى https://github.com
   - أنشئ مستودع جديد باسم `house-of-christ`

2. **رفع الملفات على GitHub**
   ```bash
   cd medical_records_system
   git init
   git add .
   git commit -m "House of Christ - Medical System"
   git remote add origin https://github.com/YOUR_USERNAME/house-of-christ.git
   git push -u origin main
   ```

3. **الدخول إلى Render.com**
   - اذهب إلى https://render.com
   - اضغط "Sign Up"
   - اختر "Continue with GitHub"

4. **نشر التطبيق**
   - في الصفحة الرئيسية، اضغط "New +"
   - اختر "Web Service"
   - اختر المستودع `house-of-christ`
   - ملء البيانات:
     ```
     Name: house-of-christ
     Environment: Python 3
     Build Command: pip install -r requirements.txt
     Start Command: gunicorn run:app
     ```
   - اضغط "Create Web Service"

5. **الانتظار (2-5 دقائق)**
   - ستحصل على رابط مثل: `https://house-of-christ-xxxx.onrender.com`

---

## 🔐 بيانات الدخول المؤقتة:

**حساب المسؤول:**
- Username: `admin`
- Password: `Jesus 2026`

**حساب الطبيب:**
- Username: `doctor`
- Password: `doctor123`

**حساب الممرضة:**
- Username: `nurse`
- Password: `nurse123`

⚠️ **غير جميع كلمات المرور بعد الدخول مباشرة!**

---

## 📋 الملفات المضافة للنشر:

| الملف | الوصف |
|-----|-------|
| `Procfile` | تعليمات تشغيل التطبيق |
| `requirements.txt` | المتطلبات المحدثة (مع gunicorn) |
| `runtime.txt` | إصدار Python (3.11.7) |
| `render.yaml` | إعدادات Render |
| `wsgi.py` | نقطة دخول WSGI |
| `.gitignore` | الملفات المتجاهلة |
| `.env.example` | متغيرات البيئة |
| `config_prod.py` | إعدادات الإنتاج |

---

## ⚙️ المتغيرات البيئية المهمة:

عند النشر على Render، أضف هذه المتغيرات:

```
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
DATABASE_URL=sqlite:///medical_records.db
```

---

## 🎯 بدائل أخرى للنشر:

### PythonAnywhere
- الموقع: https://www.pythonanywhere.com
- الأسهل للمبتدئين
- نسخة مجانية محدودة
- خوادم موثوقة جداً

### Railway
- الموقع: https://railway.app
- نسخة مجانية جيدة
- سهلة جداً

### Heroku (مدفوع الآن)
- كان مجاني سابقاً
- الآن يتطلب بطاقة ائتمان

---

## ✨ الميزات الجاهزة:

✅ إنشاء حسابات المستخدمين  
✅ إدارة الصلاحيات (Admin/Doctor/Nurse)  
✅ إنشاء وتحديث السجلات الطبية  
✅ تسجيل الزيارات مع التشخيص  
✅ رفع التقارير الطبية  
✅ حذف البيانات (للمسؤولين فقط)  
✅ واجهة جميلة وسهلة الاستخدام  
✅ دعم اللغة العربية  

---

## 📞 الدعم:

إذا واجهت أي مشكلة:

1. تحقق من ملف `DEPLOYMENT.md` للمزيد من التفاصيل
2. اقرأ تعليمات `DEPLOY_QUICK_START.md`
3. تأكد من أن جميع الملفات موجودة

---

## 🎉 تم الإعداد بنجاح!

**التطبيق جاهز الآن للنشر على الإنترنت! 🚀**

ابدأ بالخطوات أعلاه وستحصل على موقع متاح للجميع على الإنترنت.

**رابط الموقع النهائي:** `https://house-of-christ-xxxx.onrender.com`
