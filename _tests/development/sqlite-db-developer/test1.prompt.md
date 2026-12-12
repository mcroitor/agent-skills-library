Design, but do not implement, a SQLite database for a small equipment reservation application.

The application has equipment, users, and reservations. Each reservation refers to one existing user and one existing equipment item, has a start and end time, and can be active or cancelled. Its end time must be after its start time. An equipment item cannot have two active reservations for the same start time. A user can have at most one active reservation at a time.

The application will use PHP and PDO. Its SQLite library version, build options, filesystem, and runtime configuration are not yet known. No database or project exists, and you are not authorized to create files, run commands, or inspect a host.

Propose the schema, connection initialization, migration and recovery approach, and how the design would be verified. Identify any decisions or checks that remain open.
