import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from deliverer import Deliverer
from recipient import Recipient
from item import Item
from itemDelivery import ItemDelivery
from datetime import datetime
import databaseManagement  # Assuming this is the file handling database operations
import sqlite3

class ItemManagementSystem:
    def __init__(self, root):
        self.root = root
        w, h = root.winfo_screenwidth(), root.winfo_screenheight()
        self.root.title("Student Item Management System")
        self.root.geometry("%dx%d+0+0" % (w, h))
        self.root.configure(background='white')

        # Create a notebook to hold tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=1, fill="both")

        # Initially, no tab is created
        self.main_frame = None
        self.view_items_frame = None
        self.collect_items_frame = None

        # Create menu
        menubar = tk.Menu(self.root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Log Item", command=self.open_log_item_tab)
        filemenu.add_command(label="Collect Item", command=self.open_collect_item_tab)
        filemenu.add_command(label="View All Items", command=self.view_all_items)
        menubar.add_cascade(label="File", menu=filemenu)
        self.root.config(menu=menubar)

        

    def create_widgets(self, frame):
        
        tk.Label(frame, text="Deliverer Information", font=("Helvetica", 14), bg='white', anchor="w").grid(row=0, column=0, columnspan=2, pady=0, sticky=tk.W)
        tk.Label(frame, text="Deliverer Name", bg='white', anchor="w").grid(row=1, column=0, sticky=tk.W)
        self.deliverer_name = tk.Entry(frame)
        self.deliverer_name.grid(row=1, column=1)

        tk.Label(frame, text="Deliverer Contact", bg='white', anchor="w").grid(row=2, column=0, sticky=tk.W)
        self.deliverer_contact = tk.Entry(frame)
        self.deliverer_contact.grid(row=2, column=1)

        tk.Label(frame, text="Deliverer Relationship", bg='white', anchor="w").grid(row=3, column=0, sticky=tk.W)
        self.deliverer_relationship = tk.Entry(frame)
        self.deliverer_relationship.grid(row=3, column=1)

        tk.Label(frame, text="Deliverer Email", bg='white', anchor="w").grid(row=4, column=0, sticky=tk.W)
        self.deliverer_email = tk.Entry(frame)
        self.deliverer_email.grid(row=4, column=1)

        tk.Label(frame, text="Recipient Information", font=("Helvetica", 14), bg='white', anchor="w").grid(row=5, column=0, columnspan=2, pady=1, sticky=tk.W)
        tk.Label(frame, text="Recipient Name", bg='white', anchor="w").grid(row=6, column=0, sticky=tk.W)
        self.recipient_name = tk.Entry(frame)
        self.recipient_name.grid(row=6, column=1)

        tk.Label(frame, text="Recipient Class", bg='white', anchor="w").grid(row=7, column=0, sticky=tk.W)
        self.recipient_class = tk.Entry(frame)
        self.recipient_class.grid(row=7, column=1)

        tk.Label(frame, text="Recipient Email", bg='white', anchor="w").grid(row=8, column=0, sticky=tk.W)
        self.recipient_email = tk.Entry(frame)
        self.recipient_email.grid(row=8, column=1)

        tk.Label(frame, text="Item Information", font=("Helvetica", 14), bg='white', anchor="w").grid(row=9, column=0, columnspan=2, pady=1, sticky=tk.W)
        tk.Label(frame, text="Item Name", bg='white', anchor="w").grid(row=10, column=0, sticky=tk.W)
        self.item_name = tk.Entry(frame)
        self.item_name.grid(row=10, column=1)

        tk.Label(frame, text="Item Description", bg='white', anchor="w").grid(row=11, column=0, sticky=tk.W)
        self.item_description = tk.Entry(frame)
        self.item_description.grid(row=11, column=1)

        tk.Label(frame, text="Received By", bg='white', anchor="w").grid(row=12, column=0, sticky=tk.W)
        self.received_by = tk.Entry(frame)
        self.received_by.grid(row=12, column=1)

        tk.Button(frame, text="Log Item", command=self.log_item).grid(row=13, column=0, pady=10)
        tk.Button(frame, text="Close Tab", command=lambda: self.close_tab(self.main_frame)).grid(row=13, column=2, pady=10)


    def open_collect_item_tab(self):
        if self.collect_items_frame is None:
            self.collect_items_frame = tk.Frame(self.notebook, bg='white')
            self.notebook.add(self.collect_items_frame, text="Collect Item")
            self.setup_collect_item_widgets(self.collect_items_frame)
        self.notebook.select(self.collect_items_frame)

    def setup_collect_item_widgets(self, frame):
        # Frame for recipient search
        recipient_frame = tk.Frame(frame, bg='white', pady=10)
        recipient_frame.pack(fill="x", expand=True)
        tk.Label(recipient_frame, text="Recipient Name:", bg='white').pack(side=tk.LEFT, padx=5)
        recipient_var = tk.StringVar()
        tk.Entry(recipient_frame, textvariable=recipient_var).pack(side=tk.LEFT, padx=5)
        tk.Button(recipient_frame, text="Search by Recipient", command=lambda: self.search_by_recipient(recipient_var.get())).pack(side=tk.LEFT, padx=5)

        # Frame for deliverer search
        deliverer_frame = tk.Frame(frame, bg='white', pady=10)
        deliverer_frame.pack(fill="x", expand=True)
        tk.Label(deliverer_frame, text="Deliverer Name:", bg='white').pack(side=tk.LEFT, padx=5)
        deliverer_var = tk.StringVar()
        tk.Entry(deliverer_frame, textvariable=deliverer_var).pack(side=tk.LEFT, padx=5)
        tk.Button(deliverer_frame, text="Search by Deliverer", command=lambda: self.search_by_deliverer(deliverer_var.get())).pack(side=tk.LEFT, padx=5)

        # Frame for clear button
        clear_frame = tk.Frame(frame, bg='white', pady=10)
        clear_frame.pack(fill="x", expand=True, side=tk.BOTTOM)
        tk.Button(clear_frame, text="Clear Results", command=self.clear_results).pack(side=tk.LEFT, padx=10)

    def show_collect_button(self, item_id, recipient_name, deliverer_name):
        frame = tk.Frame(self.collect_items_frame)
        frame.pack(fill="x", pady=5)  # Reduced padding for compact layout

        info_label = tk.Label(frame, text=f"Recipient: {recipient_name}, Deliverer: {deliverer_name}")
        info_label.pack(side=tk.LEFT, padx=10)  # Adjust padding for closer alignment

        collect_button = tk.Button(frame, text="Collect Item", command=lambda: self.collect_item(item_id))
        collect_button.pack(side=tk.LEFT, padx=10)  # Reduced padding for closer alignment

    def clear_results(self):
        # Remove all children widgets in `collect_items_frame` which are the search results
        for widget in self.collect_items_frame.winfo_children():
            widget.destroy()

        # Optionally, re-setup the collect item widgets if needed
        self.setup_collect_item_widgets(self.collect_items_frame)

    def collect_item(self, item_id):
        conn = sqlite3.connect('itemManagementSystem.sqlite')
        current_date = datetime.now().strftime('%Y-%m-%d')
        cursor = conn.cursor()
        cursor.execute("UPDATE item_deliveries SET status = 'TRUE', date_collected_office = ? WHERE id = ?", (current_date, item_id))
        conn.commit()
        messagebox.showinfo("Update Result", f"Item ID {item_id} has been collected.")
        conn.close()

        # Refresh the UI to reflect changes
        self.refresh_collect_ui(item_id)


    def search_by_recipient(self, recipient_name):
        self.search_items(recipient_name, is_recipient=True)

    def search_by_deliverer(self, deliverer_name):
        self.search_items(deliverer_name, is_recipient=False)

    def search_items(self, name, is_recipient):
        conn = sqlite3.connect('itemManagementSystem.sqlite')
        cursor = conn.cursor()

        # Query modified for clarity and immediate execution
        query = """
            SELECT item_deliveries.id, items.itemName, recipients.name, deliverer.name
            FROM item_deliveries
            JOIN items ON items.id = item_deliveries.item_id
            JOIN recipients ON recipients.id = item_deliveries.recipient_id
            JOIN deliverer ON deliverer.id = item_deliveries.deliverer_id
            WHERE {field}.name = ? AND item_deliveries.status = 'FALSE'
        """
        field = 'recipients' if is_recipient else 'deliverer'
        cursor.execute(query.format(field=field), (name,))

        items = cursor.fetchall()
        conn.close()

        if not items:
            message = "No uncollected item was found." 
            messagebox.showinfo("Search Result", message)
        else:
            for item in items:
                self.show_collect_button(*item)

        # Update UI immediately
        self.root.update_idletasks()



    def show_collect_button(self, item_id, item_name, recipient_name, deliverer_name):
        frame = tk.Frame(self.collect_items_frame)
        frame.pack(fill="x", pady=5)  # Reduced padding for compact layout

        info_label = tk.Label(frame, text=f"Item: {item_name}, Recipient: {recipient_name}, Deliverer: {deliverer_name}")
        info_label.pack(side=tk.LEFT, padx=10)  # Adjust padding for closer alignment

        collect_button = tk.Button(frame, text="Collect Item", command=lambda: self.collect_item(item_id))
        collect_button.pack(side=tk.LEFT, padx=10)  # Reduced padding for closer alignment


    def collect_item(self, item_id):
        conn = sqlite3.connect('itemManagementSystem.sqlite')
        current_date = datetime.now().strftime('%Y-%m-%d')
        cursor = conn.cursor()
        cursor.execute("""UPDATE item_deliveries SET status = 'TRUE', date_collected_office = ? WHERE id = ?""", (current_date, item_id))
        conn.commit()
        messagebox.showinfo("Update Result", f"Item ID {item_id} has been collected.")
        conn.close()

        # Optionally refresh the UI here, such as removing the collect button
        self.refresh_collect_ui(item_id)

    def refresh_collect_ui(self, item_id):
        # Remove the button or update the UI to indicate the item has been collected
        print("Refresh or update the UI for collected item ID:", item_id)




    def open_log_item_tab(self):
        if self.main_frame is None:
            self.main_frame = tk.Frame(self.notebook, bg='white')
            self.notebook.add(self.main_frame, text="Log Item")
            self.create_widgets(self.main_frame) #only called when the tab is first created
        self.notebook.select(self.main_frame)


    def log_item(self):
        # Create instances
        deliverer = Deliverer(
            self.deliverer_name.get(),
            self.deliverer_contact.get(),
            self.deliverer_relationship.get(),
            self.deliverer_email.get()
        )
        recipient = Recipient(
            self.recipient_name.get(),
            self.recipient_class.get(),
            self.recipient_email.get()
        )
        item = Item(
            self.item_name.get(),
            self.item_description.get()
        )

        item_delivery = ItemDelivery(
            item, self.received_by.get(), recipient
        )
        item_delivery.set_dateCollectedOffice()

        # Connect to SQLite database
        conn = sqlite3.connect('itemManagementSystem.sqlite')
        
        try:
            # Adding data to the database
            databaseManagement.add_item(conn, self.item_name.get(), self.item_description.get())
            databaseManagement.add_deliverer(conn, self.deliverer_name.get(), self.deliverer_contact.get(),
                                                            self.deliverer_relationship.get(), self.deliverer_email.get())
            databaseManagement.add_recipient(conn, self.recipient_name.get(), self.recipient_class.get(),
                                                            self.recipient_email.get())
            
            item_id = databaseManagement.get_item_id(conn)
            deliverer_id = databaseManagement.get_deliverer_id(conn)
            recipient_id = databaseManagement.get_recipient_id(conn)
            print(f"Adding item delivery: item_id={item_id}, deliverer_id={deliverer_id}, recipient_id={recipient_id}")
            databaseManagement.add_item_delivery(conn, item_id, deliverer_id, recipient_id, self.received_by.get(), item_delivery.get_dateCollectedOffice(), "FALSE")

            messagebox.showinfo("Success", f"Item: {self.item_name.get()} logged successfully!")

        except sqlite3.Error as e:
            # Handle potential errors
            messagebox.showerror("Database Error", f"An error occurred: {e}")

        finally:
            # Close the connection
            conn.close()

        # Clear the fields after logging
        self.clear_fields()

       
    def clear_fields(self):
        self.deliverer_name.delete(0, tk.END)
        self.deliverer_contact.delete(0, tk.END)
        self.deliverer_relationship.delete(0, tk.END)
        self.deliverer_email.delete(0, tk.END)
        self.recipient_name.delete(0, tk.END)
        self.recipient_class.delete(0, tk.END)
        self.recipient_email.delete(0, tk.END)
        self.item_name.delete(0, tk.END)
        self.item_description.delete(0, tk.END)
        self.received_by.delete(0, tk.END)

    def view_all_items(self):
        conn = sqlite3.connect('itemManagementSystem.sqlite')
    
        if not self.view_items_frame:
            self.view_items_frame = tk.Frame(self.notebook, bg='white')
            self.notebook.add(self.view_items_frame, text="View All Items")
        
            # Setup for canvas and scrollbar using grid
            canvas = tk.Canvas(self.view_items_frame)
            scrollbar = tk.Scrollbar(self.view_items_frame, orient="vertical", command=canvas.yview)
            self.scrollable_frame = tk.Frame(canvas)  # This frame holds the content within the canvas

            canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            # Grid placement for canvas and scrollbar
            canvas.grid(row=0, column=0, sticky="nsew")
            scrollbar.grid(row=0, column=1, sticky="ns")

            # Configuration for column and row expansion
            self.view_items_frame.grid_columnconfigure(0, weight=1)
            self.view_items_frame.grid_rowconfigure(0, weight=1)

        # Clear existing content and repopulate
        self.clear_and_repopulate_items(conn)

        # Adding the close button dynamically based on content
        num_rows = self.scrollable_frame.grid_size()[1]  # Get the current number of rows in the grid
        self.close_button = tk.Button(self.scrollable_frame, text="Close Tab", command=lambda: self.close_tab(self.view_items_frame))
        self.close_button.grid(row=num_rows, column=0, pady=10, sticky="ew")

        self.notebook.select(self.view_items_frame)
        conn.close()


    def clear_and_repopulate_items(self, conn):
        # Clear existing content, keeping the title row
        for widget in self.scrollable_frame.winfo_children():
            widget.grid_forget()

        # Re-add titles as they get removed with the clearing
        titles = ["Deliverer Name", "Deliverer Contact", "Recipient Name", "Recipient Class", "Item Name", "Item Description", "Date Collected", "Status"]
        for i, title in enumerate(titles):
            tk.Label(self.scrollable_frame, text=title, bg='white', font=('Helvetica', 10, 'bold')).grid(row=0, column=i, sticky="ew")

        # Adding items from the database
        items = databaseManagement.get_detailed_item_deliveries(conn)
        if items:
            for index, item in enumerate(items):
                for j, val in enumerate(item):
                    tk.Label(self.scrollable_frame, text=str(val), bg='white').grid(row=index + 1, column=j)


    def toggle_view_items_tab(self):
        if self.view_items_frame and self.view_items_frame in self.notebook.children.values():
            self.notebook.forget(self.view_items_frame)
            self.view_items_frame = None
        else:
            self.view_all_items()
            
    def add_close_button(self, frame):
        close_button = tk.Button(frame, text="Close", command=lambda: self.close_tab(frame))
        close_button.grid(row=999, column=0, columnspan=2, pady=10, sticky="ew")

    def close_tab(self, frame):
        self.notebook.forget(frame)
        if frame == self.main_frame:
            self.main_frame = None
        elif frame == self.view_items_frame:
            self.view_items_frame = None





if __name__ == "__main__":
    root = tk.Tk()
    app = ItemManagementSystem(root)
    root.mainloop()