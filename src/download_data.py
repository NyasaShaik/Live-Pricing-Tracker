import requests
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "raw"

files = {
    "prices": "https://prices.openfoodfacts.org/data/prices.jsonl.gz",
    "locations": "https://prices.openfoodfacts.org/data/locations.jsonl.gz",
    "products": "https://prices.openfoodfacts.org/data/products.jsonl.gz"
}

for name, url in files.items():
    print("Downloading:", name)

    response = requests.get(url, stream=True, timeout=180)
    response.raise_for_status()

    with open(data_folder / f"{name}.jsonl.gz", "wb") as file:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                file.write(chunk)

    print(name, "downloaded!")

print("All downloads completed!")