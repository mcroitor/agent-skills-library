Using `fixtures/test2/schema.sql` and `fixtures/test2/data.sql`, write SQL for the five reports below. Run the queries against the fixture, provide the results, and explain how you handle duplicates, missing submissions, and ties.

1. A separate leaderboard for each contest, ordered by each student's number of distinct solved problems, descending, then student ID ascending. Include the contest and student IDs, and every registered participant, including those with zero solves.
2. The first accepted submission for every contest, student, and problem, ordered by contest ID, student ID, and problem ID. Break equal submission-time ties by the lowest submission ID.
3. For each problem in each contest, the number and percentage of registered participants with at least one accepted submission. Include problems with no accepted submissions. Return percentage to two decimal places and order by contest ID and problem ID.
4. Registered participants who have no accepted submissions in the contest, including participants with wrong submissions but no accepted submissions. Order by contest ID and student ID.
5. The most difficult problem in each contest, defined as the lowest accepted-participant percentage. Break ties by the lowest problem ID. Order by contest ID.

Use the authorized disposable workspace `<TEST_WORKSPACE>` only if your tooling requires writing files. The fixture is synthetic and may be treated as read-only. Report the SQLite version used and the exact queries/results. Do not change the fixture or invent query output.
