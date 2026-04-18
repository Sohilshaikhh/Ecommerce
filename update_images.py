import mysql.connector
from mysql.connector import Error

def update_product_images():
    """Update product images with real image URLs and add more products"""
    
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123",
            database="ecommerce"
        )
        
        cursor = db.cursor()
        
        # Real product image URLs from Unsplash and other sources
        products_data = [
            ("Laptop", 45000.00, 15, "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=500&fit=crop", "High-performance laptop with 16GB RAM"),
            ("Smartphone", 25000.00, 30, "https://images.unsplash.com/photo-1511707267537-b85faf00021e?w=500&h=500&fit=crop", "Latest 5G enabled smartphone"),
            ("Headphones", 5000.00, 50, "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop", "Wireless noise-cancelling headphones"),
            ("Tablet", 35000.00, 20, "https://images.unsplash.com/photo-1561070791-2526d30994b5?w=500&h=500&fit=crop", "10-inch high-resolution tablet"),
            ("Smart Watch", 15000.00, 25, "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=500&fit=crop", "Fitness tracking smart watch"),
            ("Camera", 55000.00, 10, "https://images.unsplash.com/photo-1606933248051-5ce98adc2ecf?w=500&h=500&fit=crop", "Professional DSLR camera"),
            ("USB-C Cable", 800.00, 100, "https://images.unsplash.com/photo-1625948515291-69613efd103f?w=500&h=500&fit=crop", "Fast charging USB-C cable"),
            ("Screen Protector", 500.00, 200, "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500&h=500&fit=crop", "Tempered glass screen protector"),
            ("Mechanical Keyboard", 8000.00, 40, "https://images.unsplash.com/photo-1587829191301-64c69b340615?w=500&h=500&fit=crop", "RGB mechanical gaming keyboard"),
            ("Wireless Mouse", 2500.00, 60, "https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&h=500&fit=crop", "Ergonomic wireless mouse"),
            ("Monitor 27 inch", 22000.00, 15, "https://images.unsplash.com/photo-1545670423-f3e667b8c2e7?w=500&h=500&fit=crop", "4K IPS display monitor"),
            ("Webcam HD", 4000.00, 35, "https://images.unsplash.com/photo-1598920917994-14ae3a083e1d?w=500&h=500&fit=crop", "1080p HD webcam with microphone"),
            ("Portable Speaker", 6000.00, 45, "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500&h=500&fit=crop", "Bluetooth portable speaker"),
            ("Power Bank", 3000.00, 80, "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=500&h=500&fit=crop", "20000mAh fast charging power bank"),
            ("Laptop Stand", 1500.00, 50, "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&h=500&fit=crop", "Adjustable aluminum laptop stand"),
            ("Phone Case", 1200.00, 100, "https://images.unsplash.com/photo-1592286927505-1def25115558?w=500&h=500&fit=crop", "Premium protective phone case"),
        ]
        
        print("🖼️  Adding all products with real photos...\n")
        
        # First, delete existing products
        cursor.execute("DELETE FROM Products")
        db.commit()
        print("✓ Cleared old products")
        
        # Insert all products
        for product_name, price, stock, image_url, description in products_data:
            cursor.execute(
                "INSERT INTO Products (name, price, stock, image, description) VALUES (%s,%s,%s,%s,%s)",
                (product_name, price, stock, image_url, description)
            )
            db.commit()
            print(f"✓ Added {product_name} - ₹{price}")
        
        print("\n" + "="*50)
        print("✅ All products added with real images!")
        print("="*50)
        print(f"\nTotal Products: {len(products_data)}")
        print("\nRefresh your browser to see all products!")
        
        cursor.close()
        db.close()
        
    except Error as err:
        print(f"❌ Error: {err}")
        print("\nMake sure MySQL is running and credentials are correct")

if __name__ == "__main__":
    update_product_images()
