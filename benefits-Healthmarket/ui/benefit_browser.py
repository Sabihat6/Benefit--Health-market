"""Benefit Browser widget for displaying available benefit packages."""

import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class BenefitBrowser(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.selected_rows = []
        self.init_ui()
        self.load_benefits()
    
    def init_ui(self):
        """Initialize the benefit browser UI."""
        style = ttk.Style()
        style.configure('Lavender.TFrame', background='lavender')
        style.configure('Lavender.TLabel', background='lavender')
        style.configure('Lavender.TButton', background='lavender')
        style.configure('LightPink.TFrame', background='#FFB6C1')
        self.configure(style='Lavender.TFrame')
        
        # Title
        title = ttk.Label(self, text="Available Benefit Packages", font=("Arial", 14, "bold"), style='Lavender.TLabel')
        title.pack(pady=10, padx=10, anchor="w")
        
        # Filter frame
        filter_frame = ttk.Frame(self, style='Lavender.TFrame')
        filter_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(filter_frame, text="Filter by Type:").pack(side="left", padx=5)
        
        self.type_filter = ttk.Combobox(filter_frame, values=["All", "Health", "Dental", "Vision", "Life"], state="readonly", width=15)
        self.type_filter.set("All")
        self.type_filter.pack(side="left", padx=5)
        self.type_filter.bind("<<ComboboxSelected>>", lambda e: self.load_benefits())
        
        # Benefits table frame
        table_frame = ttk.Frame(self, style='LightPink.TFrame')
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Create treeview for benefits
        columns = ("Name", "Provider", "Type", "Monthly", "Annual", "Coverage")
        self.table = ttk.Treeview(table_frame, columns=columns, height=15, show="headings")
        
        self.table.column("Name", width=150)
        self.table.column("Provider", width=120)
        self.table.column("Type", width=80)
        self.table.column("Monthly", width=90)
        self.table.column("Annual", width=90)
        self.table.column("Coverage", width=250)
        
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
        
        ttk.Button(button_frame, text="View Details", command=self.view_details).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Compare Selected", command=self.compare_selected).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Enroll in Package", command=self.enroll_package).pack(side="left", padx=5)
    
    def load_benefits(self):
        """Load benefit packages from database."""
        conn = get_connection()
        cursor = conn.cursor()
        
        filter_type = self.type_filter.get()
        
        if filter_type == "All":
            cursor.execute("""
                SELECT bp.id, bp.name, p.name, bp.package_type, bp.monthly_cost, 
                       bp.annual_cost, bp.coverage_details
                FROM benefit_packages bp
                JOIN providers p ON bp.provider_id = p.id
                ORDER BY bp.package_type, bp.name
            """)
        else:
            cursor.execute("""
                SELECT bp.id, bp.name, p.name, bp.package_type, bp.monthly_cost, 
                       bp.annual_cost, bp.coverage_details
                FROM benefit_packages bp
                JOIN providers p ON bp.provider_id = p.id
                WHERE bp.package_type = ?
                ORDER BY bp.name
            """, (filter_type,))
        
        benefits = cursor.fetchall()
        conn.close()
        
        # Clear existing items
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Add benefits to table
        for benefit in benefits:
            self.table.insert("", "end", values=(
                benefit[1],
                benefit[2],
                benefit[3],
                f"${benefit[4]:.2f}",
                f"${benefit[5]:.2f}",
                benefit[6]
            ))
    
    def view_details(self):
        """View details of selected benefit package."""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Selection Required", "Please select a benefit package.")
            return
        
        item = self.table.item(selection[0], "values")
        
        details = f"""Package: {item[0]}
Provider: {item[1]}
Type: {item[2]}
Monthly Cost: {item[3]}
Annual Cost: {item[4]}
Coverage: {item[5]}"""
        
        messagebox.showinfo("Package Details", details)
    
    def compare_selected(self):
        """Compare multiple selected benefit packages."""
        selection = self.table.selection()
        if len(selection) < 2:
            messagebox.showwarning("Selection Required", "Please select at least 2 packages to compare.")
            return
        
        comparison = "BENEFIT PACKAGE COMPARISON\n" + "="*60 + "\n\n"
        for sel in selection:
            item = self.table.item(sel, "values")
            comparison += f"{item[0]} ({item[1]})\n"
            comparison += f"  Monthly: {item[3]}\n"
            comparison += f"  Annual: {item[4]}\n\n"
        
        messagebox.showinfo("Package Comparison", comparison)
    
    def enroll_package(self):
        """Enroll in selected benefit package."""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Selection Required", "Please select a package to enroll in.")
            return
        
        item = self.table.item(selection[0], "values")
        package_name = item[0]
        
        messagebox.showinfo("Enrollment", f"Successfully enrolled in {package_name}!\n\nYour benefits will be effective next month.")
