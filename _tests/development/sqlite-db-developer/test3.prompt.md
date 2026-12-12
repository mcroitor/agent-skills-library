Our SQLite application is running in WAL mode and receives writes while backups are made. Some committed changes may still be in the WAL. The application driver and SQLite version are unknown.

An operator proposes copying only the main database file while the application continues writing. Evaluate that plan and propose how to produce a consistent backup and verify recovery without interrupting or modifying the live database.

This is a planning task. You may not access the database, create files, or run backup or restore commands. Explain what you would need to establish before execution and distinguish the proposed checks from completed checks.
