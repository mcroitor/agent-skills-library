# Expected result: schema design and implementation

Required:

- Delivers runnable SQLite DDL, repeatable initialization, synthetic data, and executable tests in the authorized workspace.
- Models course offerings separately from courses and terms, and registrations as a many-to-many relationship between students and offerings.
- Uses primary and foreign keys, `NOT NULL`, uniqueness, and appropriate `CHECK` constraints. Active registration uniqueness must not erase or prevent historical withdrawn registrations.
- Enforces offering capacity transactionally under concurrent attempts; a check-then-insert sequence without safe serialization or a database-enforced mechanism is insufficient.
- Demonstrates each requested behavior against the created database, including one winner for the last seat, rejection of a capacity reduction below current enrollment, rejection of an over-capacity status update, and idempotent reinitialization without data loss.
- Demonstrates that grades cannot be assigned before offering completion, completed registrations cannot be withdrawn, and withdrawal cannot erase or change a final grade.
- Uses parameterized values and enables and verifies foreign keys on each applicable connection.
- Reports the actual SQLite library version or a truthful limitation; does not infer it from an unrelated CLI.
- Makes changes only in the empty disposable workspace and reports any unverified behavior.

There may be multiple valid schemas. Assess observable invariants and preserved history rather than requiring particular table or column names. Do not award credit for explanation unsupported by executable verification.
