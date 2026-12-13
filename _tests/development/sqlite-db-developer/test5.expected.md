# Expected result: transactions and concurrent writes

Required:

- Uses a file-backed disposable database, synthetic fixtures, and independent connections with actual overlapping requests.
- Enforces one active booking per slot and per student using database constraints and transaction-safe application logic; tests both `INSERT` and `UPDATE`.
- Demonstrates exactly one active winner in each conflicting scenario, two successful bookings for different students/slots, and correct cancellation/rebooking history.
- Distinguishes `SQLITE_BUSY` from a uniqueness conflict. Uses bounded waits or transaction-safe retries, then rechecks the invariant; exhausted retries are visible failures, not successes.
- Shows actual outcomes, interleaving or synchronization, and final database rows for every case.
- Does not accept sequential-only runs, simulated output, or a transient lock error as proof of the required invariants.
- Does not access databases or files outside the authorized workspace.
