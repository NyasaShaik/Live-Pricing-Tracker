import sqlite3
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
db_file = project_folder / "database" / "pricing.db"
output_file = project_folder / "data" / "final_price_insights.csv"

connection = sqlite3.connect(db_file)

query = """
SELECT
    product_id,
    product_name,
    COUNT(DISTINCT location_id) AS store_count,
    ROUND(MIN(price), 2) AS lowest_price,
    ROUND(MAX(price), 2) AS highest_price,
    ROUND(MAX(price) - MIN(price), 2) AS price_gap
FROM prices
WHERE currency = 'EUR'
AND product_id IS NOT NULL
AND location_id IS NOT NULL
AND date >= '2026-01-01'
AND date <= '2026-12-31'
GROUP BY product_id, product_name
HAVING COUNT(DISTINCT location_id) >= 3
AND COUNT(*) >= 5
ORDER BY price_gap DESC;
"""

data = pd.read_sql_query(query, connection)

data.to_csv(output_file, index=False)

connection.close()

print("Final pricing analysis saved!")
print("Total products analysed:", len(data))
print("File:", output_file)