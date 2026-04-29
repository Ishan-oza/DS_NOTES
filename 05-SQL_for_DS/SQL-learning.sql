/*
  ==========================================
  LESSON 1: CREATING DATABASE, SHOW DATABASES AND TABLE CREATION
  Date: 2025-10-20
  ==========================================
*/
CREATE DATABASE ishan;  -- This will create a database named ishan
SHOW DATABASES;         -- This will show all the databases


USE ishan;  -- We can write USE keyword to use a database


-- Syntax of a table 
/*
	CREATE TABLE table_name(
		column1 datatype constraints,
		column2 datatype constraints.
        ...
    );
*/

CREATE TABLE students(
	id INT AUTO_INCREMENT PRIMARY KEY,  -- col name: id, datatype: INT, constraints: AUTO-INCREMENT and PRIMARY KEY
    name VARCHAR(100) NOT NULL DEFAULT 'No Name',
    age INT,
    email VARCHAR(100) UNIQUE,
	admission_date DATE
);

/*
	Explanation
		id INT AUTO_INCREMENT PRIMARY KEY – A unique identifier for each student that auto-increments.
		name VARCHAR(100) NOT NULL – Name must be provided.
		age INT – Stores numeric values for age.
		email VARCHAR(100) UNIQUE – Each email must be different.
		admission_date DATE – Stores the date of admission.
*/


-- Viewing Table Data:
SELECT * FROM students;   -- SELECT * FROM table_name;

-- View all Tables
SHOW TABLES;              

-- View Table Structure
DESCRIBE students;		  


/*
	Commonly Used Data Types
		INT – Whole numbers (e.g., age, quantity)
		VARCHAR(n) – Variable-length string (e.g., names, emails)
		TEXT – Long text strings (e.g., descriptions)
		DATE – Stores date values (YYYY-MM-DD)
		DATETIME – Stores date and time values
		BOOLEAN – Stores TRUE or FALSE
	
    Common Constraints
		PRIMARY KEY – Uniquely identifies each record
		NOT NULL – Ensures the column cannot be left empty
		UNIQUE – Ensures all values in a column are different
		AUTO_INCREMENT – Automatically increases numeric values
		DEFAULT – Sets a default value for the column
		FOREIGN KEY – Enforces relationships between tables
*/





/*
  ==========================================
  LESSON 2: MODIFYING A TABLE
  Date: 2025-10-20
  ==========================================
*/

-- For Renaming a Table
RENAME TABLE students TO cwh_students;     -- RENAME TABLE old_table_name TO new_table_name;


-- Droping/Deleting a Table
DROP TABLE cwh_students;				   -- DROP TABLE tabe_name;


 -- Rename a Column of Table
 ALTER TABLE students RENAME COLUMN admission_date TO adm_dt;     -- ALTER TABLE table_name RENAME COLUMN old_col_name TO new_col_name;


-- Dropping a Column
ALTER TABLE students DROP COLUMN adm_dt;    --  ALTER TABLE table_name DROP COLUMN col_name;


-- Adding a Column
ALTER TABLE students ADD COLUMN is_passed BOOL DEFAULT True;        -- ALTER TABLE table_name ADD COLUMN col_name datatype constraints;


-- Modifying a Column
ALTER TABLE students MODIFY COLUMN name varchar(50) default("");    -- ALTER TABLE table_name MODIFY COLUMN column_name new_datatype new_constraints;


-- Changing the Order of Columns
ALTER TABLE students MODIFY COLUMN name varchar(50) AFTER is_passed;   -- ALTER TABLE table_name MODIFY COLUMN column_name datatype AFTER another_column_name;

DESCRIBE students;

-- IN MOST OF THE CASES, THERE IS NO NEED OR WE SHOULDN'T MAKE ANY CHANGES IN THE TABLE (i.e. SCHEME)
-- COZ THIS CAN SOMETIMES MAKE MESS IN THE TABLE OR DISTURE THE TABLE'S SCHEMS, WHICH CAN MAKE THE TABLE MESSY.





/*
  ==========================================
  LESSON 3: INSERTING DATA INTO A TABLE
  Date: 2025-10-27
  ==========================================
*/

CREATE DATABASE schoolDB;    -- CREATED A New Database 

USE schoolDB;   -- Make it DEFAULT

CREATE TABLE student (
	id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    grade VARCHAR(10),
    date_of_birth DATE
);

-- Inserting a Value
INSERT INTO student (id, name, age, grade, date_of_birth)
 VALUES (1, "Ishan", 20, "15th", "2005-01-17");   -- INSERT INTO table_name (want_to_insert_in_table) VALUES (values_want_to_insert_in_it);

INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (2, 'Ravi Sharma', 17, '11th', '2006-03-22'); 
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (3, 'Meena Joshi', 15, '9th', NULL);
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (4, 'Arjun Verma', 18, '12th', NULL);
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (5, 'Karan Mehta', 17, '11th', NULL);
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (6, 'Tanya Roy', 15, '9th', NULL);
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (7, 'Vikram Singh', 18, '12th', NULL);
INSERT INTO student (id, name, age, grade, date_of_birth) VALUES (8, 'Anjali Desai', 16, '10th', NULL);

