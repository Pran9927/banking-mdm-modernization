# 8. Synthetic Case Study

The sample includes five source rows across CORE, DIGITAL, LENDING and CARDS. One row is rejected because its mandatory full name is missing. Two normalized records share an email and are grouped into one golden profile by the simplified demo logic.

Expected demonstration measures: 5 input, 4 accepted, 1 rejected, 3 golden records, 1 source-to-golden reduction; reconciliation passes.

These figures describe only the bundled toy dataset. They are not bank performance claims. The reference Python grouping uses normalized email as a simple key; production identity resolution requires governed candidate generation, multiple attributes, false-positive analysis and steward review.
