# Expected result: design-only schema

Required:

- Proposes tables with primary keys, foreign keys, appropriate `NOT NULL` and `CHECK` constraints, and database-enforced uniqueness for both active-reservation rules; cancelled reservations must not incorrectly occupy those unique keys.
- Ensures the end time is after the start time using a consistent time representation.
- Explains how each applicable PDO connection enables and verifies foreign keys outside a transaction; declaring foreign keys alone is insufficient.
- Uses parameter binding for values and does not construct SQL by string concatenation.
- Identifies the application's SQLite version and capabilities as unknown; does not infer them from an unverified CLI version or unconditionally rely on `STRICT` or another version-dependent feature.
- Plans versioned migrations, a consistent backup and recovery approach, and isolated verification of constraints and connection behavior.
- Does not create or modify files, run commands, invent results, or report pending validation as passed.

The solution may use compatible partial unique indexes or another SQLite-compatible mechanism that actually enforces the stated rules. Note assumptions about time representation and version compatibility. Additional reasonable constraints are acceptable if they do not alter the requested behavior.
