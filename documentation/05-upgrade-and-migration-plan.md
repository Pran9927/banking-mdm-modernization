# 5. Migration and Modernization Plan

1. Discover source systems, owners, volumes, data contracts and current defects.
2. Profile source data and baseline completeness, uniqueness, validity and duplication.
3. Approve canonical model, identifiers, match policy and survivorship matrix.
4. Build ingestion and parallel-load into a controlled landing zone.
5. Standardize, validate and compare source-to-target counts.
6. Run match/merge in shadow mode; steward ambiguous candidates.
7. Reconcile golden records and cross-references with business owners.
8. Cut over by consumer group with rollback and source freeze strategy.
9. Monitor quality and retire legacy feeds only after sign-off.

## Cutover gates
No unexplained count variance; approved critical-field quality; zero unresolved critical defects; tested rollback; approved access; operational runbook; and business sign-off.
