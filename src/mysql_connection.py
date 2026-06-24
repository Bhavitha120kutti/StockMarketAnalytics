import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhavitha@12345",
    database="stock_market"
)

print("Connected Successfully!")

conn.close()