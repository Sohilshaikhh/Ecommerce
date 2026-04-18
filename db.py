import mysql.connector 
from mysql.connector import Error

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123",   # put your mysql password
        database="ecommerce"
    )
    
    if db.is_connected():
        db_info = db.get_server_info()
        print(f"Successfully connected to MySQL Server version {db_info}")
    
    db.autocommit = True
    cursor = db.cursor()
    
except Error as err:
    if err.errno == 2003:
        print("Error: Could not connect to MySQL server. Make sure MySQL is running.")
    elif err.errno == 1045:
        print("Error: Invalid username or password.")
    elif err.errno == 1049:
        print("Error: Database does not exist.")
    else:
        print(f"Error: {err}")
    
    # Create dummy objects to prevent crashes
    db = None
    cursor = None
