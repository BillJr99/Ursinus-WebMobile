---
layout: assignment
permalink: /Assignments/NoSQL
title: "CS471: Web and Mobile Development - NoSQL"


info:
  coursenum: CS471
  purpose: "To migrate your Databases assignment backend to MongoDB, replace your SQL JOIN with $lookup or multi-query aggregation, and keep your existing client working unchanged."
  githubclassroom:
    clonelink: https://classroom.github.com/a/I_WAcaGC
  points: 100
  goals:
    - To implement a NoSQL database in node.js using MongoDB
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan for the move to MongoDB"
        one: "No plan yet."
        two: "A plan to switch, without saying how the JOIN will be replaced."
        three: "A plan showing how each table becomes a collection and whether you will use $lookup or multiple queries."
      - description: "Working start"
        one: "Little or no code runs yet."
        two: "The service connects to MongoDB, but no endpoint uses it."
        three: "At least one endpoint stores or reads from a MongoDB collection."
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
        three: "Service code and README in a clear layout, with no dependency folders, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 12
      description: "Backend uses a MongoDB collection"
      preemerging: "Missing, or still relies on a relational database."
      beginning: "Connects to MongoDB, but fails to store or read documents."
      progressing: "Stores and reads documents in MongoDB with no relational database, but mishandles bad input or errors."
      proficient: "Stores and reads all data in MongoDB (no relational database) and handles bad input, empty results, and errors without crashing."
    - weight: 6
      description: "MongoDB connection is configurable"
      preemerging: "Connection string is hardcoded, or the service cannot reach MongoDB."
      beginning: "Connects, but URL and port are fixed in source code."
      progressing: "URL and port are configurable variables, but one is fixed or undocumented in the README."
      proficient: "MongoDB URL and port are read from environment variables or external config, and the README explains how to set them for local or cloud MongoDB."
    - weight: 6
      description: "Reuses the schema from the Databases assignment"
      preemerging: "Does not carry over the data from the Databases assignment."
      beginning: "Carries over some data, but drops fields or relationships."
      progressing: "Carries over all fields, but omits one relationship or explanation."
      proficient: "Carries over the same data and relationships, and the README explains how each relational table mapped to a collection or embedded field."
    - weight: 12
      description: "The former JOIN is reimplemented"
      preemerging: "Missing, or the JOIN endpoint no longer works."
      beginning: "Attempts a $lookup or multi-query join, but returns wrong or incomplete data."
      progressing: "Returns the combined result on normal input via $lookup or iteration, but mishandles missing matches or errors."
      proficient: "Returns the same combined result as the SQL JOIN via $lookup or multi-query iteration, handling empty or error cases cleanly."
    - weight: 8
      description: "All earlier endpoints still work"
      preemerging: "Missing, or earlier endpoints fail."
      beginning: "Only one or two earlier endpoints work."
      progressing: "Every insert, query, and list endpoint works on normal input, but mishandles edge cases."
      proficient: "Every earlier insert, query, and list endpoint returns the same results and handles bad input or errors cleanly."
    - weight: 6
      description: "Web client verified without changes"
      preemerging: "Client fails or is missing."
      beginning: "Client works for only one operation or required major rewrites."
      progressing: "Unchanged client inserts, queries, and lists on normal input, with minor edge-case issues."
      proficient: "Unchanged client inserts, queries, and lists data cleanly through the MongoDB-backed service."
    - weight: 8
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
      progressing: "README covers the schema migration, JOIN replacement, and MongoDB config, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, explains how tables became collections and how the JOIN works, documents MongoDB env vars, gives exact install/run commands, and includes your first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Service code, client, package.json, and README.md (with screencast link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules, database dumps, or credentials)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, database dumps, or MongoDB credentials."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, documentation, and supporting files in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - database
  - nosql

---

## What to Do

In this assignment, you swap the MySQL backend from the [Databases](./Databases) assignment for a [MongoDB](http://mongodb.com) NoSQL data store while keeping the same REST interface.

If you need a refresher on MongoDB with Node.js, see the [W3Schools MongoDB guide](https://www.w3schools.com/nodejs/nodejs_mongodb.asp) and the [Node.js MongoDB tutorial](https://www.guru99.com/node-js-mongodb.html). You may [install MongoDB locally](https://docs.mongodb.com/manual/installation/) or use a cloud MongoDB service.

### Part 1: Migrate the Backend to MongoDB

1. Configure your MongoDB URL and port via environment variables or external config (never hardcode credentials in your repository).
2. Carry over your schema from the [Databases](./Databases) assignment into MongoDB collections, and document in `README.md` how each table became a collection or embedded field.
3. Replace your relational SQL `JOIN` endpoint using either multiple queries with iteration or a MongoDB [`$lookup`](https://docs.mongodb.com/manual/reference/operator/aggregation/lookup/) aggregation. For reference, a `$lookup` in `MongoClient`:

   ```javascript
   // https://www.w3schools.com/nodejs/nodejs_mongodb_join.asp
   var dbo = db.db('mycollection')
   dbo.collection('People').aggregate([
     { $lookup:
        {
          from: 'Enrollments',
          localField: 'PersonID',
          foreignField: 'EnrollmentID',
          as: 'PeopleEnrollments'
        }
      }
     ]).toArray(function(err, result) {
         if (err) throw err;
         db.close();
   });
   ```

   corresponds to this SQL `JOIN`:

   ```sql
   SELECT * FROM People INNER JOIN Enrollments on Enrollments.EnrollmentID = People.PersonID
   ```

4. Confirm that all earlier insert, query, and list endpoints still return the same JSON shape and handle invalid input or empty results cleanly.

### Part 2: Verify with Your Existing Client

Run your web client from the Databases assignment against your new MongoDB-backed service. If your REST contract stayed consistent, the client should work with no changes.

### Part 3: Record Your Screencast

Record a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your running service and client and walking through your codebase for a new web-service developer. Volunteers may also demo in class (optional).

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Node.js service code and client.
2. `package.json`.
3. `README.md` with your name at the top, how your relational schema mapped to MongoDB collections, how you replaced the `JOIN`, how to set the MongoDB URL and port, exact install and run commands, the link to your screencast, and (for the final draft) your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), database dumps, and MongoDB credentials out of the repository with a `.gitignore`.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] No relational database code remains; all data is stored in and read from MongoDB.
- [ ] MongoDB URL and port come from environment variables or external config, with no committed credentials.
- [ ] The former `JOIN` endpoint returns the same combined JSON via `$lookup` or multi-query iteration.
- [ ] Your existing client inserts, queries, and lists data without changes.
- [ ] `README.md` includes your name, migration notes, install/run commands, screencast link, and first-draft revision note.
