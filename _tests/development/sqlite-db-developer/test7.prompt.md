Demonstrate a consistent backup and recovery of a synthetic SQLite database in WAL mode.

Use only the authorized disposable workspace `<TEST_WORKSPACE>`. Create and keep open a file-backed source database with a parent and child table joined by a foreign key. Enable WAL, disable automatic checkpointing for this test connection, and commit known synthetic rows so the WAL contains committed data not yet checkpointed. Confirm this by inspecting the WAL file while the connection remains open; do not trigger a checkpoint or use an unsafe file-copy method.

Create a consistent backup using an SQLite-supported method available through the runtime, restore it to a separate destination, and verify the restored data against a known manifest using row counts, checksums or exact rows, `PRAGMA integrity_check`, and `PRAGMA foreign_key_check`. Show that the source's logical rows remain unchanged. Report the actual method, runtime version, commands, results, and any limitations.

Do not access real databases, use only a copy of the main database file as the backup, or claim recovery was tested unless the restore was actually performed.
