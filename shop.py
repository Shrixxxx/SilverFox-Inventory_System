import sys
import mysql.connector
from mysql.connector import Error

# Global database connection and cursor handles
conn = None
c1 = None

def establish_connection():
    """
    Connects to the local MySQL server engine and automatically builds 
    the database and tables if they don't already exist.
    """
    global conn, c1
    try:
        # 1. Connect to the core MySQL service engine
        # IMPORTANT: Replace 'root' with your actual local MySQL server password if different!
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            passwd='1313'  
        )
        c1 = conn.cursor()
        
        # 2. Check for or generate the target workspace database schema
        c1.execute("CREATE DATABASE IF NOT EXISTS silverfox")
        c1.execute("USE silverfox")
        
        # 3. Verify/Create 'cloth' entity table structure
        c1.execute("""
            CREATE TABLE IF NOT EXISTS cloth (
                SNO INT PRIMARY KEY,
                cloth VARCHAR(100),
                pr INT,
                quan INT
            )
        """)
        
        # 4. Verify/Create 'electronics' entity table structure
        c1.execute("""
            CREATE TABLE IF NOT EXISTS electronics (
                product_code VARCHAR(50) PRIMARY KEY,
                product_name VARCHAR(100),
                price INT,
                stock INT
            )
        """)
        
        # 5. Verify/Create 'groceries' entity table structure
        c1.execute("""
            CREATE TABLE IF NOT EXISTS groceries (
                product_code VARCHAR(50) PRIMARY KEY,
                product_name VARCHAR(100),
                price INT,
                stock INT
            )
        """)
        
        print('Database engine linked. Store environment checked/created successfully.')
        return True
        
    except Error as e:
        print(f"Database Initialization Failed: {e}")
        print("Tip: Double-check your database root password in the code above!")
        return False

def login_system():
    """Handles the application authorization gate."""
    print("\n" + "*" * 53)
    print("Welcome to Silverfox Shop")
    print("*" * 53)
    
    print("Press 1 for login")
    print("Press 2 for exit")
    
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            u = input("Enter your username: ")
            pwd = input("Enter your password: ")
            if u == "sss" and pwd == "12378":
                print("Access Granted. Successfully logged in.")
                return True
            else:
                print("Access Denied. Wrong username or password.")
                return False
        else:
            print("Exiting application...")
            sys.exit()
    except ValueError:
        print("Invalid operational flag! Numbers only.")
        return False

def cloth():
    """Manages Cloth inventory operations using clean safe SQL syntax."""
    print("\n--- Cloth Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM cloth")
            records = c1.fetchall()
            if not records:
                print("No cloth records found in the system inventory.")
            for row in records:
                print(row)
                
        elif ch == 2:
            cloth_name = input("Enter cloth type to search: ")
            query = "SELECT * FROM cloth WHERE cloth = %s"
            c1.execute(query, (cloth_name,))
            records = c1.fetchall()
            if not records:
                print(f"No item matching '{cloth_name}' found.")
            for row in records:
                print(row)
                
        elif ch == 3:
            sno = int(input("Enter SNo: "))
            cloth_type = input("Enter cloth_type: ")
            pr = int(input("Enter price: "))
            quan = int(input("Enter quantity: "))
            query = "INSERT INTO cloth (SNO, cloth, pr, quan) VALUES (%s, %s, %s, %s)"
            c1.execute(query, (sno, cloth_type, pr, quan))
            conn.commit()
            print("Successfully added.")
            
        elif ch == 4:
            sno = int(input("Enter SNo to delete: "))
            query = "DELETE FROM cloth WHERE SNO = %s"
            c1.execute(query, (sno,))
            conn.commit()
            print("Successfully deleted.")
            
        elif ch == 5:
            sno = int(input("Enter SNo to update: "))
            pr = int(input("Enter new price: "))
            query = "UPDATE cloth SET pr = %s WHERE SNO = %s"
            c1.execute(query, (pr, sno))
            conn.commit()
            print("Successfully updated.")
            
    except Error as e:
        print(f"MySQL Operational Error: {e}")
    except ValueError:
        print("Data parsing error: Invalid number formatting inserted.")

