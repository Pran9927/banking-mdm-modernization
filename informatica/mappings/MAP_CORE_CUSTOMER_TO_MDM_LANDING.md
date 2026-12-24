# Mapping: MAP_CORE_CUSTOMER_TO_MDM_LANDING

**Source:** core banking customer extract.

**Targets:** immutable raw landing and standardized customer staging.

**Flow:** source qualifier → audit metadata → datatype validation → standardization mapplet → required-field mapplet → valid/reject router → staging targets.

**Operational controls:** parameterized source path, batch ID, reject threshold, row-count audit and restart-safe file handling. This document is a mapping specification, not an exported Informatica mapping package.
