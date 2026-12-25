import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "cleaned_prices.csv"

data = pd.read_csv(file_path)

eur_data = data[data["currency"] == "EUR"].copy()

comparison = eur_data.groupby("product_id").agg(
    product_name=("product_name", "first"),
    locations=("location_id", "nunique"),
    lowest_price=("price", "min"),
    highest_price=("price", "max")
).reset_index()

comparison = comparison[comparison["locations"] > 1].copy()

comparison["price_difference"] = (
    comparison["highest_price"] - comparison["lowest_price"]
)

comparison["difference_percentage"] = (
    comparison["price_difference"] /
    comparison["lowest_price"] * 100
)

comparison = comparison.sort_values(
    by="difference_percentage", ascending=False
)

output_file = project_folder / "data" / "price_comparison.csv"

comparison.to_csv(output_file, index=False)

print("\nComparison file saved successfully!")
print(comparison.head(10).to_string(index=False))