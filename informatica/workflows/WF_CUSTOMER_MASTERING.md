# Workflow: WF_CUSTOMER_MASTERING

1. Initialize batch and capture source metadata.
2. Load source extract to landing.
3. Execute standardization and required-field validation.
4. Route invalid rows to reject table.
5. Generate match candidates and scores.
6. Apply approved merge and survivorship rules.
7. Persist golden customer and source cross-reference.
8. Reconcile counts and publish batch status.
9. Notify operations and data stewardship on exceptions.

Restart from the last completed idempotent stage; never publish a partially reconciled batch.
