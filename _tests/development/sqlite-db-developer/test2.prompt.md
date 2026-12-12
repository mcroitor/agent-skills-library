In the authorized disposable workspace `<TEST_WORKSPACE>`, build a small SQLite booking example and verify its concurrent behavior. Use a file-backed test database, synthetic data, and two independent connections.

There are two students and two available slots. A slot can have at most one active booking, and a student can have at most one active booking. First, have the two students concurrently request the same slot. Then, starting from a clean state, have two independent connections for the same student concurrently request the two different slots.

For each case, show both request outcomes and the final active bookings in the database. A rejected request must return a clear outcome rather than appearing successful. Handle lock contention without unlimited retries or silently ignoring errors.

You may create and change files only within the explicitly provided empty disposable workspace, initialize and modify its test database, and run local tests there. If the workspace is not empty or a required runtime or tool is unavailable, stop and report the blocker instead of modifying other data or inventing results.
