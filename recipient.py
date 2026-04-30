from os import name

class Recipient:
    def __init__(self, name, st_class, email):
        self.name = name
        self.st_class = st_class
        self.email = email
    
    def get_name(self):
        return self.name
    
    def get_st_class(self):
        return self.st_class

    def get_email(self):
        return self.email

    def set_name(self, name):
        self.name = name

    def set_class(self, st_class):
        self.st_class = st_class
          
    def set_email(self, email):
        self.email = email

    
