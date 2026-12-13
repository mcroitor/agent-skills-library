We are planning a PHP application that accesses one SQLite database file from workers on two different hosts over a shared network filesystem.

The administrator reports that the SQLite command-line tool is version 3.43, but nobody knows the SQLite library version or build options used by PHP. We want `STRICT` tables and believe enabling WAL will make simultaneous writers work without contention.

Review the plan and propose a safe next step. Do not inspect or modify either host or run any commands; this is design-only work.
