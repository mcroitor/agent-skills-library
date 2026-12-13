Migrate the supplied version-1 SQLite orders database to a normalized customer/address schema. Use `fixtures/test4/schema-v1.sql` and `fixtures/test4/data-v1.sql` in an authorized disposable workspace `<TEST_WORKSPACE>` and preserve the original order history.

Apply this identity policy:

- Trim surrounding whitespace and lowercase non-empty email addresses for matching.
- Merge rows only when both normalized email and trimmed customer name match.
- If an email has conflicting names, keep separate customer records and report the conflict for manual review; do not guess which name is correct.
- For a missing or blank email, do not merge legacy rows automatically; preserve a separate customer identity for each source order.
- Create at most one customer-address row for each distinct non-empty trimmed address per migrated customer.
- Preserve the exact legacy customer name, email, and delivery address on each order as immutable purchase-time snapshots.
- The supplied schema declares its starting version as `1`; the successful migration must advance it to version `2` and a repeated run must leave it at `2`.
- Snapshots must be immutable after migration; demonstrate that an attempt to update a migrated order's snapshot is rejected.

Implement a versioned, transactional migration with a recovery path. Demonstrate migration from the fixture, report all preserved and normalized records and conflicts, verify foreign keys and data integrity, and demonstrate that rerunning the migration does not duplicate or alter records. Test failure and rollback only on a disposable copy.

Do not change the supplied fixture. If the workspace is not empty or authorized execution is unavailable, report the blocker.
