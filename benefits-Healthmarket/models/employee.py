"""Employee model."""

class Employee:
    def __init__(self, id, name, email, company_id, department, salary_band):
        self.id = id
        self.name = name
        self.email = email
        self.company_id = company_id
        self.department = department
        self.salary_band = salary_band
    
    def __repr__(self):
        return f"Employee(id={self.id}, name='{self.name}', email='{self.email}')"
