"""Main application window."""

import tkinter as tk
from tkinter import ttk
from ui.benefit_browser import BenefitBrowser
from ui.employee_view import EmployeeView
from database import get_connection


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """Initialize the main window UI."""
        self.title("Employee Benefits Marketplace")
        self.geometry("1200x700")
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Lavender.TFrame', background='lavender')
        style.configure('Lavender.TLabel', background='lavender')
        style.configure('Lavender.TNotebook', background='lavender')
        style.configure('Lavender.TNotebook.Tab', background='lavender')
        style.configure('Lavender.TButton', background='lavender')
        style.configure('LightPink.TFrame', background='#FFB6C1')
        style.configure('LightPink.TLabel', background='#FFB6C1')
        dark_lavender = '#7A5CA0'
        self.configure(bg='lavender', highlightbackground=dark_lavender, highlightcolor=dark_lavender, highlightthickness=4)
        
        # Header frame
        header_frame = ttk.Frame(self, style='Lavender.TFrame')
        header_frame.pack(fill="x", padx=10, pady=10)
        
        title = ttk.Label(header_frame, text="Employee Benefits Marketplace Platform", font=("Arial", 16, "bold"), style='Lavender.TLabel')
        title.pack(side="left")
        
        logout_btn = ttk.Button(header_frame, text="Logout", command=self.logout)
        logout_btn.pack(side="right", padx=5)
        
        # Create tabs
        self.tabs = ttk.Notebook(self, style='Lavender.TNotebook')
        self.tabs.pack(fill="both", expand=True, padx=10, pady=5)
        
        benefit_browser = BenefitBrowser(self.tabs)
        self.tabs.add(benefit_browser, text="Browse Benefits")
        
        employee_view = EmployeeView(self.tabs)
        self.tabs.add(employee_view, text="Employee Directory")
        
        dashboard = self.create_dashboard_tab()
        self.tabs.add(dashboard, text="Dashboard")
    
    def create_dashboard_tab(self):
        """Create the dashboard tab."""
        dashboard = ttk.Frame(self.tabs, style='Lavender.TFrame')
        
        # Title
        title = ttk.Label(dashboard, text="Marketplace Dashboard", font=("Arial", 14, "bold"), style='Lavender.TLabel')
        title.pack(pady=10, padx=10, anchor="w")
        
        # Statistics frame
        stats_frame = ttk.Frame(dashboard, style='LightPink.TFrame')
        stats_frame.pack(fill="x", padx=10, pady=20)
        
        conn = get_connection()
        cursor = conn.cursor()
        
        # Count companies
        cursor.execute("SELECT COUNT(*) FROM companies")
        company_count = cursor.fetchone()[0]
        
        # Count providers
        cursor.execute("SELECT COUNT(*) FROM providers")
        provider_count = cursor.fetchone()[0]
        
        # Count employees
        cursor.execute("SELECT COUNT(*) FROM employees")
        employee_count = cursor.fetchone()[0]
        
        # Count packages
        cursor.execute("SELECT COUNT(*) FROM benefit_packages")
        package_count = cursor.fetchone()[0]
        
        conn.close()
        
        stats = [
            ("Companies", str(company_count)),
            ("Insurance Providers", str(provider_count)),
            ("Active Employees", str(employee_count)),
            ("Benefit Packages", str(package_count))
        ]
        
        for label, value in stats:
            stat_frame = ttk.Frame(stats_frame)
            stat_frame.pack(side="left", padx=20)
            
            value_label = ttk.Label(stat_frame, text=value, font=("Arial", 24, "bold"), foreground="#0066cc")
            value_label.pack()
            
            label_label = ttk.Label(stat_frame, text=label, font=("Arial", 11))
            label_label.pack()
        
        return dashboard
    
    def logout(self):
        """Logout and close the application."""
        self.destroy()
