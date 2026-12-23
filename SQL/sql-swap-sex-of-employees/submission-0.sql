-- Write your query below
UPDATE salary
SET sex = CASE
    WHEN sex = 'm' THEN 'f'
    ELSE 'm'
END;

SELECT * FROM salary;