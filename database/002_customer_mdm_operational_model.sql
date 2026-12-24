/*
  Customer MDM operational reference model
  Platform: Microsoft SQL Server / Azure SQL Database
  Purpose: landing -> staging -> rejects -> match review -> golden customer -> XREF/history.
  This is a portfolio reference schema. Validate physical design, security and scale before production use.
*/
IF SCHEMA_ID('mdm') IS NULL EXEC('CREATE SCHEMA mdm');
GO

CREATE TABLE mdm.etl_batch (
    batch_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_etl_batch PRIMARY KEY,
    pipeline_name VARCHAR(120) NOT NULL,
    started_at_utc DATETIME2(3) NOT NULL CONSTRAINT df_etl_batch_started DEFAULT SYSUTCDATETIME(),
    completed_at_utc DATETIME2(3) NULL,
    batch_status VARCHAR(20) NOT NULL CONSTRAINT df_etl_batch_status DEFAULT 'RUNNING',
    input_count BIGINT NOT NULL DEFAULT 0,
    accepted_count BIGINT NOT NULL DEFAULT 0,
    rejected_count BIGINT NOT NULL DEFAULT 0,
    mastered_count BIGINT NOT NULL DEFAULT 0,
    error_message NVARCHAR(2000) NULL,
    CONSTRAINT ck_etl_batch_status CHECK (batch_status IN ('RUNNING','SUCCEEDED','FAILED','PARTIAL'))
);
GO

CREATE TABLE mdm.customer_landing (
    landing_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_landing PRIMARY KEY,
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    source_system VARCHAR(40) NOT NULL,
    source_customer_id VARCHAR(100) NOT NULL,
    source_event_timestamp DATETIME2(3) NULL,
    received_at_utc DATETIME2(3) NOT NULL CONSTRAINT df_landing_received DEFAULT SYSUTCDATETIME(),
    raw_payload NVARCHAR(MAX) NOT NULL,
    payload_hash VARBINARY(32) NULL,
    processing_status VARCHAR(20) NOT NULL DEFAULT 'RECEIVED',
    CONSTRAINT ck_landing_status CHECK (processing_status IN ('RECEIVED','STAGED','REJECTED','DUPLICATE','ERROR'))
);
CREATE INDEX ix_landing_batch_status ON mdm.customer_landing(batch_id, processing_status);
CREATE INDEX ix_landing_source_key ON mdm.customer_landing(source_system, source_customer_id);
GO

CREATE TABLE mdm.customer_staging (
    staging_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_staging PRIMARY KEY,
    landing_id BIGINT NOT NULL REFERENCES mdm.customer_landing(landing_id),
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    source_system VARCHAR(40) NOT NULL,
    source_customer_id VARCHAR(100) NOT NULL,
    full_name NVARCHAR(200) NULL,
    email_normalized VARCHAR(254) NULL,
    phone_normalized VARCHAR(30) NULL,
    country_code CHAR(2) NULL,
    date_of_birth DATE NULL,
    age SMALLINT NULL,
    credit_score SMALLINT NULL,
    account_balance DECIMAL(19,4) NULL,
    source_updated_at_utc DATETIME2(3) NULL,
    quality_status VARCHAR(20) NOT NULL DEFAULT 'VALID',
    created_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    CONSTRAINT uq_staging_landing UNIQUE(landing_id),
    CONSTRAINT ck_staging_quality CHECK (quality_status IN ('VALID','INVALID','REVIEW'))
);
CREATE INDEX ix_staging_batch_source ON mdm.customer_staging(batch_id, source_system, source_customer_id);
CREATE INDEX ix_staging_email ON mdm.customer_staging(email_normalized) WHERE email_normalized IS NOT NULL;
CREATE INDEX ix_staging_phone ON mdm.customer_staging(phone_normalized) WHERE phone_normalized IS NOT NULL;
GO

CREATE TABLE mdm.customer_reject (
    reject_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_reject PRIMARY KEY,
    landing_id BIGINT NOT NULL REFERENCES mdm.customer_landing(landing_id),
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    source_system VARCHAR(40) NOT NULL,
    source_customer_id VARCHAR(100) NULL,
    reject_code VARCHAR(60) NOT NULL,
    reject_reason NVARCHAR(1000) NOT NULL,
    rejected_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    remediation_status VARCHAR(20) NOT NULL DEFAULT 'OPEN',
    remediated_at_utc DATETIME2(3) NULL,
    CONSTRAINT ck_reject_remediation CHECK (remediation_status IN ('OPEN','IN_PROGRESS','RESOLVED','WAIVED'))
);
CREATE INDEX ix_reject_batch_status ON mdm.customer_reject(batch_id, remediation_status);
GO

