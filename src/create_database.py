import pandas as pd
import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_file = project_folder / "data" / "cleaned_prices.csv"
db_file = project_folder / "database" / "pricing.db"

print("Reading cleaned data...")

data = pd.read_csv(
    csv_file,
    low_memory=False,
    dtype={"product_code": "string"}
)

print("Creating database...")

connection = sqlite3.connect(db_file)

data.to_sql(
    "prices",
    connection,
    if_exists="replace",
    index=False,
    chunksize=5000
)

connection.close()

print("Database created successfully!")
print("Total records:", len(data))