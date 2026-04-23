import sqlite3
import os
from pathlib import Path

DB_PATH = Path(__file__).parent / "data.db"

def init_database():
    """Initialize the database with tables for the benefits marketplace."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create Consulting Companies table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            industry TEXT,
            employee_count INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create Insurance Providers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS providers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            provider_type TEXT,
            contact_email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create Employees table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            company_id INTEGER NOT NULL,
            department TEXT,
            salary_band TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (company_id) REFERENCES companies (id)
        )
    """)
    
    # Create Benefit Packages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS benefit_packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            provider_id INTEGER NOT NULL,
            company_id INTEGER NOT NULL,
            package_type TEXT,
            monthly_cost REAL,
            annual_cost REAL,
            coverage_details TEXT,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (provider_id) REFERENCES providers (id),
            FOREIGN KEY (company_id) REFERENCES companies (id)
        )
    """)
    
    # Create Employee Enrollment table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER NOT NULL,
            package_id INTEGER NOT NULL,
            enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'active',
            FOREIGN KEY (employee_id) REFERENCES employees (id),
            FOREIGN KEY (package_id) REFERENCES benefit_packages (id),
            UNIQUE(employee_id, package_id)
        )
    """)
    
    conn.commit()
    conn.close()

def get_connection():
    """Get a database connection."""
    return sqlite3.connect(DB_PATH)

def insert_sample_data():
    """Insert sample data for testing."""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Insert sample companies
        companies = [
            ("TechCorp Solutions", "Technology", 500),
            ("Financial Advisors Inc", "Finance", 300),
            ("Healthcare Partners", "Healthcare", 800)
        ]
        
        for company in companies:
            cursor.execute(
                "INSERT OR IGNORE INTO companies (name, industry, employee_count) VALUES (?, ?, ?)",
                company
            )
        
        # Insert sample providers
        providers = [
            ("Blue Cross Shield", "Health Insurance", "info@bluecross.com"),
            ("Dental Plus", "Dental Insurance", "contact@dentalplus.com"),
            ("Vision Care Pro", "Vision Insurance", "support@visioncare.com"),
            ("Life Guard Insurance", "Life Insurance", "info@lifeguard.com")
        ]
        
        for provider in providers:
            cursor.execute(
                "INSERT OR IGNORE INTO providers (name, provider_type, contact_email) VALUES (?, ?, ?)",
                provider
            )
        
        # Insert sample employees
        employees = [
            ("Alice Johnson", "alice.johnson@techcorp.com", 1, "Engineering", "Senior"),
            ("Bob Smith", "bob.smith@techcorp.com", 1, "Sales", "Mid-level"),
            ("Carol Davis", "carol.davis@financial.com", 2, "Analysis", "Senior"),
            ("David Wilson", "david.wilson@financial.com", 2, "Management", "Executive"),
            ("Emma Brown", "emma.brown@healthcare.com", 3, "Nursing", "Senior")
        ]
        
        for employee in employees:
            cursor.execute(
                "INSERT OR IGNORE INTO employees (name, email, company_id, department, salary_band) VALUES (?, ?, ?, ?, ?)",
                employee
            )
        
        # Insert sample benefit packages
        packages = [
            ("Standard Health", 1, 1, "Health", 450.00, 5400.00, "Basic coverage: Preventive, Emergency, Hospital", "Comprehensive health coverage with 80/20 co-insurance"),
            ("Premium Health", 1, 1, "Health", 650.00, 7800.00, "Premium coverage: Everything + Specialist", "Full coverage with minimal co-pays"),
            ("Basic Dental", 2, 1, "Dental", 50.00, 600.00, "Cleaning, Exams, Basic Procedures", "Standard dental coverage"),
            ("Premium Dental", 2, 1, "Dental", 100.00, 1200.00, "Cleaning, Exams, Procedures, Ortho", "Enhanced dental coverage with orthodontics"),
            ("Vision Coverage", 3, 1, "Vision", 25.00, 300.00, "Eye exams, Glasses, Contacts", "Complete vision care coverage"),
            ("Life Insurance 1x", 4, 1, "Life", 30.00, 360.00, "1x annual salary coverage", "Basic life insurance"),
            ("Life Insurance 2x", 4, 1, "Life", 50.00, 600.00, "2x annual salary coverage", "Enhanced life insurance"),
        ]
        
        for package in packages:
            cursor.execute(
                "INSERT OR IGNORE INTO benefit_packages (name, provider_id, company_id, package_type, monthly_cost, annual_cost, coverage_details, description) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                package
            )
        
        conn.commit()
    except Exception as e:
        print(f"Error inserting sample data: {e}")
    finally:
        conn.close()