def electronics():
    """Manages Electronics inventory data flows."""
    print("\n--- Electronics Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM electronics")
            records = c1.fetchall()
            if not records:
                print("No electronics hardware records found in inventory.")
            for row in records:
                print(row)
                
        elif ch == 2:
            prod_name = input("Enter electronics product name to search: ")
            query = "SELECT * FROM electronics WHERE product_name = %s"
            c1.execute(query, (prod_name,))
            records = c1.fetchall()
            if not records:
                print(f"No electronic items found matching '{prod_name}'.")
            for row in records:
                print(row)
                
        elif ch == 3:
            prod_code = input("Enter product_code (e.g., E01): ")
            elec_name = input("Enter electronic_name: ")
            pr = int(input("Enter price: "))
            quan = int(input("Enter stock/quantity: "))
            query = "INSERT INTO electronics (product_code, product_name, price, stock) VALUES (%s, %s, %s, %s)"
            c1.execute(query, (prod_code, elec_name, pr, quan))
            conn.commit()
            print("Successfully added.")
            
        elif ch == 4:
            prod_code = input("Enter product_code to delete: ")
            query = "DELETE FROM electronics WHERE product_code = %s"
            c1.execute(query, (prod_code,))
            conn.commit()
            print("Successfully deleted.")
            
        elif ch == 5:
            prod_code = input("Enter product_code to update: ")
            price = int(input("Enter new price: "))
            query = "UPDATE electronics SET price = %s WHERE product_code = %s"
            c1.execute(query, (price, prod_code))
            conn.commit()
            print("Successfully updated.")
            
    except Error as e:
        print(f"MySQL Operational Error: {e}")
    except ValueError:
        print("Data parsing error: Invalid format inputted.")

def groceries():
    """Manages Groceries warehouse items entry pipelines."""
    print("\n--- Groceries Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM groceries")
            records = c1.fetchall()
            if not records:
                print("No grocery metrics found in the current inventory.")
            for row in records:
                print(row)
                
        elif ch == 2:
            prod_name = input("Enter groceries product name to search: ")
            query = "SELECT * FROM groceries WHERE product_name = %s"
            c1.execute(query, (prod_name,))
            records = c1.fetchall()
            if not records:
                print(f"No grocery product listings found matching '{prod_name}'.")
            for row in records:
                print(row)
                
        elif ch == 3:
            prod_code = input("Enter product_code (e.g., G_1): ")
            groc_name = input("Enter groceries_name: ")
            pr = int(input("Enter price: "))
            quan = int(input("Enter stock/quantity: "))
            query = "INSERT INTO groceries (product_code, product_name, price, stock) VALUES (%s, %s, %s, %s)"
            c1.execute(query, (prod_code, groc_name, pr, quan))
            conn.commit()
            print("Successfully added.")
            
        elif ch == 4:
            prod_code = input("Enter product_code to delete: ")
            query = "DELETE FROM groceries WHERE product_code = %s"
            c1.execute(query, (prod_code,))
            conn.commit()
            print("Successfully deleted.")
            
        elif ch == 5:
            prod_code = input("Enter product_code to update: ")
            price = int(input("Enter new price: "))
            query = "UPDATE groceries SET price = %s WHERE product_code = %s"
            c1.execute(query, (price, prod_code))
            conn.commit()
            print("Successfully updated.")
            
    except Error as e:
        print(f"MySQL Operational Error: {e}")
    except ValueError:
        print("Data parsing error: Check integer allocations.")
def main_loop():
    """Infinite tracking run state interface environment."""
    while True:
        print("\n================ MAIN INVENTORY MENU ================")
        print("Press 1 for Clothes")
        print("Press 2 for Groceries")
        print("Press 3 for Electronics")
        print("Press 4 for Exit")
        
        try:
            st = int(input("Enter your choice (1-4): "))
            if st == 1:
                cloth()
            elif st == 2:
                groceries()
            elif st == 3:
                electronics()
            elif st == 4:
                print("Terminating runtime stack framework. Exiting...")
                break
            else:
                print("Selection profile error! Choose only numeric ranges 1 to 4.")
        except ValueError:
            print("Syntax parsing error. Input standard number flags.")

if __name__ == "__main__":
    # Initialize connection infrastructure and build missing databases/tables
    if establish_connection():
        # Open access gate panel checks
        if login_system():
            main_loop()
            
        # Secure cleanup closures
        if c1:
            c1.close()
        if conn and conn.is_connected():
            conn.close()
            print("MySQL connection terminated cleanly.")
