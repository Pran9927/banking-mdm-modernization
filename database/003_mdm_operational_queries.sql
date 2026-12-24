/*
  Operational queries for database/002_customer_mdm_operational_model.sql
  Run read-only queries during validation. Stewardship decisions require an authorized operator.
*/

-- 1. Batch reconciliation: unresolved landing rows should be zero before close.
SELECT * FROM mdm.vw_batch_reconciliation ORDER BY batch_id DESC;

-- 2. Source-to-golden traceability: identify all source records contributing to a golden record.
SELECT c.golden_customer_id, c.full_name, x.source_system, x.source_customer_id,
       x.match_rule, x.match_score, x.linked_at_utc
FROM mdm.customer c
JOIN mdm.customer_xref x ON x.customer_sk = c.customer_sk AND x.is_current = 1
ORDER BY c.golden_customer_id, x.source_system;

-- 3. Open stewardship queue, highest confidence first.
SELECT candidate_id, batch_id, left_staging_id, right_staging_id,
       match_score, match_rule, match_evidence
FROM mdm.customer_match_candidate
WHERE decision = 'PENDING'
ORDER BY match_score DESC, candidate_id;

-- 4. Reject analysis by code and source.
SELECT batch_id, source_system, reject_code, COUNT_BIG(*) AS reject_count
FROM mdm.customer_reject
GROUP BY batch_id, source_system, reject_code
ORDER BY batch_id DESC, reject_count DESC;

-- 5. Detect duplicate current XREF links (should return no rows; filtered unique index also protects this).
SELECT source_system, source_customer_id, COUNT_BIG(*) AS current_links
FROM mdm.customer_xref
WHERE is_current = 1
GROUP BY source_system, source_customer_id
HAVING COUNT_BIG(*) > 1;

-- 6. Find golden records with no current source link (review / retention policy).
SELECT c.customer_sk, c.golden_customer_id, c.full_name
FROM mdm.customer c
LEFT JOIN mdm.customer_xref x ON x.customer_sk = c.customer_sk AND x.is_current = 1
WHERE x.xref_id IS NULL AND c.record_status = 'ACTIVE';

-- 7. History for one golden customer; replace the parameter value.
DECLARE @golden_customer_id VARCHAR(30) = 'GC000001';
SELECT c.golden_customer_id, h.record_version, h.change_type,
       h.before_image, h.after_image, h.changed_by, h.changed_at_utc
FROM mdm.customer c
JOIN mdm.customer_history h ON h.customer_sk = c.customer_sk
WHERE c.golden_customer_id = @golden_customer_id
ORDER BY h.record_version;
