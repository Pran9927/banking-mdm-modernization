# 4. Source-to-Target Mapping

| Source attribute | Target attribute | Rule |
|---|---|---|
| source_system | source_system | Trim; uppercase canonical code |
| source_customer_id | source_customer_id | Preserve source identifier |
| full_name | full_name | Remove punctuation, collapse whitespace, uppercase |
| email | email | Trim and lowercase |
| phone | phone | Retain digits; normalize to last 10 digits for this demo |
| date_of_birth | date_of_birth | Parse supported formats to ISO date |
| city | city | Trim; production standardization needs reference data |
| state | state_code | Map to approved jurisdiction codes |

Mandatory: source system, source customer ID and full name. Invalid mandatory values route to rejects. Phone and date rules are illustrative and must be adapted for international formats and bank policy.
