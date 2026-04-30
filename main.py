import time
import sqlite3
import tkinter as tk


from deliverer import Deliverer
from recipient import Recipient
from item import Item
from itemDelivery import ItemDelivery
from datetime import datetime
from databaseManagement import create_tables, add_item, get_all_items,add_deliverer,get_all_deliverers
from databaseManagement import add_recipient, get_all_recipients, add_item_delivery, get_all_item_deliveries
from gui import ItemManagementSystem


def main():
        
  # Connect to SQLite database
    conn = sqlite3.connect('itemManagementSystem.sqlite')

    # Ensure necessary tables are created
    create_tables(conn)

    

    # Initialize and run the GUI
    root = tk.Tk()
    app = ItemManagementSystem(root)
    root.mainloop()
    
    # Close the connection (re-open it as needed in other parts of the program)
    conn.close()
    

if __name__ == "__main__":
    main()

   