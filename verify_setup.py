"""
Application Startup Verification Script

This script verifies that all components of HRMS are set up correctly.
Run this file before running the main application to ensure everything is working.

Usage:
    python verify_setup.py
"""

import os
import sys

print("=" * 70)
print("HRMS FLASK APPLICATION - STARTUP VERIFICATION")
print("=" * 70)
print()

# Check 1: Python Version
print("✓ Checking Python version...")
python_version = sys.version
print(f"  Python: {python_version.split()[0]}")
print()

# Check 2: Required Directories
print("✓ Checking project structure...")
required_dirs = [
    'app',
    'app/static',
    'app/static/css',
    'app/static/js',
    'app/templates',
    'instance'
]

all_dirs_exist = True
for dir_path in required_dirs:
    if os.path.exists(dir_path):
        print(f"  ✓ {dir_path}/")
    else:
        print(f"  ✗ {dir_path}/ - MISSING!")
        all_dirs_exist = False

print()

# Check 3: Required Files
print("✓ Checking required files...")
required_files = [
    'run.py',
    'requirements.txt',
    'README.md',
    'QUICKSTART.md',
    '.gitignore',
    'app/__init__.py',
    'app/models.py',
    'app/routes.py',
    'app/static/css/style.css',
    'app/static/js/main.js',
    'app/templates/base.html',
    'app/templates/index.html',
    'app/templates/employees.html',
    'app/templates/employee_detail.html',
    'app/templates/reports.html'
]

all_files_exist = True
for file_path in required_files:
    if os.path.exists(file_path):
        file_size = os.path.getsize(file_path)
        print(f"  ✓ {file_path} ({file_size:,} bytes)")
    else:
        print(f"  ✗ {file_path} - MISSING!")
        all_files_exist = False

print()

# Check 4: Python Modules
print("✓ Checking Python modules...")
modules_to_check = {
    'flask': 'Flask',
    'flask_sqlalchemy': 'Flask-SQLAlchemy',
    'sqlalchemy': 'SQLAlchemy'
}

all_modules_ok = True
for module_name, display_name in modules_to_check.items():
    try:
        __import__(module_name)
        print(f"  ✓ {display_name} installed")
    except ImportError:
        print(f"  ✗ {display_name} NOT installed")
        print(f"    Install with: pip install {module_name}")
        all_modules_ok = False

print()

# Check 5: Application Import
print("✓ Checking application import...")
try:
    from app import create_app
    print("  ✓ Application successfully imports")
    
    # Try to create app instance
    app = create_app()
    print("  ✓ Application instance created successfully")
    print(f"  ✓ Database configured at: instance/hrms.db")
except Exception as e:
    print(f"  ✗ Error creating application: {e}")
    all_modules_ok = False

print()

# Summary
print("=" * 70)
print("VERIFICATION SUMMARY")
print("=" * 70)
print()

if all_dirs_exist and all_files_exist and all_modules_ok:
    print("✅ ALL CHECKS PASSED!")
    print()
    print("Your HRMS application is ready to run.")
    print()
    print("To start the application:")
    print("  1. Run: python run.py")
    print("  2. Open: http://localhost:5000")
    print("  3. Start managing employees!")
    print()
else:
    print("⚠️  SOME CHECKS FAILED!")
    print()
    
    if not all_modules_ok:
        print("Action Required:")
        print("  Run: pip install -r requirements.txt")
        print()
    
    if not (all_dirs_exist and all_files_exist):
        print("File Structure Issue:")
        print("  Make sure you're running this from the project root directory")
        print("  Project should contain: app/, instance/, run.py, etc.")
        print()

print("For more information, see README.md or QUICKSTART.md")
print()
