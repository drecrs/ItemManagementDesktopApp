from os import name


class Item:
    def __init__(self, itemName, itemDescription):
        self.itemName = itemName
        self.itemDescription = itemDescription

    def get_itemName(self):
        return self.itemName
    
    def get_itemDescription(self):
        return self.itemDescription

    
    def set_itemName(self,itemName):
        self.itemName = itemName

    def set_itemDescription(self,itemDescription):
        self.itemDescription = itemDescription  
