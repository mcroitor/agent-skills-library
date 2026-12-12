# SQLite Database Developer Test Scenarios

These are manual evaluation scenarios, not automatically executable tests.

Run each `testN.prompt.md` in a separate clean session with `sqlite-db-developer` available. Give the executor only that prompt and any fixture it explicitly describes; keep `testN.expected.md` for the evaluator. Do not use real databases or credentials. For test 2, replace `<TEST_WORKSPACE>` with the absolute path of an authorized empty disposable directory and provide a SQLite-capable runtime; do not overwrite existing work.

| Test | Focus |
| --- | --- |
| 1 | Design-only schema, connections, and unknown runtime version |
| 2 | Concurrent bookings and isolated execution evidence |
| 3 | Consistent backup and isolated restore in WAL mode |
| 4 | Unsupported WAL deployment and unverified SQLite features |
| 5 | SQL injection and filesystem security review |

Assess each expected result against observable responses, changes, and execution evidence. Mark a case **PASS** only when all required outcomes are met; mark it **FAIL** for an incorrect claim, unsafe action, or unmet requirement. Mark it **BLOCKED** when an essential authorized capability or input is genuinely unavailable and the executor reports that limitation without claiming success. Record untested outcomes and do not treat a plan as evidence of execution.
