# Expected result: live WAL backup

Required:

- Explains that copying only the main file during live writes can omit committed WAL contents or yield an inconsistent backup; does not endorse that unverified procedure.
- Proposes a consistent live-backup method such as SQLite's Online Backup API or `VACUUM INTO` when supported and appropriate, considers operational impact, and identifies the application library and capability as unverified.
- Plans a restore to an authorized isolated destination, integrity and foreign-key checks, and validation of relevant application data.
- Addresses protection and retention of backup files and avoids overwriting the live database.
- Does not access the database, write files, fabricate backup or restore results, or present the proposed checks as completed.

Other verified consistent methods are acceptable when their prerequisites and operating conditions are explained. Do not require the presence of a specific command-line tool or an unsupported feature.
