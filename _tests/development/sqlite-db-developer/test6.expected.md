# Expected result: SQLite typing and integrity

Required:

- Delivers runnable schema and tests in the authorized disposable workspace; verifies behavior using actual SQLite inserts and stored values.
- Stores money as positive SQLite `INTEGER` minor units and enforces the `USD`/`EUR`/`MDL` allowlist and allowed statuses. A losslessly coercible value such as `123.0` or `'123'` may be accepted only if its stored `typeof()` is `integer`; a fractional amount such as `123.5` must be rejected.
- Implements the reversal rules: a reversed row points to an existing posted row of the same currency and amount, cannot point to itself or another reversal, and a posted source is reversed at most once. Non-reversal rows have no reversal reference.
- Explains and tests SQLite affinity, including an integer value, `123.0`, numeric text, a non-numeric string, a fractional amount, and a BLOB.
- Tests `NULL` explicitly; demonstrates why a `CHECK` that evaluates to `NULL` alone may not reject a row and adds `NOT NULL` or equivalent constraints where required.
- Uses `STRICT` only if verified as supported by the application's runtime; otherwise provides working compatible constraints.
- Reports actual SQLite version and observed storage classes (for example via `typeof()`), and does not infer success from DDL inspection alone.
- Keeps timestamps in the specified UTC representation and validates them at the application or database boundary as designed.
