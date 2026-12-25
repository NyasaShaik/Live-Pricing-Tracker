import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "data" / "raw" / "prices.jsonl.gz"
output_file = project_folder / "data" / "cleaned_prices.csv"

print("Reading price data...")

data = pd.read_json(
    input_file,
    lines=True,
    compression="gzip"
)

print("Original records:", len(data))

# Remove records with missing important information
data = data.dropna(subset=["price", "product_name", "currency"])

# Remove invalid or zero prices
data = data[data["price"] > 0]

data.to_csv(output_file, index=False)

print("Cleaned records:", len(data))
print("Cleaned data saved successfully!")