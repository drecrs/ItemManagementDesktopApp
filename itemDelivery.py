import datetime
from os import name
from item import Item


class ItemDelivery:
    def __init__(self, item, received_by, recipient):
        self.received_by = received_by
        self.status = "Not Collected"
        self.dateCollectedOffice = 0
        self.dateCollectedRecipient = 0
        self.recipient = recipient
        self.item = item

    def get_name(self):
        return self.recipeint.get_name()
    
    def get_itemName(self):
        return self.item.get_name()
    
    def get_receivedBy(self):
        return self.receivedBy
    
    def get_status(self):
        return self.status
    
    def get_dateCollectedOffice(self):
        return self.dateCollectedOffice
    
    def get_dateCollectedRecipient(self):
        return self.dateCollectedRecipient
    
    def set_receivedBy(self,received_by):
        self.received_by = received_by
    
    def set_status(self,status):
        self.status = status
    
    def set_dateCollectedOffice(self):
        self.dateCollectedOffice = datetime.datetime.now()

    
    def set_dateCollectedRecipient(self):
        self.dateCollectedRecipient = datetime.datetime.now()  
