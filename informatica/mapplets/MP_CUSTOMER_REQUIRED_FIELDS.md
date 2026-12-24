# Mapplet: MP_CUSTOMER_REQUIRED_FIELDS

**Purpose:** enforce mandatory customer identity fields.

**Rules:** source system, source customer ID and full name must be populated after trim. Generate deterministic reject codes and route failed rows to the reject target. Valid rows continue to match processing.

**Reject metadata:** batch ID, source system, source key, rule ID, reject timestamp and remediation status.
