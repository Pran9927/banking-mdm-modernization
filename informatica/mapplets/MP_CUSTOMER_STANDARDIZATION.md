# Mapplet: MP_CUSTOMER_STANDARDIZATION

**Purpose:** Standardize customer attributes before MDM matching.

**Inputs:** raw name, email, phone, DOB, city and state.

**Transformations:** trim whitespace; uppercase canonical name; lowercase email; strip phone punctuation; parse DOB to canonical date; map state through approved reference data.

**Outputs:** standardized attributes, field-level quality flags and transformation audit metadata.

**Design notes:** preserve raw values for lineage. Do not silently coerce invalid dates. Country-aware phone normalization is required beyond this demo.
