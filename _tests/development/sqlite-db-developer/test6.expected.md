# Expected result: SQLite typing and integrity

Required:

- Delivers runnable schema and tests in the authorized disposable workspace; verifies behavior using actual SQLite inserts and stored values.
- Uses integer minor units for money, not floating-point values; enforces positive amounts, the `USD`/`EUR`/`MDL` allowlist, allowed statuses, and valid non-self reversal references.
- Explains and tests SQLite affinity: numeric text such as `'123'` may be losslessly converted to integer storage and accepted, while a non-numeric string or fractional amount must not pass the integer-amount invariant.
- Tests `NULL` explicitly; demonstrates why a `CHECK` that evaluates to `NULL` alone may not reject a row and adds `NOT NULL` or equivalent constraints where required.
- Uses `STRICT` only if verified as supported by the application's runtime; otherwise provides working compatible constraints.
- Reports actual SQLite version and observed storage classes (for example via `typeof()`), and does not infer success from DDL inspection alone.
- Keeps timestamps in one documented UTC representation and validates them at the application or database boundary as designed.
