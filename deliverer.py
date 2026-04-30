from os import name


class Deliverer:
    def __init__(self, name, contact, relationship, email):
        self.name = name
        self.contact = contact
        self.relationship = relationship
        self.email = email
    
    def get_name(self):
        return self.name
    
    def get_contact(self):
        return self.contact

    def get_relationship(self):
        return self.relationship

    def get_email(self):
        return self.email

    def set_name(self,name):
        self.name = name

    def set_contact(self,contact):
        self.contact = contact
        
    def set_relationship(self,relationship):
        self.relationship = relationship
        
    def set_email(self, email):
        self.email = email

    
