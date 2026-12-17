---
layout: assignment
permalink: /Assignments/Databases
title: "CS471: Web and Mobile Development - Databases"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/aGs6TRqf
  points: 100
  goals:
    - To implement a relational database in node.js
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Schema design"
        one: "No schema yet"
        two: "Tables are listed, but the keys or the relationship are missing"
        three: "At least two tables with primary and foreign keys and a note on how they relate"
      - description: "Working start"
        one: "Little or no code runs yet"
        two: "The service connects to the database, or some SQL runs, but nothing is stored"
        three: "The service stores an item and queries it back"
      - description: "Questions for feedback"
        one: "No questions or notes"
        two: "A question or blocker is described, but not what you tried"
        three: "Specific questions about what is hard, with what you already tried"
      - description: "Submitted on time"
        one: "Not submitted by the first-draft due date"
        two: "Submitted after the due date but before the final due date"
        three: "Submitted by the first-draft due date"
      - description: "Documentation"
        one: "No README and no comments"
        two: "A short README or some comments, but no notes on how to run it or what is not done yet"
        three: "A README that says how to run the draft and what is done and not done, with comments at the non-trivial points"
      - description: "Files and organization"
        one: "Files are missing or dumped in one folder, or generated files are committed (for example node_modules)"
        two: "The needed files are present, but the layout is unclear or one extra item is committed"
        three: "The service code, the schema and a README, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 10
      description: "Schema design: at least two related tables"
      preemerging: "No schema is provided"
      beginning: "The schema has one table, or two tables with no key linking them"
      progressing: "Two or more tables are linked with a foreign key, but the design is flat or repeats data"
      proficient: "Two or more normalized tables are linked by primary and foreign keys, with no repeated data across tables"
    - weight: 6
      description: "Schema documentation"
      preemerging: "No schema documentation"
      beginning: "A list of tables is given, but not the keys"
      progressing: "Tables and columns are listed with keys marked, but which keys relate to which is not shown"
      proficient: "A diagram or list shows every table, its columns, which are keys, and which key in one table relates to which key in another, with each table's purpose described"
    - weight: 5
      description: "Connect to the MySQL database at db4free"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the service connects to the db4free MySQL database and reports a clear message if it cannot does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the service connects to the db4free MySQL database and reports a clear message if it cannot; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the service connects to the db4free MySQL database and reports a clear message if it cannot; bad input, empty results and error responses are handled without crashing"
    - weight: 9
      description: "RESTful backend accepts and stores objects"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the backend accepts an object over HTTP and stores it in the right tables does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the backend accepts an object over HTTP and stores it in the right tables; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the backend accepts an object over HTTP and stores it in the right tables; bad input, empty results and error responses are handled without crashing"
    - weight: 5
      description: "Query stored items"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the backend queries stored items and returns them as JSON does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the backend queries stored items and returns them as JSON; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the backend queries stored items and returns them as JSON; bad input, empty results and error responses are handled without crashing"
    - weight: 9
      description: "At least one endpoint runs a SQL JOIN"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: an endpoint runs a SQL JOIN across your tables and returns the combined result does not happen, or happens incorrectly"
      progressing: "Met on the basic case: an endpoint runs a SQL JOIN across your tables and returns the combined result; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: an endpoint runs a SQL JOIN across your tables and returns the combined result; bad input, empty results and error responses are handled without crashing"
    - weight: 7
      description: "Web client inserts, queries and lists"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the node.js or browser client inserts, queries and lists the data through your service does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the node.js or browser client inserts, queries and lists the data through your service; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the node.js or browser client inserts, queries and lists the data through your service; bad input, empty results and error responses are handled without crashing"
    - weight: 7
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open"
      beginning: "A screencast opens, but it shows only part of the program, or it has no narration"
      progressing: "The screencast shows the program running on realistic input with narration, but skips one feature or does not say how to use it"
      proficient: "The screencast shows the program running on realistic input, narrates every feature, and explains to a new developer how to use it"
    - weight: 6
      description: "Code quality: structure and style guide"
      preemerging: "The code is one tangled block, or it departs sharply from the course style guide throughout"
      beginning: "The code runs, but long functions, repeated code or unclear structure make it hard to read, and the style guide is missed in several places"
      progressing: "The code is split into sensible functions or modules and mostly follows the style guide, with a few slips (for example a long function or inconsistent indentation)"
      proficient: "The code is split into short, single-purpose functions or modules, has no repeated blocks, and follows the style guide throughout"
    - weight: 10
      description: "Use of first-draft feedback"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
    - weight: 4
      description: "Submitted on time"
      preemerging: "Not submitted, or submitted after the deliverable closed (10 days after the due date, and never during finals week)"
      beginning: "Submitted 6 to 10 days after the due date, so 60% to 100% of the late penalty applies"
      progressing: "Submitted 1 to 5 days after the due date, with the 10% per day late penalty applied"
      proficient: "Submitted by the due date, with the final commit and the submission both timestamped on or before it"
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in the required place, or the repository or link cannot be opened by the grader"
      beginning: "Submitted, but with a logistics error such as the wrong repository, work left on a side branch, more than one competing submission, or a broken link in the README"
      progressing: "Submitted correctly in your GitHub Classroom repository for this assignment (the assignment's clone link), with the final work on the main branch, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your GitHub Classroom repository for this assignment (the assignment's clone link), with the final work on the main branch; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers the schema diagram or list, how the tables relate, how to set the database connection and how to run the service and client, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the schema diagram or list, how the tables relate, how to set the database connection and how to run the service and client, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the service code, the client, the SQL for the schema, the schema documentation, package.json, the README and the screencast link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (and no database password in any file)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide anywhere"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or the names the assignment asks for are not used"
      progressing: "Names are mostly descriptive and consistent; one or two do not match the assignment or style guide"
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example table and column names that say what they hold, with key columns easy to spot); commit messages say what changed"
tags:
  - database
  
---

In this assignment, you will create a relational database using MySQL at [db4free](http://db4free.net), and connect to it from your web service.

## Part 1: Database Schema Design
First, decide what kind of data you'd like to represent.  Your database should have at least two tables that must be related through primary and foreign keys.  This can be anything you'd like, so feel free to be creative!  Whatever you decide, document your schema: list out or draw a diagram indicating the structure of your tables, and which columns are the keys.  Draw arrows (or write down a list) of which keys from which tables relate to which keys in the other table(s).

## Part 2: Web Service Backend
Next, develop a RESTful web service backend that accepts objects for storage in the relational database, and store / query those items accordingly.  At least one of your RESTful endpoints must execute a SQL JOIN statement that returns an aggregation of your tables as appropriate.

## Part 3: Testing with a Web Client
Finally, develop a client in node.js or in the web browser that inserts, queries, and lists the data from your database.

## Part 4: Presentation

Make a [Screencast](https://screencast-o-matic.com/) in which you demonstrate your program, and also review your codebase.  Imagine you are explaining how to use these API's to a new web service developer.  Give them a thorough tour!  I hope to solicit volunteers to demo their programs to the class!

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your service code and your client.
2. The SQL that creates your schema, and your schema documentation (a diagram or list).
3. `package.json`.
4. The link to your screencast, in your `README.md`.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the assignment asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
