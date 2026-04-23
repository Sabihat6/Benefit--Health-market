"""Insurance Provider model."""

class Provider:
    def __init__(self, id, name, provider_type, contact_email):
        self.id = id
        self.name = name
        self.provider_type = provider_type
        self.contact_email = contact_email
    
    def __repr__(self):
        return f"Provider(id={self.id}, name='{self.name}', type='{self.provider_type}')"
