#!/usr/bin/env python3
"""
نظام فحص التثبيت | Installation Verification Script
يتحقق من صحة التثبيت والمتطلبات
"""

import sys
import os
import importlib

def check_python_version():
    """فحص إصدار Python"""
    if sys.version_info >= (3, 7):
        print("✅ Python Version:", sys.version.split()[0])
        return True
    else:
        print("❌ Python 3.7+ is required")
        return False

def check_requirements():
    """فحص المكتبات المطلوبة"""
    required = [
        'flask',
        'flask_sqlalchemy',
        'flask_login',
        'flask_wtf',
        'wtforms',
        'email_validator',
        'werkzeug'
    ]
    
    print("\n📦 Checking Required Packages:")
    all_installed = True
    
    for package in required:
        try:
            importlib.import_module(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - NOT INSTALLED")
            all_installed = False
    
    return all_installed

def check_file_structure():
    """فحص هيكل الملفات"""
    print("\n📁 Checking Project Structure:")
    
    required_files = [
        'run.py',
        'config.py',
        'requirements.txt',
        'app/__init__.py',
        'app/models.py',
        'app/forms.py',
        'app/routes.py',
        'app/templates/base.html',
        'app/templates/login.html',
        'app/templates/dashboard.html',
        'app/templates/admin_dashboard.html',
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - MISSING")
            all_exist = False
    
    return all_exist

def check_directories():
    """فحص المجلدات المهمة"""
    print("\n📂 Checking Directories:")
    
    directories = [
        'app',
        'app/templates',
        'app/static',
        'app/static/uploads'
    ]
    
    all_exist = True
    for directory in directories:
        if os.path.isdir(directory):
            print(f"  ✅ {directory}/")
        else:
            print(f"  ❌ {directory}/ - MISSING")
            all_exist = False
    
    return all_exist

def check_database():
    """فحص قاعدة البيانات"""
    print("\n🗄️  Database Check:")
    
    db_file = 'app/medical_records.db'
    if os.path.exists(db_file):
        size = os.path.getsize(db_file)
        print(f"  ✅ Database exists ({size} bytes)")
        return True
    else:
        print(f"  ℹ️  Database will be created on first run")
        return True

def main():
    """الدالة الرئيسية للفحص"""
    print("=" * 50)
    print("🏥 House of Christ - Installation Check")
    print("=" * 50)
    
    results = {
        'Python Version': check_python_version(),
        'Requirements': check_requirements(),
        'File Structure': check_file_structure(),
        'Directories': check_directories(),
        'Database': check_database(),
    }
    
    print("\n" + "=" * 50)
    print("📊 Summary:")
    print("=" * 50)
    
    for check, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✅ All checks passed! System is ready to run.")
        print("\n🚀 To start the application, run:")
        print("   python run.py")
        print("\n🌐 Then open your browser to:")
        print("   http://localhost:5000")
        print("\n📝 Login with:")
        print("   Username: admin")
        print("   Password: admin123")
    else:
        print("❌ Some checks failed. Please install missing dependencies:")
        print("   pip install -r requirements.txt")
    print("=" * 50)
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
