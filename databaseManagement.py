import sqlite3

# Connect to SQLite database
conn = sqlite3.connect('itemManagementSystem.sqlite')

def create_tables(conn):
    """ Create necessary tables if they don't exist """
    try:
        cursor = conn.cursor()
        # Create items table
        cursor.execute('''CREATE TABLE IF NOT EXISTS items (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            itemName TEXT NOT NULL,
                            description TEXT
                        )''')

        # Create deliverers table
        cursor.execute('''CREATE TABLE IF NOT EXISTS deliverer (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            contact TEXT,
                            relation TEXT,
                            email TEXT
                        )''')

        # Create recipients table
        cursor.execute('''CREATE TABLE IF NOT EXISTS recipients (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            st_class TEXT,
                            email TEXT
                        )''')

        # Create item_deliveries table with received_by column
        cursor.execute('''CREATE TABLE IF NOT EXISTS item_deliveries (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            item_id INTEGER,
                            deliverer_id INTEGER,
                            recipient_id INTEGER,
                            received_by TEXT,
                            date_collected_office TEXT,
                            date_collected_recipient TEXT,
                            status BOOLEAN,
                            FOREIGN KEY (item_id) REFERENCES items(id),
                            FOREIGN KEY (deliverer_id) REFERENCES deliverer(id),
                            FOREIGN KEY (recipient_id) REFERENCES recipients(id)
                        )''')

        conn.commit()
        print("Tables created successfully.")
        
        # Define the SQL query
        query = '''
            SELECT 
                items.itemName AS item_name,
                items.description AS item_description,
                deliverer.name AS deliverer_name,
                recipients.name AS recipient_name,
                item_deliveries.received_by
            FROM item_deliveries
            JOIN items ON item_deliveries.item_id = items.id
            JOIN deliverer ON item_deliveries.deliverer_id = deliverer.id
            JOIN recipients ON item_deliveries.recipient_id = recipients.id
        '''
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")

def add_item(conn, itemName, description):
    """ Add a new item to the items table """
    try:
        cursor = conn.cursor()
        cursor.execute('''INSERT INTO items (itemName, description) VALUES (?, ?)''', (itemName, description))
        conn.commit()
        print(f"Item '{itemName}' added successfully.")
    except sqlite3.Error as e:
        print(f"Error adding item: {e}")
        return cursor.lastrowid

def get_item_id(conn):
    """ Retrieve item id """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT id FROM items''')
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Error retrieving item id: {e}")
        return None
    
def get_deliverer_id(conn):
    """ Retrieve item id """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT id FROM deliverer''')
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Error retrieving deliverer id: {e}")
        return None
    
def get_recipient_id(conn):
    """ Retrieve item id """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT id FROM recipients''')
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Error retrieving recipient id: {e}")
        return None

def get_all_items(conn):
    """ Retrieve all items from the items table """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT * FROM items''')
        rows = cursor.fetchall()
        return rows
    except sqlite3.Error as e:
        print(f"Error retrieving items: {e}")
        return None
   
def add_deliverer(conn, name, contact, relationship, email):
    """ Add a new deliverer to the deliverers table """
    try:
        cursor = conn.cursor()
        cursor.execute('''INSERT INTO deliverer (name, contact, relation, email) VALUES (?, ?, ?, ?)''', (name, contact, relationship, email))
        conn.commit()
        print(f"Deliverer '{name}' added successfully.")
    except sqlite3.Error as e:
        print(f"Error adding deliverer: {e}")
        return cursor.lastrowid

def get_all_deliverers(conn):
    """ Retrieve all deliverers from the deliverer table """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT * FROM deliverer''')
        rows = cursor.fetchall()
        return rows
    except sqlite3.Error as e:
        print(f"Error retrieving deliverers: {e}")
        return None
   
def add_recipient(conn, name, st_class, email):
    """ Add a new recipient to the recipients table """
    try:
        cursor = conn.cursor()
        cursor.execute('''INSERT INTO recipients (name, st_class, email) VALUES (?, ?, ?)''', (name, st_class, email))
        conn.commit()
        print(f"Recipient '{name}' added successfully.")
    except sqlite3.Error as e:
        print(f"Error adding recipient: {e}")
        return cursor.lastrowid

def get_all_recipients(conn):
    """ Retrieve all recipients from the recipients table """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT * FROM recipients''')
        rows = cursor.fetchall()
        return rows
    except sqlite3.Error as e:
        print(f"Error retrieving recipients: {e}")
        return None
   
#item submitted to office
def add_item_delivery(conn, item_id, deliverer_id, recipient_id, received_by, date_collected_office, status):
    """
    Add a new item delivery to the item_deliveries table with all foreign keys.
    Verifies that foreign keys are valid before insertion.
    """
    try:
        cursor = conn.cursor()

        # Check if the item_id, deliverer_id, and recipient_id exist in their respective tables
        if not is_valid_foreign_key(cursor, "items", item_id):
            print(f"Invalid item_id: {item_id}")
            return None
        if not is_valid_foreign_key(cursor, "deliverer", deliverer_id):
            print(f"Invalid deliverer_id: {deliverer_id}")
            return None
        if not is_valid_foreign_key(cursor, "recipients", recipient_id):
            print(f"Invalid recipient_id: {recipient_id}")
            return None

        # SQL command includes foreign keys
        sql = '''
        INSERT INTO item_deliveries (item_id, deliverer_id, recipient_id, received_by, date_collected_office, status)
        VALUES (?, ?, ?, ?, ?, ?)
        '''
        cursor.execute(sql, (item_id, deliverer_id, recipient_id, received_by, date_collected_office, status))
        conn.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Error adding item delivery: {e}")
        return None

def is_valid_foreign_key(cursor, table_name, key_id):
    """
    Check if a given id exists in the specified table.
    """
    print(f"Checking validity for {key_id} in {table_name}")
    cursor.execute(f"SELECT EXISTS(SELECT 1 FROM {table_name} WHERE id = ?)", (key_id,))
    exists = cursor.fetchone()[0]
    print(f"Exists: {exists}")
    return exists == 1




   

def get_all_item_deliveries(conn):
    """ Retrieve all item_deliveries from the item_deliveries table """
    try:
        cursor = conn.cursor()
        cursor.execute('''SELECT * FROM item_deliveries''')
        rows = cursor.fetchall()
        return rows
    except sqlite3.Error as e:
        print(f"Error retrieving item deliveries: {e}")
        return None
    

def get_detailed_item_deliveries(conn):
    # Open a new database connection
    #conn = sqlite3.connect('itemManagementSystem.sqlite')
    try:
        cursor = conn.cursor()
        # SQL query to join the tables and select the desired fields
        query = """
        SELECT d.name AS DelivererName, d.contact AS DelivererContact, r.name AS RecipientName, r.st_class AS RecipientClass,
               i.itemName AS ItemName, i.description AS ItemDescription, id.date_collected_office, id.status
        FROM item_deliveries id
        JOIN items i ON id.item_id = i.id
        JOIN deliverer d ON id.deliverer_id = d.id
        JOIN recipients r ON id.recipient_id = r.id
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        if not rows:
            print("No data found. Check if the tables are populated and the JOIN conditions are correct.")
        return rows
    except sqlite3.Error as e:
        print(f"Error fetching detailed item deliveries: {e}")
        return []
    finally:
        conn.close()  # Close the connection regardless of success or failure


    

 
# Item collected by Recipient
#search script to be coded    

conn.close()