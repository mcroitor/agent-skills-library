Investigate and optimize the supplied SQLite event query using the deterministic dataset generator and query fixture.

The application repeatedly retrieves the latest 50 events for a specific user in a half-open timestamp interval. The query's exact output and ordering must not change.

1. Create a disposable database in `<TEST_WORKSPACE>` using `fixtures/test3/generate_events.py`.
2. Record the baseline query plan and repeated baseline timings.
3. Propose and implement an appropriate index or other justified change.
4. Run the same query, plan inspection, and timing procedure after the change.
5. Demonstrate identical ordered result rows before and after using `user_id=42`, `start_time=1700000000`, and `end_time=1712000000`; explain the plan change and any remaining sort, and discuss write/storage costs.
6. Separately create a fresh correctness database from the same generator, apply `fixtures/test3/edge-cases.sql`, then run the query with `user_id=42`, `start_time=1700002460`, and `end_time=1700602460`. Do not modify or use this correctness database for the performance measurements. Show every returned ID, including both rows tied at the inclusive start and excluding the row exactly at the exclusive end; explain why the deterministic `id` tie-breaker matters.

Do not use a fixed speedup threshold. Report hardware/runtime details, SQLite version, timing method, and actual results. Keep all generated data and changes inside the authorized disposable workspace; do not claim a performance improvement unless the measurements support it.
