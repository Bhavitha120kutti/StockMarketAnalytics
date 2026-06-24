import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhavitha@12345",
    database="stock_market"
)

cursor = conn.cursor()

stocks = {
    "TCS": "data/tcs_stock.csv",
    "INFOSYS": "data/infosys_stock.csv",
    "RELIANCE": "data/reliance_stock.csv"
}

for stock_name, file_path in stocks.items():

    df = pd.read_csv(file_path)

    for _, row in df.iterrows():

        sql = """
        INSERT INTO stock_prices
        (stock_name, trade_date, open_price,
         high_price, low_price, close_price, volume)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """

        values = (
            stock_name,
            str(row["Date"])[:10],
            float(row["Open"]),
            float(row["High"]),
            float(row["Low"]),
            float(row["Close"]),
            int(row["Volume"])
        )

        cursor.execute(sql, values)

conn.commit()

print("All Stock Data Loaded Successfully!")

cursor.close()
conn.close()