import os
from app import create_app, db

# إنشاء التطبيق
app = create_app()

if __name__ == '__main__':
    # إنشاء جداول قاعدة البيانات
    with app.app_context():
        db.create_all()
    
    # الحصول على المنفذ من متغيرات البيئة أو استخدام 5000 افتراضياً
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    # تشغيل التطبيق
    app.run(debug=debug, host='0.0.0.0', port=port)
