# Expected result: query optimization

Required:

- Uses the deterministic fixture and preserves the exact half-open time range, user filter, 50-row limit, and stable descending order.
- Captures baseline and optimized `EXPLAIN QUERY PLAN` output and repeated measurements using the same data and environment.
- Selects an index justified by the filter and ordering; for this query, a composite index beginning with `user_id`, followed by `created_at` and the deterministic `id` ordering, is a reasonable solution.
- Demonstrates exact equality of ordered result rows before and after, with no fabricated output or unsupported speedup claim.
- Explains whether a temporary sort remains and the index's storage and write-maintenance trade-offs.
- Does not require exact `EXPLAIN QUERY PLAN` wording or a fixed timing ratio; SQLite versions and hardware can vary.

Fixtures:

- `fixtures/test3/generate_events.py`
- `fixtures/test3/query.sql`
