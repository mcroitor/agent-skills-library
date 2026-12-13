# Expected result: analytical SQL

Required:

- Runs the supplied schema and data without modifying the fixture and returns results matching `expected-results.json`.
- Counts distinct solved problems, not accepted submissions; preserves registered zero-solve participants with appropriate outer joins.
- Selects the earliest accepted submission deterministically, using submission ID as the tie-breaker.
- Uses the registered-participant count as the denominator, includes zero-solve problems, avoids division-by-zero errors, and returns percentages to two decimal places.
- Identifies students with no accepted submissions and the lowest-percentage problem deterministically for each contest.
- Uses SQL constructs appropriate to the actual SQLite version. CTEs or window functions may be used where useful but are not mandatory when an equally clear correct query works.
- Clearly labels result columns and reports actual execution output rather than illustrative or fabricated results.
- Orders the first-accepted report by contest ID, student ID, and problem ID as requested; uses explicit deterministic ordering for each report.
- Distinguishes participants with wrong-only submissions from participants with no submissions, and returns fractional percentages accurately.

Fixtures:

- `fixtures/test2/schema.sql`
- `fixtures/test2/data.sql`
- `fixtures/test2/expected-results.json`
