# Write your MySQL query statement below
WITH lag_two AS (
    SELECT
        id,
        num,
        LAG(num) OVER (ORDER BY id ASC) AS num_prev,
        LAG(num, 2) OVER (ORDER BY id ASC) AS num_two_prev
    FROM logs
)

SELECT DISTINCT
    num AS consecutivenums
FROM lag_two
WHERE num_prev = num AND num_two_prev = num