"""Company model."""

class Company:
    def __init__(self, id, name, industry, employee_count):
        self.id = id
        self.name = name
        self.industry = industry
        self.employee_count = employee_count
    
    def __repr__(self):
        return f"Company(id={self.id}, name='{self.name}', industry='{self.industry}')"
