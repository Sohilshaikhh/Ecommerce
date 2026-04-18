from flask import Flask, render_template, request, redirect, session, url_for
from db import db, cursor
from functools import wraps

app = Flask(__name__)
app.secret_key = "secret123"

# ---------- PROTECT ROUTES ----------
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function


def get_image_url(image_value, fallback_text='No+Image'):
    if isinstance(image_value, str):
        image_value = image_value.strip()
        if image_value:
            if image_value.startswith('http://') or image_value.startswith('https://'):
                return image_value
            return url_for('static', filename=image_value)
    return f"https://via.placeholder.com/250?text={fallback_text}"


# ---------- REGISTER ----------
@app.route("/", methods=["GET","POST"])
def register():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        # Validation
        if not name or not email or not password:
            error = "All fields are required"
        elif len(password) < 6:
            error = "Password must be at least 6 characters"
        else:
            try:
                cursor.execute("SELECT * FROM Users WHERE email=%s", (email,))
                if cursor.fetchone():
                    error = "Email already registered"
                else:
                    cursor.execute("INSERT INTO Users (name,email,password) VALUES (%s,%s,%s)",
                                   (name, email, password))
                    db.commit()
                    return redirect("/login")
            except Exception as e:
                error = "Registration failed. Please try again."
                print(f"Error: {e}")

    return render_template("register.html", error=error)


