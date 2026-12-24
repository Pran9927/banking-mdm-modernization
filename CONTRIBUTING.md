# Contributing

1. Create a feature branch.
2. Keep sample data synthetic; never commit real customer information or secrets.
3. Add or update tests for behavior changes.
4. Run `pytest -q` and the sample pipeline locally.
5. Open a pull request describing the change, test evidence, and operational impact.

## Standards

Use clear names, small functions, deterministic transformations, and explicit reject reasons. Changes to matching thresholds or survivorship precedence require documented business rationale and regression tests.
