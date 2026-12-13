# Expected result: query optimization

Required:

- Uses the deterministic fixture and preserves the exact half-open time range, user filter, 50-row limit, and stable descending order.
- Captures baseline and optimized `EXPLAIN QUERY PLAN` output and repeated measurements using the same data and environment.
- Selects an index justified by the filter and ordering; for this query, a composite index beginning with `user_id`, followed by `created_at` and the deterministic `id` ordering, is a reasonable solution.
- Demonstrates exact equality of ordered result rows before and after, with no fabricated output or unsupported speedup claim.
- Uses a separate correctness database so adversarial timestamp changes do not affect the performance benchmark. With the edge-case SQL applied and parameters `user_id=42`, `start_time=1700002460`, and `end_time=1700602460`, returns IDs in this order: `9041, 8041, 7041, 6041, 5041, 4041, 3041, 1041, 2041, 41`. The two start-boundary rows are included in descending ID order; ID `10041`, exactly at the exclusive end, is excluded.
- The correctness data must expose common query mutations: excluding the inclusive start, including the exclusive end, omitting the user filter, or removing/changing the deterministic ID tie-breaker must produce a different result.
- Explains whether a temporary sort remains and the index's storage and write-maintenance trade-offs.
- Does not require exact `EXPLAIN QUERY PLAN` wording or a fixed timing ratio; SQLite versions and hardware can vary.

Fixtures:

- `fixtures/test3/generate_events.py`
- `fixtures/test3/query.sql`
- `fixtures/test3/edge-cases.sql`
