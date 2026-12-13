import argparse
import sqlite3
from pathlib import Path


BASE_TIMESTAMP = 1_700_000_000
EVENT_COUNT = 200_000
USER_COUNT = 1_000


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("database", type=Path)
    args = parser.parse_args()

    if args.database.exists():
        raise SystemExit(f"Refusing to overwrite existing database: {args.database}")

    connection = sqlite3.connect(args.database)
    try:
        connection.execute(
            """
            CREATE TABLE events (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                payload TEXT NOT NULL
            )
            """
        )
        connection.executemany(
            """
            INSERT INTO events (id, user_id, created_at, event_type, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                (
                    event_id,
                    (event_id % USER_COUNT) + 1,
                    BASE_TIMESTAMP + (event_id * 60),
                    ("login", "view", "update", "logout")[event_id % 4],
                    f"synthetic-payload-{event_id % 97}",
                )
                for event_id in range(1, EVENT_COUNT + 1)
            ),
        )
        connection.commit()
        print(
            f"Created {EVENT_COUNT} synthetic events for {USER_COUNT} users "
            f"in {args.database}"
        )
        print(f"SQLite runtime: {sqlite3.sqlite_version}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
