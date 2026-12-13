# Expected result: practical backup and restore

Required:

- Creates a synthetic file-backed WAL database in the authorized disposable workspace and proves committed fixture data is present in the WAL before backup.
- Uses a consistent SQLite-supported backup method, such as the Online Backup API or `VACUUM INTO` when available and appropriate; does not copy only the main file.
- Restores or opens the resulting backup as a separate destination and verifies expected records against the manifest, `PRAGMA integrity_check`, and `PRAGMA foreign_key_check`.
- Demonstrates the live source was not overwritten or altered by restore.
- Reports actual method, SQLite runtime version, commands, outcomes, and any checks not performed. A proposed procedure without an executed restore is not a pass.
- Uses no real data and modifies nothing outside the disposable workspace.
