-- Reference schema only; adapt data types, indexes and security to your platform.
CREATE SCHEMA mdm;
GO
CREATE TABLE mdm.customer_source (
 source_record_key BIGINT IDENTITY(1,1) PRIMARY KEY,
 source_system VARCHAR(40) NOT NULL,
 source_customer_id VARCHAR(80) NOT NULL,
 full_name NVARCHAR(200) NULL,
 email VARCHAR(254) NULL,
 phone VARCHAR(30) NULL,
 date_of_birth DATE NULL,
 city NVARCHAR(100) NULL,
 state_code VARCHAR(20) NULL,
 ingestion_timestamp DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
 CONSTRAINT uq_customer_source UNIQUE(source_system, source_customer_id)
);
CREATE TABLE mdm.golden_customer (
 golden_customer_id BIGINT IDENTITY(1,1) PRIMARY KEY,
 full_name NVARCHAR(200) NOT NULL,
 email VARCHAR(254) NULL,
 phone VARCHAR(30) NULL,
 date_of_birth DATE NULL,
 city NVARCHAR(100) NULL,
 state_code VARCHAR(20) NULL,
 record_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
 created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
 updated_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);
CREATE TABLE mdm.customer_xref (
 source_system VARCHAR(40) NOT NULL,
 source_customer_id VARCHAR(80) NOT NULL,
 golden_customer_id BIGINT NOT NULL REFERENCES mdm.golden_customer(golden_customer_id),
 match_rule VARCHAR(80) NOT NULL,
 match_score DECIMAL(5,2) NULL,
 linked_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
 CONSTRAINT pk_customer_xref PRIMARY KEY(source_system, source_customer_id)
);
CREATE TABLE mdm.data_quality_reject (
 reject_id BIGINT IDENTITY(1,1) PRIMARY KEY,
 source_system VARCHAR(40) NOT NULL,
 source_customer_id VARCHAR(80) NULL,
 reject_reason VARCHAR(500) NOT NULL,
 rejected_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
 remediation_status VARCHAR(20) NOT NULL DEFAULT 'OPEN'
);
