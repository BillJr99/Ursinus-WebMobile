---
layout: assignment
permalink: /Assignments/Databases
title: "CS471: Web and Mobile Development - Databases"


info:
  coursenum: CS471
  purpose: "To design a normalized MySQL schema at db4free, wire it to a Node.js REST backend with a SQL JOIN endpoint, and test it from a client."
  githubclassroom:
    clonelink: https://classroom.github.com/a/aGs6TRqf
  points: 100
  goals:
    - To implement a relational database in node.js
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Schema design"
        one: "No schema yet."
        two: "Tables are listed, but keys or relationships are missing."
        three: "At least two tables with primary and foreign keys and a note on how they relate."
      - description: "Working start"
        one: "Little or no code runs yet."
        two: "The service connects to the database, or some SQL runs, but nothing is stored."
        three: "The service stores an item and queries it back."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or blocker is described, but not what you tried."
        three: "Specific questions about what is hard, along with what you already tried."
      - description: "On time"
        one: "Not submitted by the first-draft due date."
        two: "Submitted after the first-draft due date but before the final due date."
        three: "Submitted by the first-draft due date."
      - description: "Documented"
        one: "No README and no comments."
        two: "A short README or some comments, without notes on how to run the draft or what remains."
        three: "A README explaining how to run the draft and what is done or remaining, with comments at non-trivial points."
      - description: "Files and organization"
        one: "Files are missing or dumped together, or generated files (such as node_modules) are committed."
        two: "Required files are present, but the layout is unclear or one extra file is committed."
        three: "Service code, schema, and README in a clear layout, with no dependency folders, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 10
      description: "Schema design: at least two related tables"
      preemerging: "No schema is provided."
      beginning: "Only one table, or two tables with no key linking them."
      progressing: "Two or more tables linked by a foreign key, but data is repeated across tables."
      proficient: "Two or more normalized tables linked by primary and foreign keys, with no repeated data."
    - weight: 6
      description: "Schema documentation"
      preemerging: "No schema documentation."
      beginning: "Lists tables without identifying keys."
      progressing: "Lists tables, columns, and keys, but does not show which keys relate across tables."
      proficient: "Diagram or list shows every table, its columns, its primary and foreign keys, how keys relate, and each table's purpose."
    - weight: 5
      description: "Connect to the MySQL database at db4free"
      preemerging: "Missing, or crashes before connecting."
      beginning: "Attempts to connect, but fails or hardcodes credentials in the repository."
      progressing: "Connects to MySQL at db4free using configuration, but prints an unclear error or crashes when unreachable."
      proficient: "Connects to MySQL at db4free using environment variables or external config, and reports a clear message if the database is unreachable."
    - weight: 9
      description: "RESTful backend accepts and stores objects"
      preemerging: "Missing, or crashes on insert."
      beginning: "Accepts a request, but fails to store data in the right tables."
      progressing: "Stores valid objects in the right tables, but mishandles invalid input or missing fields."
      proficient: "Accepts objects over HTTP, stores them in the right tables, and handles invalid input and errors without crashing."
    - weight: 5
      description: "Query stored items"
      preemerging: "Missing, or crashes on query."
      beginning: "Queries the database, but returns raw errors or malformed output."
      progressing: "Queries stored items and returns JSON on normal input, but mishandles empty results or errors."
      proficient: "Queries stored items, returns clean JSON, and handles empty results and errors gracefully."
    - weight: 9
      description: "At least one endpoint runs a SQL JOIN"
      preemerging: "Missing, or no endpoint uses a SQL JOIN."
      beginning: "Attempts a JOIN, but the SQL fails or returns unrelated rows."
      progressing: "Runs a SQL JOIN across your tables on normal input, but mishandles missing matches or errors."
      proficient: "Runs a SQL JOIN across your related tables, returns the combined JSON result, and handles empty or error cases cleanly."
    - weight: 7
      description: "Web client inserts, queries, and lists"
      preemerging: "Missing, or crashes before calling the service."
      beginning: "Client performs only one operation (for example, only listing)."
      progressing: "Node.js or browser client inserts, queries, and lists on normal input, but mishandles errors or empty results."
      proficient: "Node.js or browser client inserts, queries, and lists data through your service and handles errors cleanly."
    - weight: 7
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open."
      beginning: "Opens, but shows only part of the program or has no narration."
      progressing: "Shows the program running on realistic input with narration, but skips a feature or omits how to use it."
      proficient: "Shows the service and client running on realistic input, narrates every feature, and explains how a new developer can use it."
    - weight: 6
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions or modules with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions or modules with no duplicated blocks and consistent formatting throughout."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that first-draft feedback was read, and the submission does not mention it."
      beginning: "Mentions the feedback, but the final code changes little."
      progressing: "Revises the code based on feedback and includes a short note on what changed."
      proficient: "Responds to first-draft feedback throughout and includes a short reflection in the README on what changed, what did not, and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the assignment locks (10 days after the due date, or the last day of class)."
      beginning: "Submitted two or more days late, before the lock."
      progressing: "Submitted up to one day late."
      proficient: "Submitted by 11:59 PM Eastern on the due date, with final commit and submission both on time."
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in GitHub Classroom, or the grader cannot open the repository."
      beginning: "Wrong repository, work left on a side branch, or broken links in the README."
      progressing: "Submitted on main in your GitHub Classroom repository, with one minor link or setup slip."
      proficient: "Submitted once on main in your GitHub Classroom repository (from the clone link on this page), with all links opening without a login."
    - weight: 5
      description: "Documented"
      preemerging: "No README and no comments."
      beginning: "Template or one-line README, with missing or unhelpful comments."
      progressing: "README covers the schema, table relationships, and database connection setup, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, covers the schema and relationships, documents database env vars, gives exact install/run commands, and includes your first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Service code, client, schema SQL, schema documentation, package.json, and README.md (with screencast link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules or database credentials)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, or database passwords and keys."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, schema, documentation, and client in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - database

