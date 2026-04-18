# ECommerce Project - Setup Instructions

## Prerequisites
- Python 3.7+
- MySQL Server
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies
```bash
pip install flask mysql-connector-python
```

### 2. Set Up Database

#### Option A: Using MySQL Command Line
```bash
mysql -u root -p < database.sql
```

#### Option B: Using MySQL Workbench
1. Open MySQL Workbench
2. Connect to your MySQL server
3. Go to File → Open SQL Script
4. Select `database.sql` file
5. Execute the script (Ctrl + Shift + Enter)

#### Option C: Manual Setup
1. Open MySQL Workbench or MySQL Command Line Client
2. Create the database:
   ```sql
   CREATE DATABASE ecommerce;
   USE ecommerce;
   ```
3. Copy and paste the contents of `database.sql` and execute

### 3. Update Database Credentials (if needed)

Edit `db.py` and update your MySQL password:
```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",  # ← Change this
    database="ecommerce"
)
```

### 4. Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## Default Test Accounts

After running the SQL script, use these credentials to test:

| Email | Password |
|-------|----------|
| john@example.com | password123 |
| jane@example.com | password123 |
| bob@example.com | password123 |

## Features

### User Features
- ✅ User Registration & Login
- ✅ Browse Products
- ✅ Search Products
- ✅ Add/Remove Items from Cart
- ✅ Place Orders
- ✅ View Order History
- ✅ User Profile Management
- ✅ Logout

### Admin Features
- ✅ Add New Products
- ✅ Manage Product Inventory

## Database Schema

### Tables
1. **Users** - User account information
2. **Products** - Product catalog
3. **Cart** - Shopping cart items
4. **Orders** - Order records
5. **Order_Items** - Items in each order

## Project Structure
```
ecommerce_project/
├── app.py              # Main Flask application
├── db.py               # Database connection
├── database.sql        # Database setup script
├── static/
│   └── style.css       # Styling
├── templates/
│   ├── register.html
│   ├── login.html
│   ├── products.html
│   ├── cart.html
│   ├── orders.html
│   ├── profile.html
│   └── admin.html
└── README.md           # This file
```

## Troubleshooting

### Error: Connection refused
- **Solution**: Make sure MySQL server is running
  ```bash
  # Windows
  net start MySQL80
  
  # Mac
  brew services start mysql
  
  # Linux
  sudo systemctl start mysql
  ```

### Error: Access denied for user 'root'
- **Solution**: Check your password in `db.py` matches your MySQL password

### Error: Database 'ecommerce' doesn't exist
- **Solution**: Run the `database.sql` script to create the database

### Error: Table 'ecommerce.Users' doesn't exist
- **Solution**: Drop and recreate the database by running `database.sql` again

## Sample Product Images

The sample data uses placeholder images from `https://via.placeholder.com/`. You can replace them with actual image URLs.

## Security Notes

⚠️ **Important**: This is a learning project. For production:
- Use environment variables for sensitive data
- Hash passwords (use werkzeug.security)
- Implement CSRF protection
- Use HTTPS
- Implement proper authentication/authorization
- Add input sanitization
- Use prepared statements (already used, good job!)

## Support

If you encounter any issues, check:
1. MySQL server is running
2. Database and tables are created
3. Flask and mysql-connector-python are installed
4. Correct database credentials in `db.py`
