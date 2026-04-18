import mysql.connector
from mysql.connector import Error

def create_database():
    """Create and populate database using Python"""
    
    # First, connect without selecting database to create it
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123"  # Change this to your MySQL password if different
        )
        
        cursor = db.cursor()
        
        # Read the SQL file
        with open('database.sql', 'r') as sql_file:
            sql_script = sql_file.read()
        
        # Execute all statements
        for statement in sql_script.split(';'):
            statement = statement.strip()
            if statement:
                try:
                    cursor.execute(statement)
                    db.commit()
                    print(f"✓ Executed: {statement[:60]}...")
                except Error as err:
                    if "Unknown database" in str(err):
                        print(f"⚠ Database creation in progress...")
                    else:
                        print(f"✗ Error: {err}")
                        db.rollback()
        
        cursor.close()
        db.close()
        
        print("\n" + "="*50)
        print("✅ Database setup completed successfully!")
        print("="*50)
        print("\nTest Accounts:")
        print("  Email: john@example.com")
        print("  Email: jane@example.com")
        print("  Email: bob@example.com")
        print("  Password: password123")
        print("\nYou can now run: python app.py")
        
    except Error as err:
        print(f"\n❌ Connection Error: {err}")
        print("\nMake sure:")
        print("  1. MySQL server is running")
        print("  2. Username is 'root'")
        print("  3. Password in this script matches your MySQL password")
        print("  4. database.sql is in the same directory")

if __name__ == "__main__":
    print("🗄️  Setting up ECommerce Database...\n")
    create_database()
