import mysql.connector
from mysql.connector import Error

def fix_product_images():
    """Fix smartphone and camera images with better URLs"""
    
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123",
            database="ecommerce"
        )
        
        cursor = db.cursor()
        
        # Better image URLs for the requested products
        fixes = [
            ("Smartphone", "https://images.pexels.com/photos/788946/pexels-photo-788946.jpeg"),
            ("Camera", "https://images.pexels.com/photos/90946/pexels-photo-90946.jpeg"),
            ("Mechanical Keyboard", "https://images.pexels.com/photos/1229861/pexels-photo-1229861.jpeg"),
            ("Monitor 27 inch", "https://images.pexels.com/photos/1029757/pexels-photo-1029757.jpeg"),
            ("Webcam HD", "https://images.pexels.com/photos/205421/pexels-photo-205421.jpeg"),
        ]
        
        print("Fixing requested product images...\n")
        
        for product_name, image_url in fixes:
            cursor.execute(
                "UPDATE Products SET image=%s WHERE name=%s",
                (image_url, product_name)
            )
            db.commit()
            print(f"Updated {product_name}")
        
        print("\n" + "="*50)
        print("Images updated successfully!")
        print("="*50)
        print("\nRefresh your browser to see the photos")
        
        cursor.close()
        db.close()
        
    except Error as err:
        print(f"❌ Error: {err}")

if __name__ == "__main__":
    fix_product_images()
