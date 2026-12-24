# MDM Match, Merge and Survivorship

## Illustrative match policy
Candidate score: exact email 60 points, exact normalized phone 25, exact normalized full name 15. A score at or above 60 is a candidate, not proof of identity. Production thresholds must be calibrated using labeled examples and false-positive/false-negative analysis.

## Survivorship
The demo selects non-empty values using source precedence CORE, DIGITAL, LENDING, CARDS. Production must define precedence per attribute, recency, trust scores, consent restrictions and steward overrides.

## Stewardship
Ambiguous candidates enter review. Support merge, unmerge, audit trail, reason codes and source cross-reference preservation.
