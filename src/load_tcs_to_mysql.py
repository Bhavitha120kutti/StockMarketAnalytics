import pandas as pd
import mysql.connector

df = pd.read_csv("data/tcs_stock.csv")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhavitha@12345",
    database="stock_market"
)

cursor = conn.cursor()

for _, row in df.iterrows():

    sql = """
    INSERT INTO stock_prices
    (stock_name, trade_date, open_price,
     high_price, low_price, close_price, volume)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        "TCS",
        str(row["Date"])[:10],
        float(row["Open"]),
        float(row["High"]),
        float(row["Low"]),
        float(row["Close"]),
        int(row["Volume"])
    )

    cursor.execute(sql, values)

conn.commit()

print("TCS Data Inserted Successfully!")

cursor.close()
conn.close()