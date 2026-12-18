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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Partner design and working start"
        one: "No design or running code."
        two: "Partial endpoints or server starts without working routes."
        three: "Endpoints, verbs, types, partner notes written; at least one route stores/returns data."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "Blocker named without what you tried."
        three: "Specific questions plus what you already tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or node_modules/secrets committed."
        two: "After first-draft date or minor README/layout gaps."
        three: "On time, README explains how to run/status, clean repo."
  rubric:
    - weight: 6
      description: "Stakeholder design discussion"
      preemerging: "No partner discussion documented."
      beginning: "Partner named without discussion notes."
      progressing: "Records discussion and one design decision."
      proficient: "Records partner, discussion, and resulting endpoint/type decisions in README."
    - weight: 8
      description: "API design document in README"
      preemerging: "No design doc."
      beginning: "Lists some endpoints without types or deploy steps."
      progressing: "Lists endpoints and types, insufficient to deploy/call."
      proficient: "Reader can deploy and call every endpoint from README (routes, verbs, types, examples)."
    - weight: 8
      description: "Mongoose data model"
      preemerging: "Missing or fails to load."
      beginning: "Misses fields or fails to read/write."
      progressing: "Reads/writes valid data, mishandles bad input/errors."
      proficient: "Defines all fields with types, reads/writes cleanly, handles invalid input and errors."
    - weight: 10
      description: "Express routes and service"
      preemerging: "Missing or fails to start."
      beginning: "Routes mismatch design or fail normal requests."
      progressing: "Handles normal requests, mishandles missing IDs/bad input."
      proficient: "Every route returns proper status/body and handles invalid input, missing items, and errors."
    - weight: 10
      description: "REST endpoint interface design"
      preemerging: "Non-RESTful or verb-named endpoints."
      beginning: "Arbitrary HTTP verb mapping."
      progressing: "Mostly resource nouns with proper verbs, minor ambiguity."
      proficient: "Resource nouns mapped cleanly to POST, GET, PUT/PATCH, and DELETE."
    - weight: 8
      description: "Service client exercises all operations"
      preemerging: "Missing or crashes."
      beginning: "Calls only one or two operations."
      progressing: "Calls all CRUD operations on normal input, mishandles errors."
      proficient: "Node.js or browser client invokes every CRUD operation and handles errors cleanly."
    - weight: 4
      description: "Screencast: demonstration"
      preemerging: "Missing or broken link."
      beginning: "Partial demo or no narration."
      progressing: "Narrated demo, skips a feature or usage."
      proficient: "Narrates service and client on realistic input for a new developer."
    - weight: 4
      description: "Screencast: codebase review"
      preemerging: "No code walkthrough."
      beginning: "Shows code without explanation."
      progressing: "Walks through files, skips key design decisions."
      proficient: "Clear tour of every file and key design decisions."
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
      progressing: "Covers design and partner notes, missing exact commands or reflection."
      proficient: "README has name, design doc, partner notes, exact install/run commands, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in GitHub Classroom repo: service, model, client, package.json, README (design + working screencast link)."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, dumps, or connection strings committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, DB dumps, or connection strings/secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical folders (models, routes, client) and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - restservice

---

## What to Do

1. **Design with a partner:** Agree on your resource nouns, CRUD HTTP verbs, and field types. Document the partner discussion and full API design in `README.md` (routes, verbs, types, and example requests) so someone can deploy and call your service from the README alone. Notify me of your design before coding.
2. **Implement the service:** Build your Mongoose model and Express routes in Node.js, handling invalid input, missing IDs, and DB errors cleanly. Read your DB connection string from `process.env`.
3. **Build a client:** Write a Node.js or browser client that exercises every CRUD operation and prints clear results.
4. **Record a screencast:** Make a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your service and client and touring the codebase. In-class demos are optional.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): Express service, Mongoose model, client, `package.json`, and `README.md` (name, partner discussion, API design doc, exact install/run commands, screencast link, and first-draft reflection). Exclude `node_modules`, IDE/OS files, DB dumps, and connection strings via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] Design reported to instructor; `README.md` has partner notes, full API spec, and install/run commands
- [ ] All endpoints use resource nouns mapped cleanly to CRUD verbs
- [ ] Client exercises create, read, update, and delete without crashing on errors
- [ ] No `node_modules`, DB dumps, or connection strings committed; screencast opens without login
