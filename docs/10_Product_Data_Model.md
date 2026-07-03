# Product Data Model

## Objective

One of PrecisionPro Industrial Supply's biggest challenges was that valuable product information existed inside their ERP but was not consistently available to customers shopping online.

Rather than treating Shopify as the source of truth, the implementation treats the ERP as the master product system. Shopify becomes the customer-facing platform that exposes the right information in a structured and maintainable way.

---

# Product Data Flow

ERP Product Master
        ↓
Transformation Pipeline (Python)
        ↓
Shopify Product
        ↓
Product Metafields
        ↓
Customer Product Page

---

# Standard Shopify Fields

| ERP Field | Shopify Field | Purpose |
|------------|---------------|---------|
| Product Name | Title | Customer-facing product name |
| Description | Description | Overview of the product |
| SKU | Variant SKU | Inventory and order management |
| Manufacturer | Vendor | Supplier information |
| Category | Product Type | Automatic collection assignment |
| Unit Price | Variant Price | Customer pricing |
| Inventory Quantity | Inventory | Stock availability |
| Status | Product Status | Controls product visibility |

---

# Custom Product Attributes (Metafields)

| ERP Field | Shopify Metafield | Displayed To Customer | Purpose |
|------------|-------------------|----------------------|---------|
| Lead Time | Lead Time | Yes | Sets customer delivery expectations |
| Manufacturer Part Number | Manufacturer Part Number | Yes | Helps customers match replacement parts |
| Material | Material | Yes | Technical product specification |
| Case Pack | Case Pack | Yes | Supports B2B purchasing decisions |
| Primary Application | Primary Application | Yes | Helps customers determine product suitability |
| Datasheet URL | Datasheet | Yes | Provides downloadable technical documentation |

---

# Why Metafields?

Instead of embedding technical information directly inside long product descriptions, custom metafields provide structured product data that can be displayed consistently across the storefront.

This approach improves:

- Product consistency
- Data maintainability
- Theme flexibility
- Future ERP integrations
- Customer search experience

---

# Automatic Product Organization

Collections are generated automatically using the Product Type field imported from the ERP.

This ensures that future product imports are categorized automatically without requiring manual maintenance.

Current collections include:

- Bearings
- Fasteners
- Pneumatics
- Motion Control
- Industrial Tools

---

# Design Principles

This implementation follows several architectural principles:

- ERP remains the system of record.
- Shopify acts as the customer experience layer.
- Product data is structured rather than embedded in free-text descriptions.
- Business rules drive catalog organization.
- Product information is designed for scalability as additional products are introduced.