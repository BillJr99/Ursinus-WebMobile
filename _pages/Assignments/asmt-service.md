---
layout: assignment
permalink: /Assignments/Service
title: "CS471: Web and Mobile Development - RESTful Services"


info:
  coursenum: CS471
  purpose: "To design a CRUD RESTful service with a partner, implement it in Node.js with Express and Mongoose, and verify every operation with a client."
  githubclassroom:
    clonelink: https://classroom.github.com/a/8DnXHFfM
  points: 100
  goals:
    - To implement a web service in node.js using express and mongoose
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Design and endpoints"
        one: "No design yet."
        two: "Some endpoints are listed, but data types or HTTP verbs are missing."
        three: "Endpoints, HTTP verbs, and data types are written down, with your partner discussion noted."
      - description: "Working start"
        one: "Little or no code runs yet."
        two: "The Express service starts, or the model exists, but no route works."
        three: "The service starts and at least one route stores or returns data."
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
        three: "Service code, model, and README with design in a clear layout, with no dependency folders, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 6
      description: "Stakeholder-based design discussion"
      preemerging: "No partner discussion is documented."
      beginning: "A partner is named, without saying what was discussed."
      progressing: "Records the discussion and one design decision that came from it."
      proficient: "Records your partner, what you discussed, and the resulting design decisions (endpoints and data types) in the README."
    - weight: 8
      description: "Design document in the README"
      preemerging: "No design document in the README."
      beginning: "Lists some endpoints, but omits data types or deployment steps."
      progressing: "Lists endpoints and data types, but a reader cannot deploy and call the service from the README alone."
      proficient: "A reader can deploy and call every endpoint from the README alone: routes, HTTP verbs, data types, and example requests."
    - weight: 8
      description: "Data model with Mongoose"
      preemerging: "Missing, or crashes before loading the model."
      beginning: "Model exists, but misses fields or fails to read and write to the database."
      progressing: "Defines all fields with types and reads/writes on normal input, but mishandles invalid input or errors."
      proficient: "Defines every field of the design with types, reads and writes cleanly, and handles invalid input or database errors without crashing."
    - weight: 10
      description: "Express routes and service"
      preemerging: "Missing, or the Express server fails to start."
      beginning: "Server starts, but routes do not match the design or fail on normal requests."
      progressing: "Routes work for normal requests with right status codes and bodies, but mishandle missing IDs or invalid input."
      proficient: "Every designed route returns the right status code and body, and handles invalid input, missing items, and errors without crashing."
    - weight: 10
      description: "Service endpoint interface design"
      preemerging: "Endpoints are poorly defined or use verbs instead of a CRUD resource model."
      beginning: "Arbitrary mapping of endpoints to HTTP verbs (for example, only GET or POST)."
      progressing: "Most endpoints are nouns mapped to proper HTTP verbs, with a few ambiguous or mis-mapped routes."
      proficient: "Endpoints are well-defined resource nouns with create, read, update, and delete mapped cleanly to POST, GET, PUT/PATCH, and DELETE."
    - weight: 8
      description: "Service client invokes each operation"
      preemerging: "Missing, or crashes before calling the service."
      beginning: "Client calls only one or two operations."
      progressing: "Node.js or browser client invokes every CRUD operation on normal input, but mishandles errors or empty results."
      proficient: "Node.js or browser client invokes every CRUD operation, displays clear results, and handles errors or empty responses cleanly."
    - weight: 4
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open."
      beginning: "Opens, but shows only part of the program or has no narration."
      progressing: "Shows the program running on realistic input with narration, but skips a feature or omits how to use it."
      proficient: "Shows the service and client running on realistic input, narrates every feature, and explains how a new developer can use it."
    - weight: 4
      description: "Screencast: codebase review"
      preemerging: "Does not walk through the code."
      beginning: "Shows code on screen without explaining how it works."
      progressing: "Walks through most files and what they do, but skips key design decisions."
      proficient: "Gives a clear tour of every file and explains key design decisions for a new web-service developer."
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
      progressing: "README covers the design, partner discussion, deployment, and example requests, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, covers the design, partner discussion, example requests, exact install/run commands, and first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Service code, model, client, package.json, README.md (with design doc and screencast link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules, database dumps, or connection strings)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, database dumps, or connection strings and secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies (for example, models, routes, and client separated)."
      proficient: "Logical folder layout (such as models, routes, and client in predictable folders) with consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - restservice

---

## What to Do

In this assignment, you design a RESTful web service with a partner, implement it in Node.js with Express and Mongoose, and test every operation from a client.

### Part 1: Stakeholder-Based Design

1. Meet with a partner to discuss what your service will store and who will call it. Agree on your resource nouns, HTTP verbs (CRUD), and data types.
2. Document your partner discussion and full API design in `README.md`. Write it so a reader can deploy and call every endpoint from the `README.md` alone (include routes, verbs, field types, and example requests).
3. Notify me of your service idea and interface design before you begin coding.

### Part 2: Service Implementation

1. Define your Mongoose data model with every field and type from your design.
2. Implement your Express routes and service in Node.js so each endpoint follows REST conventions and handles invalid input, missing records, and database errors cleanly.
3. Read your database connection string from an environment variable rather than committing credentials to the repository.

### Part 3: Service Client

Build a client in Node.js or in a browser page that invokes every operation of your service (create, read, update, delete) and displays the responses clearly.

### Part 4: Record Your Screencast

Record a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your running service and client and walking through your codebase for a new web-service developer. Volunteers may also demo in class (optional).

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Express service code, Mongoose model, and client.
2. `package.json` so dependencies install with `npm install`.
3. `README.md` with your name at the top, your partner discussion and API design document, exact install and run commands, the link to your screencast, and (for the final draft) your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), database dumps, and connection strings or secrets out of the repository with a `.gitignore`.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] You notified the instructor of your service design before coding.
- [ ] `README.md` documents your partner discussion, every route and HTTP verb, field types, example requests, and install/run commands.
- [ ] Every endpoint uses resource nouns mapped cleanly to CRUD verbs.
- [ ] Your client exercises every operation without crashing on missing or invalid input.
- [ ] No `node_modules`, database dumps, or credentials are committed.
- [ ] Your screencast link opens without a login and covers both demo and code walkthrough.
