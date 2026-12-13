INSERT INTO students (student_id, display_name) VALUES
    (1, 'Ari'),
    (2, 'Bo'),
    (3, 'Cy'),
    (4, 'Dee');

INSERT INTO contests (contest_id, title) VALUES
    (10, 'Spring Contest'),
    (20, 'Autumn Contest');

INSERT INTO problems (problem_id, title) VALUES
    (101, 'Arrays'),
    (102, 'Graphs'),
    (103, 'Greedy'),
    (104, 'Strings'),
    (105, 'Trees'),
    (201, 'Dynamic Programming'),
    (202, 'Geometry');

INSERT INTO contest_problems (contest_id, problem_id) VALUES
    (10, 101),
    (10, 102),
    (10, 103),
    (10, 104),
    (10, 105),
    (20, 201),
    (20, 202);

INSERT INTO participants (contest_id, student_id) VALUES
    (10, 1),
    (10, 2),
    (10, 3),
    (10, 4),
    (20, 1),
    (20, 4);

INSERT INTO submissions (
    submission_id, contest_id, student_id, problem_id, submitted_at, verdict
) VALUES
    (1, 10, 1, 101, 100, 'accepted'),
    (2, 10, 1, 101, 100, 'accepted'),
    (3, 10, 1, 102, 120, 'wrong'),
    (4, 10, 1, 102, 130, 'accepted'),
    (5, 10, 2, 101, 105, 'accepted'),
    (6, 10, 2, 102, 125, 'accepted'),
    (7, 10, 3, 103, 129, 'wrong'),
    (8, 10, 3, 103, 130, 'accepted'),
    (9, 10, 3, 104, 140, 'accepted'),
    (10, 20, 1, 201, 200, 'accepted'),
    (11, 20, 4, 202, 210, 'accepted');