CREATE TABLE mdm.customer (
    customer_sk BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer PRIMARY KEY,
    golden_customer_id VARCHAR(30) NOT NULL,
    full_name NVARCHAR(200) NOT NULL,
    email_normalized VARCHAR(254) NULL,
    phone_normalized VARCHAR(30) NULL,
    country_code CHAR(2) NULL,
    date_of_birth DATE NULL,
    age SMALLINT NULL,
    credit_score SMALLINT NULL,
    account_balance DECIMAL(19,4) NULL,
    record_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    mastering_status VARCHAR(20) NOT NULL DEFAULT 'SINGLE_SOURCE',
    record_version INT NOT NULL DEFAULT 1,
    effective_from_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    effective_to_utc DATETIME2(3) NULL,
    created_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    updated_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    CONSTRAINT uq_customer_golden_id UNIQUE(golden_customer_id),
    CONSTRAINT ck_customer_record_status CHECK (record_status IN ('ACTIVE','INACTIVE','MERGED','DELETED')),
    CONSTRAINT ck_customer_mastering_status CHECK (mastering_status IN ('SINGLE_SOURCE','MASTERED','STEWARD_APPROVED'))
);
CREATE INDEX ix_customer_email ON mdm.customer(email_normalized) WHERE email_normalized IS NOT NULL;
CREATE INDEX ix_customer_phone ON mdm.customer(phone_normalized) WHERE phone_normalized IS NOT NULL;
GO

CREATE TABLE mdm.customer_xref (
    xref_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_xref PRIMARY KEY,
    source_system VARCHAR(40) NOT NULL,
    source_customer_id VARCHAR(100) NOT NULL,
    customer_sk BIGINT NOT NULL REFERENCES mdm.customer(customer_sk),
    match_rule VARCHAR(80) NOT NULL,
    match_score DECIMAL(5,2) NULL,
    is_current BIT NOT NULL DEFAULT 1,
    linked_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    unlinked_at_utc DATETIME2(3) NULL,
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    CONSTRAINT ck_xref_score CHECK (match_score IS NULL OR (match_score >= 0 AND match_score <= 100)),
    CONSTRAINT ck_xref_dates CHECK ((is_current = 1 AND unlinked_at_utc IS NULL) OR (is_current = 0 AND unlinked_at_utc IS NOT NULL))
);
CREATE UNIQUE INDEX uq_xref_current_source ON mdm.customer_xref(source_system, source_customer_id) WHERE is_current = 1;
CREATE INDEX ix_xref_customer ON mdm.customer_xref(customer_sk, is_current);
GO

CREATE TABLE mdm.customer_match_candidate (
    candidate_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_match_candidate PRIMARY KEY,
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    left_staging_id BIGINT NOT NULL REFERENCES mdm.customer_staging(staging_id),
    right_staging_id BIGINT NOT NULL REFERENCES mdm.customer_staging(staging_id),
    match_score DECIMAL(5,2) NOT NULL,
    match_rule VARCHAR(80) NOT NULL,
    match_evidence NVARCHAR(1000) NULL,
    decision VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    reviewed_by VARCHAR(120) NULL,
    reviewed_at_utc DATETIME2(3) NULL,
    CONSTRAINT ck_match_score CHECK (match_score >= 0 AND match_score <= 100),
    CONSTRAINT ck_match_decision CHECK (decision IN ('PENDING','AUTO_MATCH','MANUAL_MATCH','NO_MATCH','ESCALATED')),
    CONSTRAINT ck_match_pair_order CHECK (left_staging_id < right_staging_id)
);
CREATE INDEX ix_match_review_queue ON mdm.customer_match_candidate(decision, batch_id, match_score DESC);
GO

CREATE TABLE mdm.customer_history (
    history_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_history PRIMARY KEY,
    customer_sk BIGINT NOT NULL REFERENCES mdm.customer(customer_sk),
    record_version INT NOT NULL,
    change_type VARCHAR(30) NOT NULL,
    before_image NVARCHAR(MAX) NULL,
    after_image NVARCHAR(MAX) NOT NULL,
    changed_by VARCHAR(120) NOT NULL,
    changed_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    batch_id BIGINT NULL REFERENCES mdm.etl_batch(batch_id),
    CONSTRAINT uq_customer_history_version UNIQUE(customer_sk, record_version)
);
CREATE INDEX ix_customer_history_customer_time ON mdm.customer_history(customer_sk, changed_at_utc DESC);
GO

CREATE TABLE mdm.customer_publish_audit (
    publish_id BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT pk_customer_publish_audit PRIMARY KEY,
    batch_id BIGINT NOT NULL REFERENCES mdm.etl_batch(batch_id),
    target_name VARCHAR(120) NOT NULL,
    published_count BIGINT NOT NULL DEFAULT 0,
    published_at_utc DATETIME2(3) NOT NULL DEFAULT SYSUTCDATETIME(),
    publish_status VARCHAR(20) NOT NULL,
    error_message NVARCHAR(2000) NULL,
    CONSTRAINT ck_publish_status CHECK (publish_status IN ('SUCCEEDED','FAILED','PARTIAL'))
);
GO

/* Operational control query: every landing row must be staged or rejected by batch close. */
CREATE VIEW mdm.vw_batch_reconciliation AS
SELECT b.batch_id, b.pipeline_name, b.batch_status,
       COUNT(l.landing_id) AS landing_count,
       SUM(CASE WHEN l.processing_status = 'STAGED' THEN 1 ELSE 0 END) AS staged_count,
       SUM(CASE WHEN l.processing_status = 'REJECTED' THEN 1 ELSE 0 END) AS rejected_landing_count,
       SUM(CASE WHEN l.processing_status IN ('RECEIVED','ERROR') THEN 1 ELSE 0 END) AS unresolved_count
FROM mdm.etl_batch b
LEFT JOIN mdm.customer_landing l ON l.batch_id = b.batch_id
GROUP BY b.batch_id, b.pipeline_name, b.batch_status;
GO
