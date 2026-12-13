INSERT INTO students (student_id, display_name) VALUES
    (1, 'Ari'),
    (2, 'Bo'),
    (3, 'Cy'),
    (4, 'Dee'),
    (5, 'Eli');

INSERT INTO contests (contest_id, title) VALUES
    (10, 'Spring Contest'),
    (20, 'Autumn Contest'),
    (30, 'Winter Contest');

INSERT INTO problems (problem_id, title) VALUES
    (101, 'Arrays'),
    (102, 'Graphs'),
    (103, 'Greedy'),
    (104, 'Strings'),
    (105, 'Trees'),
    (202, 'Geometry'),
    (301, 'Queues'),
    (302, 'Graphs');

INSERT INTO contest_problems (contest_id, problem_id) VALUES
    (10, 101),
    (10, 102),
    (10, 103),
    (10, 104),
    (10, 105),
    (20, 101),
    (20, 202),
    (30, 301),
    (30, 302);

INSERT INTO participants (contest_id, student_id) VALUES
    (10, 1),
    (10, 2),
    (10, 3),
    (10, 4),
    (20, 1),
    (20, 4),
    (30, 1),
    (30, 2),
    (30, 5);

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
    (10, 20, 1, 101, 200, 'accepted'),
    (11, 20, 4, 202, 210, 'accepted'),
    (12, 30, 1, 301, 310, 'accepted'),
    (13, 30, 2, 301, 300, 'accepted'),
    (14, 30, 1, 302, 320, 'accepted'),
    (15, 30, 5, 301, 330, 'wrong'),
    (16, 30, 2, 301, 290, 'accepted'),
    (17, 10, 2, 103, 132, 'accepted');
