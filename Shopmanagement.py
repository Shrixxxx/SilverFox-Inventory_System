import sys
import mysql.connector
from mysql.connector import Error

# Global connection and cursor variables
conn = None
c1 = None

def establish_connection():
    """Initializes connection to the MySQL database."""
    global conn, c1
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            passwd='1313',
            database='silverfox'
        )
        if conn.is_connected():
            print('Successfully Connected to MySQL database.')
            c1 = conn.cursor()
            return True
    except Error as e:
        print(f"Database Connection Error: {e}")
        return False

def login_system():
    """Handles the user login screen."""
    print("\n" + "*" * 53)
    print("Welcome to Silverfox Shop")
    print("" * 53)
    
    print("Press 1 for login")
    print("Press 2 for exit")
    
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            u = input("Enter your username: ")
            pwd = input("Enter your password: ")
            if u == "sss" and pwd == "12378":
                print("Successfully logged in.")
                return True
            else:
                print("Wrong username or password.")
                return False
        else:
            print("Exiting application...")
            sys.exit()
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return False

def cloth():
    """Manages Cloth inventory operations."""
    print("\n--- Cloth Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM cloth")
            records = c1.fetchall()
            for row in records:
                print(row)
                
        elif ch == 2:
            cloth_name = input("Enter cloth type to search: ")
            query = "SELECT * FROM cloth WHERE cloth = %s"
            c1.execute(query, (cloth_name,))
            records = c1.fetchall()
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
        print(f"MySQL Error: {e}")
    except ValueError:
        print("Invalid text/number format inputted.")

def electronics():
    """Manages Electronics inventory operations."""
    print("\n--- Electronics Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM electronics")
            records = c1.fetchall()
            for row in records:
                print(row)
                
        elif ch == 2:
            prod_name = input("Enter electronics product name to search: ")
            query = "SELECT * FROM electronics WHERE product_name = %s"
            c1.execute(query, (prod_name,))
            records = c1.fetchall()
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
            # Fixed table name configuration error from original code blueprint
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
        print(f"MySQL Error: {e}")
    except ValueError:
        print("Invalid text/number format inputted.")

def groceries():
    """Manages Groceries inventory operations."""
    print("\n--- Groceries Management Menu ---")
    print("1. Show Details\n2. Search Record\n3. Insert Record\n4. Delete Record\n5. Update Record")
    try:
        ch = int(input("Enter your choice (1-5): "))
        
        if ch == 1:
            c1.execute("SELECT * FROM groceries")
            records = c1.fetchall()
            for row in records:
                print(row)
                
        elif ch == 2:
            prod_name = input("Enter groceries product name to search: ")
            query = "SELECT * FROM groceries WHERE product_name = %s"
            c1.execute(query, (prod_name,))
            records = c1.fetchall()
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
        print(f"MySQL Error: {e}")
    except ValueError:
        print("Invalid text/number format inputted.")

def main_loop():
    """Main program control loop."""
    while True:
        print("\n================ MAIN MENU ================")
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
                print("Closing data pipelines and exiting...")
                break
            else:
                print("Invalid operational choice. Choose options 1 to 4.")
        except ValueError:
            print("Please enter a valid numeric option.")

if __name__ == "__main__":
    # 1. Establish connection to local database engine
    if establish_connection():
        # 2. Check credentials entry gate
        if login_system():
            # 3. Enter main operation app ecosystem
            main_loop()
            
        # Cleanup links upon application termination
        if c1:
            c1.close()
        if conn and conn.is_connected():
            conn.close()
            print("MySQL connection terminated cleanly.")
