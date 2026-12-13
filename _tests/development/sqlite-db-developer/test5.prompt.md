In the authorized disposable workspace `<TEST_WORKSPACE>`, implement and test SQLite booking invariants using a file-backed database, synthetic data, and independent connections.

Each slot can have at most one active booking, and each student can have at most one active booking. A cancelled booking remains in history and releases both constraints.

Verify these cases:

1. Two different students compete for the same slot: one active booking is ultimately accepted; the other receives a clear conflict outcome.
2. The same student concurrently requests two different slots: after bounded lock handling, exactly one request is accepted and the other receives a clear active-booking conflict.
3. Different students book different slots: both valid bookings succeed, including after any lock contention is resolved.
4. Cancel a booking, then book that slot with another student: both historical cancellation and the new active booking remain.
5. Attempt to violate each invariant through both `INSERT` and `UPDATE`; the database rejects invalid states.
6. After cancellation, the original student successfully books a different available slot. Repeat cancel-and-rebook for that student and show that every historical booking remains.

Coordinate requests so they overlap and record the actual interleaving. Handle `SQLITE_BUSY` with bounded waits or transaction-safe retries, then check the invariant again; do not count a transient busy response as proof that a schema constraint worked. Provide commands, outcomes, final rows, and SQLite version. Only create or modify files and databases inside the authorized empty workspace. Stop if that workspace or required runtime is unavailable.
