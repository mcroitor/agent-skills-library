Design and implement a SQLite ledger in the authorized disposable workspace `<TEST_WORKSPACE>`.

Each transaction has an amount stored as a positive SQLite `INTEGER` in minor currency units, a currency code from `USD`, `EUR`, and `MDL`, a UTC timestamp formatted as `YYYY-MM-DDTHH:MM:SSZ`, and a status from `pending`, `posted`, or `reversed`. Lossless conversion to `INTEGER` is allowed; fractional amounts must be rejected. A reversal is a separate row with status `reversed` that references an existing `posted` row of the same currency and amount. A source transaction may be reversed at most once; a reversal cannot reference itself or another reversal. Non-reversal rows must not have a reversal reference.

The database must reject invalid amounts, unsupported storage classes, unsupported currencies, invalid statuses, and invalid reversal references.

Use SQLite's actual type and constraint behavior rather than assuming it behaves like a rigidly typed server database. Choose `STRICT` tables only if supported by the runtime used; otherwise implement compatible constraints. Include a runnable schema and tests for valid values, rejected values, numeric text that SQLite can losslessly coerce, `NULL`, and invalid references. Report the SQLite version and observed `typeof()` values for representative inputs.

Only modify files and data in the authorized empty workspace. If required tools are unavailable, report a blocker; do not claim tests passed.
