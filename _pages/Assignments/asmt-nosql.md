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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "MongoDB migration plan and working start"
        one: "No plan or working MongoDB code."
        two: "Connects without an endpoint, or plan omits JOIN replacement."
        three: "Maps tables to collections, specifies $lookup or multi-query plan, and one endpoint works."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "Blocker named without what you tried."
        three: "Specific questions plus what you already tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or node_modules/credentials committed."
        two: "After first-draft date or minor README/layout gaps."
        three: "On time, README explains how to run/status, clean repo."
  rubric:
    - weight: 12
      description: "Backend uses MongoDB collections"
      preemerging: "Missing or still uses SQL."
      beginning: "Connects without storing/reading documents."
      progressing: "Stores/reads in MongoDB, mishandles bad input or errors."
      proficient: "All data stored/read in MongoDB (no SQL); handles bad input and errors cleanly."
    - weight: 6
      description: "Configurable MongoDB connection"
      preemerging: "Hardcoded or cannot reach MongoDB."
      beginning: "URL and port fixed in source code."
      progressing: "Configurable, missing README setup notes."
      proficient: "URL/port read from env vars or config; README explains local or cloud setup."
    - weight: 6
      description: "Carries over Databases schema"
      preemerging: "Databases schema not used."
      beginning: "Drops fields or relationships."
      progressing: "All fields kept, omits one relationship or explanation."
      proficient: "All data and relationships preserved; README maps each table to a collection/field."
    - weight: 12
      description: "Former SQL JOIN reimplemented"
      preemerging: "Missing or broken."
      beginning: "$lookup or iteration returns wrong/incomplete data."
      progressing: "Returns combined JSON on normal input, mishandles empty/errors."
      proficient: "Returns the same combined result via $lookup or multi-query iteration cleanly."
    - weight: 8
      description: "All earlier endpoints still work"
      preemerging: "Earlier endpoints fail."
      beginning: "Only one or two work."
      progressing: "All work on normal input, mishandle edge cases."
      proficient: "Every earlier insert, query, and list endpoint returns matching results cleanly."
    - weight: 6
      description: "Existing client works unchanged"
      preemerging: "Client fails or missing."
      beginning: "Works for one operation or heavily rewritten."
      progressing: "Unchanged client works on normal input, minor edge issues."
      proficient: "Unchanged client inserts, queries, and lists cleanly against MongoDB."
    - weight: 8
      description: "Screencast: demonstration"
      preemerging: "Missing or broken link."
      beginning: "Partial demo or no narration."
      progressing: "Narrated demo, skips a feature or usage."
      proficient: "Narrates service, client, and codebase on realistic input for a new developer."
    - weight: 6
      description: "Code quality and style"
      preemerging: "Tangled block ignoring formatting."
      beginning: "Long/repeated functions or inconsistent formatting."
      progressing: "Sensible functions with minor style slips."
      proficient: "Short, single-purpose functions, no duplication, consistent style."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No evidence feedback was used."
      beginning: "Mentions feedback, minimal changes."
      progressing: "Revises from feedback with a brief change note."
      proficient: "Applies feedback throughout with a README reflection on what changed and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the 10-day lock (or last class)."
      beginning: "Two or more days late, before lock."
      progressing: "Up to one day late."
      proficient: "Submitted on main by 11:59 PM Eastern on the due date."
    - weight: 6
      description: "Documented"
      preemerging: "No README or comments."
      beginning: "Template README; unhelpful comments."
      progressing: "Covers migration and JOIN, missing exact commands or reflection."
      proficient: "README has name, schema mapping, JOIN approach, MongoDB env vars, exact install/run commands, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in GitHub Classroom repo: service, client, package.json, README (working screencast link)."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, dumps, or credentials committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, DB dumps, or MongoDB credentials."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout and consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - database
  - nosql

---

## What to Do

Swap the MySQL backend from [Databases](./Databases) for [MongoDB](http://mongodb.com) (local [install](https://docs.mongodb.com/manual/installation/) or cloud; see [W3Schools MongoDB](https://www.w3schools.com/nodejs/nodejs_mongodb.asp) and [Node.js MongoDB tutorial](https://www.guru99.com/node-js-mongodb.html)).

1. **Migrate to MongoDB:** Read the MongoDB URL and port from environment variables (never commit credentials). Carry over your relational data into MongoDB collections and document the mapping in `README.md`.
2. **Replace the SQL `JOIN`:** Use multi-query iteration or a MongoDB [`$lookup`](https://docs.mongodb.com/manual/reference/operator/aggregation/lookup/) aggregation. For reference:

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

   matches:

   ```sql
   SELECT * FROM People INNER JOIN Enrollments on Enrollments.EnrollmentID = People.PersonID
   ```

3. **Verify unchanged client:** Run your existing Databases client against the MongoDB backend; if your REST contract stayed identical, it should work unchanged.
4. **Record a screencast:** Make a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your app and touring the codebase. In-class demos are optional.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): service, client, `package.json`, and `README.md` (name, table-to-collection mapping, JOIN approach, MongoDB env-var setup, exact install/run commands, screencast link, and first-draft reflection). Exclude `node_modules`, DB dumps, IDE/OS files, and credentials via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] All storage uses MongoDB (no SQL left); URL/port come from env vars
- [ ] Former `JOIN` returns matching combined JSON; all earlier endpoints work
- [ ] Unchanged client works cleanly; screencast opens without login
- [ ] `README.md` has name, migration notes, install/run commands, and first-draft reflection