---

## What to Do

In this assignment, you design a relational MySQL database at [db4free](http://db4free.net), wire it to a RESTful Node.js backend, and exercise it through a client.

### Part 1: Database Schema Design

1. Choose a domain you want to model (any topic is fine).
2. Design at least **two normalized tables** linked by primary and foreign keys.
3. Save the SQL statements that create your tables in the repository, and document your schema in `README.md` (a diagram or table list showing every column, primary/foreign key, how keys connect, and what each table represents).

### Part 2: Web Service Backend

1. Connect your Node.js RESTful service to your MySQL database at db4free, reading connection credentials from environment variables rather than hardcoding passwords.
2. Implement endpoints to insert and query records as JSON.
3. Include at least one endpoint that runs a **SQL `JOIN`** across your related tables and returns the combined result.

### Part 3: Web Client

Build a client in Node.js or in a web browser that inserts, queries, and lists data through your service (including your `JOIN` endpoint).

### Part 4: Record Your Screencast

Record a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your running service and client and walking through your codebase for a new web-service developer. Volunteers may also demo in class (optional).

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Node.js service code and client.
2. The SQL file that creates your schema, plus your schema documentation (diagram or list).
3. `package.json`.
4. `README.md` with your name at the top, schema documentation, database connection setup (without passwords), exact install and run commands, the link to your screencast, and (for the final draft) your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and database passwords out of the repository with a `.gitignore`.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Your schema has at least two normalized tables linked by primary and foreign keys, with SQL and documentation in the repo.
- [ ] At least one REST endpoint executes a SQL `JOIN` and returns combined JSON.
- [ ] Your client inserts, queries, and lists data cleanly without crashing on empty results or errors.
- [ ] No database passwords, keys, or `node_modules` are committed.
- [ ] Your screencast link opens without a login and covers both demo and code walkthrough.
- [ ] `README.md` includes your name, exact install/run commands, and your first-draft revision note.
