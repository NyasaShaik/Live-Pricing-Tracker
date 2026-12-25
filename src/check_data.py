import pandas as pd

file_path = "data/raw/prices.jsonl.gz"

data = pd.read_json(
    file_path,
    lines=True,
    compression="gzip",
    nrows=1000
)

print("Missing prices:")
print(data["price"].isnull().sum())

print("\nMissing product names:")
print(data["product_name"].isnull().sum())

print("\nMissing currencies:")
print(data["currency"].isnull().sum())