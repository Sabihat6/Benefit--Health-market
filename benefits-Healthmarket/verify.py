#!/usr/bin/env python
"""Verification test for Employee Benefits Marketplace application."""

import sys
import os

print('=' * 60)
print('EMPLOYEE BENEFITS MARKETPLACE - VERIFICATION TEST')
print('=' * 60)
print()
print('✅ Python Version:', sys.version.split()[0])
print()
print('Testing Core Modules:')

try:
    from database import init_database, insert_sample_data, get_connection
    print('  ✅ database.py')
except Exception as e:
    print(f'  ❌ database.py - {e}')
    sys.exit(1)

try:
    from models.employee import Employee
    print('  ✅ models/employee.py')
except Exception as e:
    print(f'  ❌ models/employee.py - {e}')
    sys.exit(1)

try:
    from models.company import Company
    print('  ✅ models/company.py')
except Exception as e:
    print(f'  ❌ models/company.py - {e}')
    sys.exit(1)

try:
    from models.provider import Provider
    print('  ✅ models/provider.py')
except Exception as e:
    print(f'  ❌ models/provider.py - {e}')
    sys.exit(1)

try:
    from models.benefit import BenefitPackage
    print('  ✅ models/benefit.py')
except Exception as e:
    print(f'  ❌ models/benefit.py - {e}')
    sys.exit(1)

try:
    from ui.main_window import MainWindow
    print('  ✅ ui/main_window.py')
except Exception as e:
    print(f'  ❌ ui/main_window.py - {e}')
    sys.exit(1)

try:
    from ui.benefit_browser import BenefitBrowser
    print('  ✅ ui/benefit_browser.py')
except Exception as e:
    print(f'  ❌ ui/benefit_browser.py - {e}')
    sys.exit(1)

try:
    from ui.employee_view import EmployeeView
    print('  ✅ ui/employee_view.py')
except Exception as e:
    print(f'  ❌ ui/employee_view.py - {e}')
    sys.exit(1)

print()
print('Testing Database:')

if os.path.exists('data.db'):
    print('  ✅ data.db exists')
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print(f'  ✅ Database has {len(tables)} tables: {", ".join([t[0] for t in tables])}')
        conn.close()
    except Exception as e:
        print(f'  ❌ Database error - {e}')
        sys.exit(1)
else:
    print('  ℹ️  data.db will be created on first run')

print()
print('=' * 60)
print('✅ ALL SYSTEMS READY!')
print('=' * 60)
print()
print('To start the application, run:')
print('  python main.py')
print()
