import csv
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
METAFIELDS_FILE = BASE_DIR / "data" / "product_metafields.csv"

API_VERSION = "2026-07"

load_dotenv()

STORE_DOMAIN = os.getenv("SHOPIFY_STORE_DOMAIN")
ADMIN_TOKEN = os.getenv("SHOPIFY_ADMIN_TOKEN")

if not STORE_DOMAIN or not ADMIN_TOKEN:
    raise ValueError("Missing SHOPIFY_STORE_DOMAIN or SHOPIFY_ADMIN_TOKEN in .env")

HEADERS = {
    "X-Shopify-Access-Token": ADMIN_TOKEN,
    "Content-Type": "application/json",
}


def shopify_get(url, params=None):
    response = requests.get(url, headers=HEADERS, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def shopify_post(url, payload):
    response = requests.post(url, headers=HEADERS, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def get_all_products():
    url = f"https://{STORE_DOMAIN}/admin/api/{API_VERSION}/products.json"
    data = shopify_get(url, params={"limit": 250})
    return data.get("products", [])


def build_sku_product_map(products):
    sku_map = {}

    for product in products:
        for variant in product.get("variants", []):
            sku = variant.get("sku")
            if sku:
                sku_map[sku] = product["id"]

    return sku_map


def create_metafield(product_id, key, value, field_type):
    url = f"https://{STORE_DOMAIN}/admin/api/{API_VERSION}/products/{product_id}/metafields.json"

    payload = {
        "metafield": {
            "namespace": "custom",
            "key": key,
            "type": field_type,
            "value": str(value),
        }
    }

    return shopify_post(url, payload)


def main():
    products = get_all_products()
    sku_map = build_sku_product_map(products)

    print(f"Found {len(products)} products in Shopify")
    print(f"Mapped {len(sku_map)} SKUs")

    field_type_map = {
        "lead_time": "single_line_text_field",
        "manufacturer_part_number": "single_line_text_field",
        "material": "single_line_text_field",
        "case_pack": "number_integer",
        "primary_application": "multi_line_text_field",
        "datasheet_url": "url",
    }

    updated_count = 0
    missing_skus = []

    with METAFIELDS_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            sku = row["sku"]
            product_id = sku_map.get(sku)

            if not product_id:
                missing_skus.append(sku)
                continue

            for key, field_type in field_type_map.items():
                value = row.get(key)

                if value:
                    create_metafield(product_id, key, value, field_type)
                    updated_count += 1
                    time.sleep(0.15)

    print(f"Created/updated {updated_count} metafields")

    if missing_skus:
        print("Missing SKUs:")
        for sku in missing_skus:
            print(f"- {sku}")


if __name__ == "__main__":
    main()