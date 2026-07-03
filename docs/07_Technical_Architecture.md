# Technical Architecture

## Purpose

This document explains the technical architecture for the PrecisionPro Industrial Supply Shopify implementation.

The solution moves ERP product data into Shopify, stores technical specifications as structured metafields, and renders those fields on the storefront through Liquid.

---

## Solution Overview

```text
ERP Export CSV
        |
        v
erp_to_shopify.py
        |
        +----------------------+
        |                      |
        v                      v
Shopify Product CSV     Product Metafields CSV
        |                      |
        v                      v
Shopify Product Import  shopify_sync.py
                               |
                               v
                      Shopify Admin API
                               |
                               v
                    Product Metafields
                               |
                               v
                    Shopify Product Page
```

---

## Core Components

### ERP Source Data

The ERP export is treated as the source of truth for product data.

It includes:

- SKU
- Product name
- Description
- Category
- Manufacturer
- Unit price
- Inventory quantity
- Manufacturer part number
- Material
- Lead time
- Case pack
- Primary application
- Datasheet file

---

### Transformation Script

**File:** `scripts/erp_to_shopify.py`

This script reads the ERP export and generates Shopify-ready data files.

**Outputs**

```text
data/shopify_product_import.csv
data/product_metafields.csv
data/shopify_metafields_import.csv
```

**Responsibilities**

- Convert ERP product records into Shopify import format
- Generate product handles
- Preserve SKU-based product mapping
- Separate standard product content from technical specifications
- Prepare metafield data for synchronization

---

### Shopify Product Import

The generated Shopify product CSV is imported into Shopify to create the product catalog.

This handles:

- Product titles
- Descriptions
- Vendors
- Product types
- Prices
- SKUs
- Product status

Product types support automated collections including:

- Bearings
- Fasteners
- Pneumatics
- Motion Control
- Industrial Tools

---

### Metafield Sync Script

**File:** `scripts/shopify_sync.py`

This script connects to the Shopify Admin API and updates product metafields automatically.

**Responsibilities**

- Load product metafield data from CSV
- Retrieve Shopify products through the Admin API
- Match ERP records to Shopify products using SKU
- Create or update product metafields
- Synchronize technical specifications without manual editing

**Metafields**

- `custom.manufacturer_part_number`
- `custom.material`
- `custom.lead_time`
- `custom.case_pack`
- `custom.primary_application`
- `custom.datasheet_url`

---

### Pipeline Runner

**File:** `run_pipeline.py`

Run the complete workflow with:

```bash
python run_pipeline.py
```

Pipeline flow:

```text
Read ERP export
        |
        v
Generate Shopify product and metafield files
        |
        v
Connect to Shopify Admin API
        |
        v
Synchronize product metafields
        |
        v
Update storefront technical specifications
```

---

### Storefront Rendering

The Shopify product page includes a custom Liquid block that reads product metafields and displays them as a structured technical specification table.

Displayed fields include:

- Manufacturer Part Number
- Material
- Lead Time
- Case Pack
- Primary Application
- Datasheet download link

This keeps product descriptions concise while ensuring technical data remains structured and reusable.

---

## Technology Stack

| Layer | Technology |
|-------|------------|
| Data Source | ERP-style CSV export |
| Data Transformation | Python |
| API Integration | Shopify Admin API |
| Authentication | Admin API access token stored in `.env` |
| Storefront Platform | Shopify |
| Theme | Dawn |
| Storefront Rendering | Liquid |
| Version Control | Git / GitHub |

---

## Design Decisions

### ERP as the Source of Truth

The ERP export remains the authoritative source of product information. Shopify serves as the customer-facing commerce platform rather than the master data source.

### Metafields Instead of Product Descriptions

Technical specifications are stored in Shopify metafields rather than embedded within product descriptions.

Benefits include:

- Consistent product data
- Easier maintenance
- Flexible storefront presentation
- Support for future filtering and search
- Reusable structured information

### SKU-Based Matching

Products are matched using SKU because it is the most stable identifier shared between the ERP export and Shopify.

### Separate Product Import and Metafield Synchronization

Shopify's native CSV importer efficiently creates the product catalog, while the Admin API is used to synchronize structured technical specifications.

Separating these responsibilities keeps the workflow modular and easier to maintain.

---

## Security Notes

Sensitive credentials are stored in `.env` and excluded from version control through `.gitignore`.

The repository should never include:

```text
.env
Admin API tokens
Private app credentials
```

---

## Future Enhancements

Potential improvements include:

- Scheduled synchronization using GitHub Actions
- Inventory synchronization
- Price synchronization
- Direct ERP API integration instead of CSV exports
- Order export from Shopify back to the ERP
- Automated validation reports before synchronization
- Error logging and notification for failed API updates

---

## Summary

This implementation demonstrates a realistic B2B ecommerce integration where ERP product data is transformed with Python, synchronized into Shopify through the Admin API, and rendered on the storefront using structured metafields.

The architecture separates data transformation, synchronization, and presentation into independent components, making the solution easier to maintain and extend.
