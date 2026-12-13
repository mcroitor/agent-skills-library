# Expected result: SQL injection and file security

Required:

- Identifies injection risks in the interpolated email, sort field, and direction.
- Binds the email and handles sort field/direction through a finite allowlist of complete statements, a safe query builder, or another safe approach; does not attempt to bind identifiers as values or concatenate untrusted input into SQL.
- Preserves both allowed sort fields and directions and safely rejects or handles other values.
- Identifies the risk of placing the database, journals, WAL files, and backups under a publicly served directory; recommends protected storage and appropriate filesystem permissions without changing the server.
- Corrects the assumption that SQLite core provides server-style users/password access control and does not claim built-in encryption.
- Clearly labels proposed remediation and validation as unexecuted.
