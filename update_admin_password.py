"""
Update admin password to 'Jesus 2026'
"""
import os
import sys
from app import create_app, db
from app.models import User

def update_admin_password():
    app = create_app()
    
    with app.app_context():
        # البحث عن مستخدم الإدمين
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            # تحديث كلمة المرور
            admin.set_password('Jesus 2026')
            db.session.commit()
            print("✅ تم تحديث كلمة سر الإدمين بنجاح!")
            print("👤 Username: admin")
            print("🔐 Password: Jesus 2026")
        else:
            # إنشاء حساب إدمين جديد إذا لم يكن موجوداً
            admin = User(username='admin', email='admin@houseofchrist.com', role='admin', is_active=True)
            admin.set_password('Jesus 2026')
            db.session.add(admin)
            db.session.commit()
            print("✅ تم إنشاء حساب إدمين جديد!")
            print("👤 Username: admin")
            print("🔐 Password: Jesus 2026")

if __name__ == '__main__':
    update_admin_password()
