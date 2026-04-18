import mysql.connector

conn = mysql.connector.connect(host='localhost', user='root', password='123', database='ecommerce')
cur = conn.cursor()
cur.execute('SELECT product_id, name, image FROM Products')
for row in cur.fetchall():
    print(row)
conn.close()