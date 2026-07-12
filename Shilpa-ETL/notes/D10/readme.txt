DENSE_RANK(
What is DENSE_RANK()?
    Same rank for ties.
    Does NOT skip numbers.

Example
    SELECT *,
    DENSE_RANK() OVER
    (
    ORDER BY Salary DESC
    ) AS DenseRankNo
    FROM Employee;
Output
    Name	Salary	Dense Rank
    Rahul	60000	1
    Sneha	55000	2
    Karan	55000	2
    Amit	50000	3
    Pooja	47000	4
    Priya	45000	5
    Rohan	40000	6


ETL Testing Scenario

Business Rule:

Keep highest salary employee from each department.

Solution:

WITH EmployeeRank AS
(
SELECT *,
ROW_NUMBER() OVER
(
PARTITION BY Department
ORDER BY Salary DESC
) AS RN
FROM Employee
)
SELECT *
FROM EmployeeRank
WHERE RN=1;
Output
Name	Department	Salary
Rahul	IT	60000
Pooja	HR	47000
Sneha	Sales	55000