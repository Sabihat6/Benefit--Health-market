"""Employee view for managing employee information and benefits."""

import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class EmployeeView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.init_ui()
        self.load_employees()
    
    def init_ui(self):
        """Initialize the employee view UI."""
        style = ttk.Style()
        style.configure('Lavender.TFrame', background='lavender')
        style.configure('Lavender.TLabel', background='lavender')
        style.configure('Lavender.TButton', background='lavender')
        style.configure('LightPink.TFrame', background='#FFB6C1')
        self.configure(style='Lavender.TFrame')
        
        # Title
        title = ttk.Label(self, text="Employee Directory", font=("Arial", 14, "bold"), style='Lavender.TLabel')
        title.pack(pady=10, padx=10, anchor="w")
        
        # Filter frame
        filter_frame = ttk.Frame(self, style='Lavender.TFrame')
        filter_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(filter_frame, text="Filter by Company:").pack(side="left", padx=5)
        
        self.company_filter = ttk.Combobox(filter_frame, state="readonly", width=20)
        self.company_filter.set("All Companies")
        self.company_filter.pack(side="left", padx=5)
        self.load_companies()
        self.company_filter.bind("<<ComboboxSelected>>", lambda e: self.load_employees())
        
        ttk.Label(filter_frame, text="Search:").pack(side="left", padx=5)
        
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.load_employees())
        search_box = ttk.Entry(filter_frame, textvariable=self.search_var, width=25)
        search_box.pack(side="left", padx=5)
        
        # Employees table frame
        table_frame = ttk.Frame(self, style='Lavender.TFrame')
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Create treeview for employees
        columns = ("Name", "Email", "Company", "Department", "Salary Band")
        self.table = ttk.Treeview(table_frame, columns=columns, height=15, show="headings")
        
        self.table.column("Name", width=150)
        self.table.column("Email", width=180)
        self.table.column("Company", width=150)
        self.table.column("Department", width=120)
        self.table.column("Salary Band", width=100)
        
        for col in columns:
            self.table.heading(col, text=col)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Action buttons
        button_frame = ttk.Frame(self, style='Lavender.TFrame')
        button_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(button_frame, text="View Benefits", command=self.view_benefits).pack(side="left", padx=5)
    
    def load_companies(self):
        """Load companies into the filter dropdown."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM companies ORDER BY name")
        companies = cursor.fetchall()
        conn.close()
        
        company_names = ["All Companies"] + [company[1] for company in companies]
        self.company_filter["values"] = company_names
    
    def load_employees(self):
        """Load employees from database."""
        conn = get_connection()
        cursor = conn.cursor()
        
        company_filter = self.company_filter.get()
        search_text = self.search_var.get().lower()
        
        if company_filter == "All Companies":
            cursor.execute("""
                SELECT e.id, e.name, e.email, c.name, e.department, e.salary_band
                FROM employees e
                JOIN companies c ON e.company_id = c.id
                ORDER BY e.name
            """)
        else:
            cursor.execute("""
                SELECT e.id, e.name, e.email, c.name, e.department, e.salary_band
                FROM employees e
                JOIN companies c ON e.company_id = c.id
                WHERE c.name = ?
                ORDER BY e.name
            """, (company_filter,))
        
        employees = cursor.fetchall()
        conn.close()
        
        # Filter by search text
        filtered_employees = [
            e for e in employees
            if search_text in e[1].lower() or search_text in e[2].lower()
        ]
        
        # Clear existing items
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Add employees to table
        for employee in filtered_employees:
            self.table.insert("", "end", values=(
                employee[1],
                employee[2],
                employee[3],
                employee[4],
                employee[5]
            ))
    
    def view_benefits(self):
        """View benefits for selected employee."""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Selection Required", "Please select an employee.")
            return
        
        item = self.table.item(selection[0], "values")
        employee_name = item[0]
        
        conn = get_connection()
        cursor = conn.cursor()
        
        # Get employee ID
        cursor.execute("SELECT id FROM employees WHERE name = ?", (employee_name,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return
        
        employee_id = result[0]
        
        # Get enrolled benefits
        cursor.execute("""
            SELECT bp.name, p.name, bp.package_type, bp.monthly_cost
            FROM enrollments e
            JOIN benefit_packages bp ON e.package_id = bp.id
            JOIN providers p ON bp.provider_id = p.id
            WHERE e.employee_id = ?
        """, (employee_id,))
        
        benefits = cursor.fetchall()
        conn.close()
        
        if not benefits:
            messagebox.showinfo("Employee Benefits",
                              f"{employee_name} has not enrolled in any benefits yet.")
            return
        
        benefits_text = f"Enrolled Benefits for {employee_name}:\n\n"
        total_monthly = 0
        for benefit in benefits:
            benefits_text += f"• {benefit[0]} ({benefit[1]})\n"
            benefits_text += f"  Type: {benefit[2]} | Cost: ${benefit[3]:.2f}/month\n\n"
            total_monthly += benefit[3]
        
        benefits_text += f"Total Monthly Cost: ${total_monthly:.2f}"
        
        messagebox.showinfo("Employee Benefits", benefits_text)