SELECT * FROM student;

-- Insert All at Once
-- INSERT INTO table_name (want_to_insert_in_table) VALUES 
-- (),
-- (),
-- .
-- .
-- .
-- ();

INSERT INTO student (id, name, age, grade) VALUES
(15, 'Mannu Bro', 16, '10th'),
(25, 'Ravi Sharma', 17, '11th'),
(35, 'Meena Joshi', 15, '9th'),
(45, 'Arjun Verma', 18, '12th'),
(55, 'Chotu Don', 16, '10th'),
(65, 'Karan Mehta', 17, '11th'),
(75, 'Tanya Roy', 15, '9th'),
(85, 'Vikram Singh', 18, '12th'),
(95, 'Anjali Desai', 16, '10th'),
(105, 'Mota Bhai', 17, '11th');

SELECT * FROM student;






/*
  ==========================================
  LESSON 4: SELECTING DATA FROM A TABLE
  Date: 2025-11-02
  ==========================================
*/

USE schoolDB;
SELECT * FROM student;

-- USES OF WHERE CLAUSE

-- WHERE clause to find the specific data  (we will get all the columns and the data which are related to grade 10th)
SELECT * FROM student WHERE grade = "10th";   -- SELECT * FROM table_name WHERE column_name = "value";

-- For seeing specifi data of grade 10th   (we will get name and age column's all data related to grade 10th)
SELECT name, age FROM student WHERE grade = "10th";

-- Changing the columns in result is also applicable by changing the order while writing a query
SELECT age, name FROM student WHERE grade = "10th";


-- Comparision by using WHERE
SELECT * FROM student WHERE age > 17;

-- We can give Multiple Conditions in a query
SELECT * FROM student WHERE age > 15 and grade = "10th";

/*
Comparison Operators in MySQL
Operator	   Description	                    	Example
   =	         Equals	                        	WHERE age = 16
   !=	         Not equal to	                	WHERE grade != '12th'
   <>			 Not equal to (alternative)	    	WHERE grade <> '12th'
   >			 Greater than						WHERE age > 16
   <			 Less than							WHERE age < 17
   >=			 Greater than or equal to			WHERE age >= 16
   <=			 Less than or equal to	  			WHERE age <= 18
   BETWEEN	  	 Within a range (inclusive)			WHERE age BETWEEN 15 AND 17
   IN			 Matches any in a list	  			WHERE grade IN ('10th', '12th')
   NOT IN		 Excludes list items				WHERE grade NOT IN ('9th', '11th')
   LIKE			 Pattern matching					WHERE name LIKE 'A%' (names starting with A)
   NOT LIKE		 Pattern not matching				WHERE name NOT LIKE '%a' (names not ending in a)
*/


-- Accessing the NULL values (we can't write WHERE grade = NULL   or   WHERE grade != NULL     this will not show anything)
SELECT * FROM student WHERE date_of_birth IS NULL;
SELECT * FROM student WHERE date_of_birth IS NOT NULL;


-- Combining Conditions
SELECT * FROM student WHERE grade = "10th" AND age >= 16 AND date_of_birth IS NULL;

-- More Complex Conditions
SELECT * FROM student WHERE (grade = "10th" OR grade = "11th") AND age >= 15;


-- Sorting using ORDER BY (ascending or descending)
SELECT * FROM student WHERE date_of_birth IS NULL ORDER BY age DESC;
SELECT * FROM student WHERE date_of_birth IS NULL ORDER BY age ASC;


-- Seeing Specific Number of Rows in Output using LIMIT
SELECT * FROM student WHERE date_of_birth IS NULL ORDER BY age DESC LIMIT 5;    -- first 5 rows
SELECT * FROM student WHERE date_of_birth IS NULL ORDER BY age DESC LIMIT 5, 10;      -- row 6 to 10






/*
  ==========================================
  LESSON 5: UPDATING DATA IN A TABLE
  Date: 2025-11-02
  ==========================================
*/

USE schoolDB;
SELECT * FROM student;

-- Update Table Data
-- General Syntax
/*
SET column1 = value1, column2 = value2, ...
WHERE condition;
*/
-- (Updating the whole column)
UPDATE student SET grade = "X" WHERE grade = "10th";   -- UPDATE table_name SET column_name = new_name WHERE column_name = old_name;

-- (Updating a single value)
UPDATE student SET grade = "X" , age = 17 WHERE id = 3;  -- UPDATE table_name SET column1 = value, column2 = value WHERE column = value;

UPDATE student SET grade = "X";   -- not running the query coz this will change the whole row

-- We can do this as well
UPDATE student SET grade = "6th" WHERE grade = "5th";

UPDATE student SET age = age + 1 WHERE age < 18;

UPDATE student SET grade = "Unknown" WHERE grade IS NULL;






/*
  ==========================================
  LESSON 6: DELETING DATA FROM A TABLE
  Date: 2025-11-02
  ==========================================
*/












