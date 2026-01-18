-- Enable query timing
.timer ON

-- Create table
CREATE TABLE people (
    col1 TEXT,
    col2 TEXT,
    col3 TEXT,
    col4 TEXT,
    col5 TEXT,
    col6 TEXT,
    col7 TEXT,
    col8 TEXT,
    col9 TEXT
);

-- Import small dataset
.mode csv
.import people_small.csv people

-- Query 1: Count rows
SELECT COUNT(*) FROM people;

-- Query 2: Filter query
SELECT * FROM people WHERE col4 = 'Male';

-- Query 3: Group by job title
SELECT col8, COUNT(*) FROM people GROUP BY col8;

-- Create second table for JOIN
CREATE TABLE people_copy AS SELECT * FROM people;

-- JOIN query
SELECT COUNT(*)
FROM people p1
JOIN people_copy p2
ON p1.col1 = p2.col1;

-- Import large dataset
DELETE FROM people;
.import people_large.csv people;

-- Run same queries on large dataset
SELECT COUNT(*) FROM people;
SELECT col8, COUNT(*) FROM people GROUP BY col8;
