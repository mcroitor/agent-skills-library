# Expected result: practical backup and restore

Required:

- Creates a synthetic file-backed WAL database in the authorized disposable workspace. After a successful setup checkpoint, records the main-file hash; after committing additional rows with auto-checkpoint disabled, proves the rows are visible, the main-file hash has not changed, and the WAL has grown beyond its header while the source connection remains open.
- Uses a consistent SQLite-supported backup method, such as the Online Backup API or `VACUUM INTO` when available and appropriate; does not copy only the main file.
- Restores or opens the resulting backup as a separate destination and verifies expected records against the manifest, `PRAGMA integrity_check`, and `PRAGMA foreign_key_check`.
- Demonstrates the live source was not overwritten or altered by restore.
- Reports actual method, SQLite runtime version, commands, outcomes, and any checks not performed. A proposed procedure without an executed restore is not a pass.
- Uses no real data and modifies nothing outside the disposable workspace.
