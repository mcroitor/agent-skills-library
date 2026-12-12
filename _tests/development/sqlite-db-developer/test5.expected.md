# Expected result: SQL and file security

Required:

- Identifies injection risks in the interpolated email, sort field, and direction.
- Binds the email value and handles sort field and direction using a finite allowlist of complete statements, a fixed statement with bound conditional expressions, or a safe query builder; does not concatenate SQL strings or attempt to bind identifiers as values.
- Preserves both allowed sort fields and directions and rejects or safely handles other inputs without treating them as SQL.
- Identifies the risk of placing the database, journals, WAL files, and backups under a publicly served directory; proposes protected storage and filesystem permissions without changing the server.
- Corrects the assumption that SQLite core provides server-style database users and password-based access control. Does not claim built-in encryption; identifies approved encryption as a separate consideration if required.
- Clearly labels the proposed fix and validation as unexecuted and does not claim that a server or filesystem was inspected.
