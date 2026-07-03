import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "precisionpro_erp_export.csv"
SHOPIFY_PRODUCT_FILE = BASE_DIR / "data" / "shopify_product_import.csv"
METAFIELD_WIDE_FILE = BASE_DIR / "data" / "product_metafields.csv"
METAFIELD_LONG_FILE = BASE_DIR / "data" / "shopify_metafields_import.csv"


SHOPIFY_HEADERS = [
    "Handle", "Title", "Body (HTML)", "Vendor", "Product Category", "Type",
    "Tags", "Published", "Option1 Name", "Option1 Value", "Variant SKU",
    "Variant Inventory Qty", "Variant Price", "Variant Requires Shipping",
    "Variant Taxable", "SEO Title", "SEO Description", "Status",
]

METAFIELD_WIDE_HEADERS = [
    "handle", "sku", "lead_time", "manufacturer_part_number", "material",
    "case_pack", "primary_application", "datasheet_url",
]

METAFIELD_LONG_HEADERS = [
    "handle", "namespace", "key", "type", "value",
]


def make_handle(product_name: str) -> str:
    return (
        product_name.lower()
        .replace(" ", "-")
        .replace("/", "-")
        .replace(",", "")
        .replace("(", "")
        .replace(")", "")
        .replace("--", "-")
    )


def transform_product_row(row: dict) -> dict:
    title = row["product_name"]
    category = row["category"]

    return {
        "Handle": make_handle(title),
        "Title": title,
        "Body (HTML)": f"<p>{row['description']}</p>",
        "Vendor": row["manufacturer"],
        "Product Category": "",
        "Type": category,
        "Tags": f"{category}, B2B, Industrial, {row['manufacturer']}",
        "Published": "TRUE",
        "Option1 Name": "Title",
        "Option1 Value": "Default Title",
        "Variant SKU": row["sku"],
        "Variant Inventory Qty": row["inventory_qty"],
        "Variant Price": row["unit_price"],
        "Variant Requires Shipping": "TRUE",
        "Variant Taxable": "TRUE",
        "SEO Title": title,
        "SEO Description": f"{title} for industrial purchasing, maintenance, and manufacturing applications.",
        "Status": "active",
    }


def metafield_values(row: dict) -> dict:
    return {
        "lead_time": row["lead_time"],
        "manufacturer_part_number": row["manufacturer_part_number"],
        "material": row["material"],
        "case_pack": row["case_pack"],
        "primary_application": row["application"],
        "datasheet_url": f"https://example.com/datasheets/{row['datasheet_file']}",
    }


def transform_metafield_wide_row(row: dict) -> dict:
    values = metafield_values(row)
    return {
        "handle": make_handle(row["product_name"]),
        "sku": row["sku"],
        **values,
    }


def transform_metafield_long_rows(row: dict) -> list[dict]:
    handle = make_handle(row["product_name"])
    values = metafield_values(row)

    type_map = {
        "lead_time": "single_line_text_field",
        "manufacturer_part_number": "single_line_text_field",
        "material": "single_line_text_field",
        "case_pack": "number_integer",
        "primary_application": "multi_line_text_field",
        "datasheet_url": "url",
    }

    return [
        {
            "handle": handle,
            "namespace": "custom",
            "key": key,
            "type": type_map[key],
            "value": value,
        }
        for key, value in values.items()
    ]


def main() -> None:
    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as infile:
        rows = list(csv.DictReader(infile))

    product_rows = [transform_product_row(row) for row in rows]
    metafield_wide_rows = [transform_metafield_wide_row(row) for row in rows]

    metafield_long_rows = []
    for row in rows:
        metafield_long_rows.extend(transform_metafield_long_rows(row))

    with SHOPIFY_PRODUCT_FILE.open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=SHOPIFY_HEADERS)
        writer.writeheader()
        writer.writerows(product_rows)

    with METAFIELD_WIDE_FILE.open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=METAFIELD_WIDE_HEADERS)
        writer.writeheader()
        writer.writerows(metafield_wide_rows)

    with METAFIELD_LONG_FILE.open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=METAFIELD_LONG_HEADERS)
        writer.writeheader()
        writer.writerows(metafield_long_rows)

    print(f"Processed {len(rows)} products")
    print(f"Created {SHOPIFY_PRODUCT_FILE}")
    print(f"Created {METAFIELD_WIDE_FILE}")
    print(f"Created {METAFIELD_LONG_FILE}")
    print(f"Created {len(metafield_long_rows)} metafield rows")


if __name__ == "__main__":
    main()   