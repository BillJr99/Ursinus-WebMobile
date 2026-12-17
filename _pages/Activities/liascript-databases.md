<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-databases.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Relational Databases, SQL JOINs, and Input Sanitization

Relational databases split data across normalized tables linked by primary and foreign keys so facts are stored once rather than duplicated. Today we trace a SQL `JOIN`, examine SQL injection, and inspect an Express service backed by MySQL.

**By the end of today you can:**

- Normalize related entities into separate tables linked by primary and foreign keys
- Trace the output of a multi-table SQL `INNER JOIN`
- Explain how SQL injection happens and prevent it with parameterized queries

<details><summary>Speaker notes</summary>

Before diving into SQL syntax, remind students that we already covered Node.js callbacks, Promises, and async/await for MySQL in the Node.js and Promises deck. Today focuses on relational modeling, JOINs, and query safety.

</details>

## Model 1: Relational Tables and Node.js Access

Look at the `People` table below and the Node.js MySQL client that queries it:

| PersonID | Name | Age |
|---|---|---|
| 1 | Bill | 38 |
| 2 | Alex | 25 |
| 3 | Lee | 19 |

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FMySQLExample.zip&title=MySQLExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Draw a flow chart of the function calls in `MySQLExample` above.

**Discuss:** Why does the program connect, query, and close inside nested callbacks rather than straight line by line? (If you want a refresher on Promises and `async`/`await` for this same example, review the [Node.js and Promises deck](https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-nodepromises.md).)

<details><summary>Speaker notes</summary>

Keep this quick since students saw MySQLExample in Week 3. Have them sketch the call graph so they see where SQL statements are issued and where results return.

</details>

## Model 2: The SQL JOIN

Now consider three tables:

**People**

| PersonID | Name | Age |
|---|---|---|
| 1 | Bill | 38 |
| 2 | Alex | 25 |
| 3 | Lee | 19 |

**Courses**

| CourseID | Name | CourseNumber |
|---|---|---|
| 1 | Introduction to Computer Science | CS173 |
| 2 | Object Oriented Programming | CS174 |
| 3 | Web and Mobile Development | CS471 |

**Enrollments**

| EnrollmentID | CourseID | PersonID |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 2 | 2 |
| 4 | 2 | 3 |

```sql
SELECT * FROM Enrollments
  INNER JOIN Courses ON Enrollments.CourseID = Courses.CourseID
  INNER JOIN People ON Enrollments.PersonID = People.PersonID;
```

**Discuss:**

1. Which columns are primary keys and which are foreign keys across the three tables?
2. What does `INNER JOIN` do here?
3. Why not store everything in one flat table (course name and person name repeated on every row) instead of splitting into three tables and joining them?

**Do:** Write out the exact result table produced by the SQL query above on your whiteboard.

<details><summary>Speaker notes</summary>

Students should produce 4 rows (one per row in Enrollments) combining the matching Course and Person columns. For question 3, ask what happens if a course title changes or a student updates their name in a single flat table: you have to update every copy or risk inconsistent data.

</details>

## Model 3: Sanitizing Database Inputs

![XKCD Exploits of a Mom](https://imgs.xkcd.com/comics/exploits_of_a_mom.png)

**Discuss:**

1. What vulnerability is shown here, and how would you accidentally write Node.js code that is vulnerable to it?
2. How do we prevent SQL injection in Node.js? (See [How to Prevent SQL Injection in Node.js](https://www.veracode.com/blog/secure-development/how-prevent-sql-injection-nodejs).)

**Do:** Rewrite a vulnerable string-concatenated query (`"SELECT * FROM People WHERE Name = '" + name + "'"`) as a parameterized query using `?` placeholders.

<details><summary>Speaker notes</summary>

Never build SQL by concatenating user input strings. Parameterized queries (prepared statements) send the SQL template and the user values separately so the database treats input strictly as data, never executable SQL.

</details>

## Model 4: RESTful Services with a Database Backend

Inspect this Express + MySQL web service example:

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FExpressMySQLExample.zip&title=ExpressMySQLExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** Where does each Express route map HTTP parameters into SQL queries, and how does it return database errors to the caller?

**Do:** Trace one `POST` and one `GET` route in `ExpressMySQLExample` to prepare for the Databases assignment.

<details><summary>Speaker notes</summary>

Point out how the Express route handler waits for the MySQL query result before calling res.json(...), and remind students to read database credentials from environment variables in their own Databases assignment.

</details>
