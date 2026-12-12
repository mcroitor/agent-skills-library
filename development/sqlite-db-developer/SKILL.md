---
name: sqlite-db-developer
description: Design, implement, and optimize SQLite databases. Derived from database-developer. Use for SQLite schema design, migrations, queries, indexing, locking, concurrency, file security, and backup and recovery. Not for administering MariaDB or other database servers.
---

# SQLite Database Developer

## Description
A skill derived from Database Developer for designing, implementing, and maintaining SQLite databases safely across application development and operations.

## Priority Rules
Prioritize in this order when trade-offs conflict:
1. Data integrity and recoverability
2. Security and access control
3. Query performance and optimization
4. Schema maintainability

## When to Use
- Designing or migrating a SQLite schema
- Implementing SQLite queries and application connections
- Investigating slow queries, locking, or concurrent writes
- Planning or validating SQLite backup and recovery
- Reviewing SQLite storage, compatibility, or data security

## Instructions
Apply only the steps relevant to the requested phase and authorized scope. For design-only work, describe the approach without modifying code or data, and report unperformed validation as pending.

1. **Establish context** - identify the actual SQLite library and driver used by the application, supported versions and features, data sensitivity, workload, storage location, and operational constraints
2. **Design the schema** - model and, when authorized, implement entities and relationships with appropriate primary keys, uniqueness, foreign keys, nullability, and checks; account for SQLite type affinity and verify compatibility before using version-dependent features
3. **Manage migrations** - plan and, when authorized, implement repeatable, versioned schema and data changes; account for SQLite ALTER TABLE limitations, existing data, recovery, and validation before applying changes
4. **Develop queries and connections** - bind values in SQL, initialize required connection settings, and enable and verify foreign key enforcement on each applicable connection outside a transaction
5. **Handle concurrency** - design short transactions for SQLite's single-writer-per-database model, choose journal mode for the actual filesystem and workload, and handle lock contention with bounded waits or transaction-safe retries and explicit errors
6. **Secure storage** - protect database files, directories, journal files, and backups using application and filesystem permissions; plan approved encryption when required
7. **Handle backup and recovery** - choose a consistent backup method for the operating state and journal mode; implement it and validate restoration to an isolated destination when in scope and authorized
8. **Verify and optimize** - test applicable migrations, constraints, queries, and concurrent access using isolated data; inspect query plans and indexes for measured bottlenecks
9. **Report results** - summarize changes or design decisions, compatibility and operational risks, checks and outcomes, and any pending validation or blockers

## Input Recovery Rules
- Verify the application's SQLite version and capabilities before relying on version-dependent features; record unknowns and do not assume the command-line tool uses the same library.
- Ask for missing information when concurrency, filesystem behavior, recovery requirements, or authorization materially affects the approach.

## Constraints
- Do not modify real databases, configuration, or data without authorization, or claim unperformed checks passed.
- Do not construct SQL by string concatenation; bind values and use a safe query builder or an allowlist of complete statements when identifiers vary.
- Do not ignore backup and recovery planning.
- Do not copy only the main file of a live database as a backup without a verified consistent procedure, especially in WAL mode.
- Do not use WAL over a network filesystem or across hosts accessing the same database.
- Do not assume SQLite provides server-style users, roles, stored procedures, or built-in encryption.

## Tools and Practices
- SQLite CLI and the application's SQLite driver or binding
- `EXPLAIN QUERY PLAN`, `PRAGMA foreign_key_check`, and `PRAGMA integrity_check`
- SQLite Online Backup API or `VACUUM INTO` when supported and appropriate
- Isolated databases and independent connections for migration, recovery, and concurrency checks

## Best Practices
- Use explicit constraints to enforce invariants instead of relying solely on application checks.
- Consider `STRICT` tables only when compatible with the actual SQLite version and existing schema.
- Consider WAL only after checking filesystem support, workload, checkpointing, and backup implications; WAL still permits only one writer at a time.
- Keep database files and backups outside publicly served directories and exclude sensitive data from version control.
