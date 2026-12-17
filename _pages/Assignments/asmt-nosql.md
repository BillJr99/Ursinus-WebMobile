---
layout: assignment
permalink: /Assignments/NoSQL
title: "CS471: Web and Mobile Development - NoSQL"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/I_WAcaGC
  points: 100
  goals:
    - To implement a NoSQL database in node.js using MongoDB
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Plan for the move to MongoDB"
        one: "No plan yet"
        two: "A plan to switch, but not how the JOIN will be done"
        three: "A plan that says how each table becomes a collection and whether you will use $lookup or several queries"
      - description: "Working start"
        one: "Little or no code runs yet"
        two: "The service connects to MongoDB, but no endpoint uses it"
        three: "At least one endpoint stores or reads from a MongoDB collection"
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
        three: "The service code and a README, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 12
      description: "Backend uses a MongoDB collection"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the service stores and reads its data in a MongoDB collection and no relational database is used does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the service stores and reads its data in a MongoDB collection and no relational database is used; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the service stores and reads its data in a MongoDB collection and no relational database is used; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "MongoDB connection is configurable"
      preemerging: "The connection is typed into the code, or the service cannot reach a MongoDB"
      beginning: "The connection works, but the URL and port are fixed in the code"
      progressing: "The URL and port are variables, but one is still fixed or the README does not say how to set them"
      proficient: "The URL and port are variables or configuration set outside the code, and the README says how to set them for a local or cloud MongoDB"
    - weight: 6
      description: "Reuses the schema from the Databases assignment"
      preemerging: "The data from the Databases assignment is not used"
      beginning: "Some of the data is used, but fields or relationships are lost"
      progressing: "The data is carried over with all fields, but one relationship is left out"
      proficient: "The same data and relationships are carried over, and the README says how each table became a collection or field"
    - weight: 12
      description: "The former JOIN is reimplemented"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the endpoint that was a SQL JOIN now returns the same combined result using a $lookup or several queries with iteration does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the endpoint that was a SQL JOIN now returns the same combined result using a $lookup or several queries with iteration; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the endpoint that was a SQL JOIN now returns the same combined result using a $lookup or several queries with iteration; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "All earlier endpoints still work"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: every earlier insert, query and list endpoint still returns the same results does not happen, or happens incorrectly"
      progressing: "Met on the basic case: every earlier insert, query and list endpoint still returns the same results; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: every earlier insert, query and list endpoint still returns the same results; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Web client verified without changes"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the unchanged client inserts, queries and lists data through the MongoDB-backed service does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the unchanged client inserts, queries and lists data through the MongoDB-backed service; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the unchanged client inserts, queries and lists data through the MongoDB-backed service; bad input, empty results and error responses are handled without crashing"
    - weight: 8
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
      progressing: "The README covers how the relational design became a MongoDB collection, how the JOIN was done, how to set the MongoDB URL and port, and how to run it, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers how the relational design became a MongoDB collection, how the JOIN was done, how to set the MongoDB URL and port, and how to run it, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the service code, the client, package.json, the README and the screencast link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including database dumps, and no MongoDB credentials in the code)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or names the assignment specifies are not used"
      progressing: "Uses the names the assignment specifies, and a mostly consistent convention elsewhere; one or two names are unclear or inconsistent"
      proficient: "Uses every name the assignment specifies; everything else follows a reasonable convention of your choosing, applied consistently, with names that say what each file, function and variable is for; no particular convention is required"
tags:
  - database
  - nosql
  
---

In this assignment, you will create a collection data store using [MongoDB](http://mongodb.com), which you will manipulate from a RESTful web service.  Here is a [step-by-step guide](https://www.w3schools.com/nodejs/nodejs_mongodb.asp) to creating a database and to creating collections, followed by a [tutorial](https://www.guru99.com/node-js-mongodb.html) using MongoDB locally via a node.js library.

Note that you will need to point to a mongo installation with your url - you can [install MongoDB](https://docs.mongodb.com/manual/installation/) if you would like, or use an existing cloud service and port as your URL and port number variable parameter.

## Part 1: Web Service Backend
Using your data schema from the [Databases](./Databases) assignment, modify  your web service backend to use a MongoDB NoSQL collection instead of your relational database.  Use multiple queries with iteration, or a [lookup](https://docs.mongodb.com/manual/reference/operator/aggregation/lookup/) to implement your former relational JOIN.

### Aggregation with a Lookup
To do a lookup using the `MongoClient` library, you can do the following in node.js:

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

This is equivalent to the following SQL JOIN statement:

```sql
SELECT * FROM People INNER JOIN Enrollments on Enrollments.EnrollmentID = People.PersonID
```

## Part 2: Testing with a Web Client
Hopefully, no changes are required to your web client to test your service!  Invoke your client to verify that everything continues to work normally.

## Part 3: Presentation

Make a [Screencast](https://screencast-o-matic.com/) in which you demonstrate your program, and also review your codebase.  Imagine you are explaining how to use these API's to a new web service developer.  Give them a thorough tour!  I hope to solicit volunteers to demo their programs to the class!

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your service code and your client.
2. `package.json`.
3. A description of how your relational design became a MongoDB collection and how the JOIN was done, in your `README.md`.
4. The link to your screencast, in your `README.md`.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
