# 1. Project Charter

## Purpose
Create a governed customer master across fictional banking source systems so downstream servicing, analytics and compliance processes can reference consistent customer identities.

## Scope
In scope: customer profile ingestion, normalization, validation, duplicate detection, match/merge, survivorship, cross-reference management, reconciliation and operational controls. Out of scope: real customer data, payment processing, account ledger migration and production deployment.

## Outcomes
- Reduce duplicate customer profiles in the mastered dataset.
- Make source-to-golden lineage traceable.
- Route invalid records to a controlled reject process.
- Establish repeatable batch execution and measurable quality controls.

## Stakeholders
Business data owner, MDM product owner, data engineering, source application owners, data stewards, security, operations and audit.

## Assumptions and constraints
Source systems provide stable identifiers and agreed extracts. Data owners approve matching and survivorship policies. This repository is a synthetic portfolio reference, not a real bank implementation.
