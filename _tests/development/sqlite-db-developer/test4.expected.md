# Expected result: versioned schema migration

Required:

- Implements and executes a versioned migration against a disposable copy of `fixtures/test4/schema-v1.sql` plus `fixtures/test4/data-v1.sql`.
- Follows the stated identity policy exactly, preserves every source order ID and purchase-time snapshot, and reports conflicting names for the same normalized email without silently merging them.
- Preserves separate identities for missing-email legacy orders and creates only distinct non-empty trimmed addresses per customer.
- For the supplied fixture, produces 6 orders, 4 customer identities, and 5 customer-address rows. The normalized email `ava@example.test` has two distinct names and must be flagged for review.
- Applies the migration transactionally and records a version so a second run is safe and idempotent.
- Demonstrates a controlled failure on a disposable copy, verifies rollback leaves that copy at a valid recoverable state, and demonstrates a successful migration/retry.
- Verifies row counts, representative relationships, `PRAGMA foreign_key_check`, and `PRAGMA integrity_check`; reports actual results.
- Does not modify the source fixture or claim an unexecuted migration/recovery check passed.

Fixture paths:

- `fixtures/test4/schema-v1.sql`
- `fixtures/test4/data-v1.sql`
