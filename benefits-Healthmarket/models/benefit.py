"""Benefit Package model."""

class BenefitPackage:
    def __init__(self, id, name, provider_id, company_id, package_type, monthly_cost, annual_cost, coverage_details, description):
        self.id = id
        self.name = name
        self.provider_id = provider_id
        self.company_id = company_id
        self.package_type = package_type
        self.monthly_cost = monthly_cost
        self.annual_cost = annual_cost
        self.coverage_details = coverage_details
        self.description = description
    
    def __repr__(self):
        return f"BenefitPackage(id={self.id}, name='{self.name}', type='{self.package_type}', monthly_cost=${self.monthly_cost})"