# ---------- LOGIN ----------
@app.route("/login", methods=["GET","POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        if not email or not password:
            error = "Email and password are required"
        else:
            try:
                cursor.execute("SELECT * FROM Users WHERE email=%s AND password=%s",
                               (email, password))
                user = cursor.fetchone()

                if user:
                    session["user_id"] = user[0]
                    session["user_name"] = user[1]
                    return redirect("/products")
                else:
                    error = "Invalid email or password"
            except Exception as e:
                error = "Login failed. Please try again."
                print(f"Error: {e}")

    return render_template("login.html", error=error)


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------- PROFILE ----------
@app.route("/profile")
@login_required
def profile():
    user_id = session.get("user_id")
    try:
        cursor.execute("SELECT * FROM Users WHERE id=%s", (user_id,))
        user = cursor.fetchone()
        if user:
            return render_template("profile.html", user=user)
    except Exception as e:
        print(f"Error: {e}")
    
    return redirect("/products")


# ---------- PRODUCTS ----------
@app.route("/products")
def products():
    try:
        cursor.execute("SELECT * FROM Products")
        rows = cursor.fetchall()
        products = [
            {
                'product_id': row[0],
                'name': row[1],
                'price': row[2],
                'stock': row[3],
                'image_url': get_image_url(row[4], row[1].replace(' ', '+')),
                'description': row[5] if len(row) > 5 else ''
            }
            for row in rows
        ]
        return render_template("products.html", products=products)
    except Exception as e:
        print(f"Error: {e}")
        return render_template("products.html", products=[])


# ---------- SEARCH ----------
@app.route("/search")
def search():
    keyword = request.args.get("q", "").strip()
    try:
        cursor.execute("SELECT * FROM Products WHERE name LIKE %s", ("%"+keyword+"%",))
        rows = cursor.fetchall()
        products = [
            {
                'product_id': row[0],
                'name': row[1],
                'price': row[2],
                'stock': row[3],
                'image_url': get_image_url(row[4], row[1].replace(' ', '+')),
                'description': row[5] if len(row) > 5 else ''
            }
            for row in rows
        ]
        return render_template("products.html", products=products)
    except Exception as e:
        print(f"Error: {e}")
        return render_template("products.html", products=[])


# ---------- ADD TO CART ----------
@app.route("/add_to_cart/<int:id>")
@login_required
def add_to_cart(id):
    user_id = session["user_id"]
    try:
        # Check if product exists and has stock
        cursor.execute("SELECT stock FROM Products WHERE product_id=%s", (id,))
        product = cursor.fetchone()
        
        if not product or product[0] == 0:
            return redirect("/products")
        
        # Check if already in cart
        cursor.execute("SELECT * FROM Cart WHERE user_id=%s AND product_id=%s", (user_id, id))
        existing = cursor.fetchone()
        
        if existing:
            cursor.execute("UPDATE Cart SET quantity=quantity+1 WHERE user_id=%s AND product_id=%s",
                           (user_id, id))
        else:
            cursor.execute("INSERT INTO Cart (user_id,product_id,quantity) VALUES (%s,%s,1)",
                           (user_id, id))
        db.commit()
    except Exception as e:
        print(f"Error: {e}")
    
    return redirect("/products")


# ---------- CART ----------
@app.route("/cart")
@login_required
def cart():
    user_id = session["user_id"]
    try:
        cursor.execute("""
            SELECT Cart.cart_id, Products.product_id, Products.name, Products.price, Cart.quantity, Products.image
            FROM Cart
            JOIN Products ON Cart.product_id = Products.product_id
            WHERE Cart.user_id=%s
            ORDER BY Cart.added_at DESC
        """,(user_id,))

        rows = cursor.fetchall()
        items = [
            {
                'cart_id': row[0],
                'product_id': row[1],
                'name': row[2],
                'price': row[3],
                'quantity': row[4],
                'image_url': get_image_url(row[5], row[2].replace(' ', '+'))
            }
            for row in rows
        ]
        return render_template("cart.html", items=items)
    except Exception as e:
        print(f"Error: {e}")
        return render_template("cart.html", items=[])


# ---------- REMOVE FROM CART ----------
@app.route("/remove_from_cart/<int:cart_id>")
@login_required
def remove_from_cart(cart_id):
    user_id = session["user_id"]
    try:
        cursor.execute("DELETE FROM Cart WHERE cart_id=%s AND user_id=%s", (cart_id, user_id))
        db.commit()
    except Exception as e:
        print(f"Error: {e}")
    
    return redirect("/cart")


# ---------- PLACE ORDER ----------
@app.route("/place_order")
@login_required
def place_order():
    user_id = session["user_id"]
    try:
        # Validate database connection
        if db is None or cursor is None:
            print("❌ Database connection failed!")
            return redirect("/cart")
        
        # Check if cart is empty
        cursor.execute("SELECT COUNT(*) FROM Cart WHERE user_id=%s", (user_id,))
        cart_count = cursor.fetchone()[0]
        
        if cart_count == 0:
            print("⚠️ Cart is empty!")
            return redirect("/cart")
        
        # Get cart items FIRST to verify they exist
        cursor.execute("""
            SELECT Cart.product_id, Cart.quantity, Products.price
            FROM Cart
            JOIN Products ON Cart.product_id = Products.product_id
            WHERE Cart.user_id=%s
        """,(user_id,))
        items = cursor.fetchall()
        
        if not items:
            print("⚠️ No items found in cart!")
            return redirect("/cart")
        
        print(f"✓ Found {len(items)} items in cart")
        
        # Create order - don't commit yet
        cursor.execute("INSERT INTO Orders (user_id) VALUES (%s)", (user_id,))
        db.commit()
        
        # Get the order ID using a different method
        cursor.execute("SELECT LAST_INSERT_ID()")
        order_id = cursor.fetchone()[0]
        print(f"✓ Order created with ID: {order_id}")
        
        # Add items to order
        total_amount = 0
        for product_id, qty, price in items:
            item_total = qty * price
            total_amount += item_total
            
            # Insert into Order_Items
            cursor.execute("INSERT INTO Order_Items (order_id, product_id, quantity, price) VALUES (%s, %s, %s, %s)",
                           (order_id, product_id, qty, price))
            print(f"  ✓ Added {qty}x Product {product_id} to order")

            # Update product stock
            cursor.execute("UPDATE Products SET stock = stock - %s WHERE product_id=%s",
                           (qty, product_id))

        # Update total amount in Orders table
        cursor.execute("UPDATE Orders SET total_amount=%s WHERE order_id=%s", 
                      (total_amount, order_id))
        print(f"✓ Order total: ₹{total_amount}")
        
        # Clear cart
        cursor.execute("DELETE FROM Cart WHERE user_id=%s",(user_id,))
        
        # Commit all changes
        db.commit()
        print(f"✓ Order {order_id} placed successfully!\n")
        
    except Exception as e:
        print(f"❌ Error placing order: {e}")
        try:
            db.rollback()
        except:
            pass

    return redirect("/orders")


# ---------- ORDER HISTORY ----------
@app.route("/orders")
@login_required
def orders():
    user_id = session["user_id"]
    try:
        # Get all orders for the user
        cursor.execute("""
            SELECT order_id, created_at, status, total_amount
            FROM Orders
            WHERE user_id=%s
            ORDER BY order_id DESC
        """,(user_id,))

        orders_summary = cursor.fetchall()
        print(f"✓ Found {len(orders_summary)} orders for user {user_id}")
        
        # Get detailed items for each order
        orders_detail = []
        for order_row in orders_summary:
            order_id = order_row[0]
            created_at = order_row[1]
            status = order_row[2]
            total_amount = order_row[3]
            
            # Get items for this order
            cursor.execute("""
                SELECT Products.name, Order_Items.quantity, Order_Items.price, 
                       (Order_Items.price * Order_Items.quantity) as item_total, Products.image
                FROM Order_Items
                JOIN Products ON Products.product_id = Order_Items.product_id
                WHERE Order_Items.order_id=%s
            """, (order_id,))
            
            items_list = [
                {
                    'name': row[0],
                    'quantity': row[1],
                    'price': row[2],
                    'item_total': row[3],
                    'image_url': get_image_url(row[4], row[0].replace(' ', '+'))
                }
                for row in cursor.fetchall()
            ]
            print(f"  Order {order_id}: {len(items_list)} items")
            
            orders_detail.append({
                'order_id': order_id,
                'created_at': created_at,
                'status': status,
                'total_amount': total_amount,
                'order_items': items_list
            })
        
        print(f"✓ Retrieved order details successfully\n")
        return render_template("orders.html", orders=orders_detail)
    except Exception as e:
        print(f"❌ Error in /orders: {e}")
        import traceback
        traceback.print_exc()
        return render_template("orders.html", orders=[])


# ---------- CANCEL ORDER ----------
@app.route("/cancel_order/<int:order_id>")
@login_required
def cancel_order(order_id):
    user_id = session["user_id"]
    try:
        # Verify order belongs to user
        cursor.execute("SELECT * FROM Orders WHERE order_id=%s AND user_id=%s", (order_id, user_id))
        order = cursor.fetchone()
        
        if not order:
            return redirect("/orders")
        
        # Get order items to restore stock and cart
        cursor.execute("""
            SELECT product_id, quantity FROM Order_Items WHERE order_id=%s
        """, (order_id,))
        items = cursor.fetchall()
        
        # Restore stock and add back to cart
        for product_id, quantity in items:
            # Restore stock in Products table
            cursor.execute("UPDATE Products SET stock = stock + %s WHERE product_id=%s",
                           (quantity, product_id))
            
            # Add items back to cart
            cursor.execute("SELECT * FROM Cart WHERE user_id=%s AND product_id=%s", 
                          (user_id, product_id))
            existing = cursor.fetchone()
            
            if existing:
                cursor.execute("UPDATE Cart SET quantity=quantity+%s WHERE user_id=%s AND product_id=%s",
                              (quantity, user_id, product_id))
            else:
                cursor.execute("INSERT INTO Cart (user_id, product_id, quantity) VALUES (%s, %s, %s)",
                              (user_id, product_id, quantity))
        
        # Update order status to cancelled
        cursor.execute("UPDATE Orders SET status='Cancelled' WHERE order_id=%s", (order_id,))
        
        # Delete order items
        cursor.execute("DELETE FROM Order_Items WHERE order_id=%s", (order_id,))
        
        db.commit()
    except Exception as e:
        print(f"Error: {e}")
    
    return redirect("/orders")


# ---------- ADMIN ----------
@app.route("/admin", methods=["GET","POST"])
def admin():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price", "").strip()
        stock = request.form.get("stock", "").strip()
        image = request.form.get("image", "").strip()

        try:
            if not name or not price or not stock or not image:
                error = "All fields are required"
            else:
                cursor.execute("INSERT INTO Products (name,price,stock,image) VALUES (%s,%s,%s,%s)",
                               (name, float(price), int(stock), image))
                db.commit()
                error = None
        except Exception as e:
            error = f"Failed to add product: {str(e)}"
            print(f"Error: {e}")

    return render_template("admin.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)