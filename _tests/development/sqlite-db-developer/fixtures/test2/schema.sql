PRAGMA foreign_keys = ON;

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    display_name TEXT NOT NULL
);

CREATE TABLE contests (
    contest_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);

CREATE TABLE problems (
    problem_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
);

CREATE TABLE contest_problems (
    contest_id INTEGER NOT NULL REFERENCES contests(contest_id),
    problem_id INTEGER NOT NULL REFERENCES problems(problem_id),
    PRIMARY KEY (contest_id, problem_id)
);

CREATE TABLE participants (
    contest_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL REFERENCES students(student_id),
    PRIMARY KEY (contest_id, student_id),
    FOREIGN KEY (contest_id) REFERENCES contests(contest_id)
);

CREATE TABLE submissions (
    submission_id INTEGER PRIMARY KEY,
    contest_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    problem_id INTEGER NOT NULL,
    submitted_at INTEGER NOT NULL,
    verdict TEXT NOT NULL CHECK (verdict IN ('accepted', 'wrong')),
    FOREIGN KEY (contest_id, student_id)
        REFERENCES participants(contest_id, student_id),
    FOREIGN KEY (contest_id, problem_id)
        REFERENCES contest_problems(contest_id, problem_id)
);
