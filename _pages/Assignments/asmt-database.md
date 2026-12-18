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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Schema design and working start"
        one: "No schema or running DB code."
        two: "Tables listed without keys/relations, or connects without storing."
        three: "At least 2 tables with PK/FK relations; service stores and queries back an item."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "Blocker named without what you tried."
        three: "Specific questions plus what you already tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or node_modules/passwords committed."
        two: "After first-draft date or minor README/layout gaps."
        three: "On time, README explains how to run/status, clean repo."
  rubric:
    - weight: 10
      description: "Normalized schema (2+ related tables)"
      preemerging: "No schema."
      beginning: "One table, or two tables with no linking key."
      progressing: "Linked by FK, but repeats data across tables."
      proficient: "Two or more normalized tables linked by primary and foreign keys."
    - weight: 6
      description: "Schema documentation"
      preemerging: "No schema docs."
      beginning: "Tables listed without keys."
      progressing: "Tables/keys listed without showing relationships."
      proficient: "Diagram or list shows all tables, columns, PK/FK links, and each table's purpose."
    - weight: 5
      description: "Connect to MySQL at db4free"
      preemerging: "Missing or crashes before connecting."
      beginning: "Fails to connect or hardcodes credentials."
      progressing: "Connects via config, crashes when unreachable."
      proficient: "Connects via env vars/config and reports a clear error if unreachable."
    - weight: 9
      description: "REST backend inserts objects"
      preemerging: "Missing or crashes on insert."
      beginning: "Accepts request without storing in right tables."
      progressing: "Stores valid objects, mishandles invalid input."
      proficient: "Stores objects in the right tables and handles bad input/errors cleanly."
    - weight: 5
      description: "Query stored items"
      preemerging: "Missing or crashes."
      beginning: "Returns raw errors or malformed output."
      progressing: "Returns JSON on normal input, mishandles empty/errors."
      proficient: "Queries stored items as clean JSON and handles empty/error cases."
    - weight: 9
      description: "SQL JOIN endpoint"
      preemerging: "No JOIN endpoint."
      beginning: "JOIN SQL fails or returns wrong rows."
      progressing: "Runs JOIN on normal input, mishandles empty/errors."
      proficient: "Executes SQL JOIN across related tables, returning combined JSON cleanly."
    - weight: 7
      description: "Web client inserts, queries, and lists"
      preemerging: "Missing or crashes."
      beginning: "Performs only one operation."
      progressing: "Inserts, queries, and lists on normal input, mishandles errors."
      proficient: "Node.js or browser client inserts, queries, and lists cleanly, handling errors."
    - weight: 7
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
      progressing: "Covers schema and DB config, missing exact commands or reflection."
      proficient: "README has name, schema docs, DB env vars, exact install/run commands, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in GitHub Classroom repo: service, client, schema SQL, schema docs, package.json, README (working screencast link)."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules or DB passwords committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, or DB passwords/keys."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout (service, schema, client, docs) and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - database

---

## What to Do

1. **Design a relational schema:** Pick any domain and design at least **two normalized MySQL tables** at [db4free](http://db4free.net) linked by primary and foreign keys. Commit your schema SQL and document all tables, columns, keys, and relationships in `README.md`.
2. **Build the REST backend:** Connect Node.js to db4free using environment variables (never commit passwords). Expose endpoints to insert and query records as JSON, including at least one endpoint that runs a **SQL `JOIN`** across your tables.
3. **Test with a client:** Build a Node.js or browser client that inserts, queries, and lists data (including the `JOIN` endpoint).
4. **Record a screencast:** Make a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your app and touring the codebase. In-class demos are optional.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): service code, client, schema SQL, schema diagram/list, `package.json`, and `README.md` (name, DB env-var setup, exact install/run commands, screencast link, and first-draft reflection). Exclude `node_modules`, IDE/OS files, and DB passwords via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] Two or more normalized tables linked by PK/FK, with SQL and docs in repo
- [ ] At least one endpoint runs a SQL `JOIN` and returns combined JSON
- [ ] Client inserts, queries, and lists cleanly without crashing on errors
- [ ] No `node_modules` or DB passwords committed; screencast opens without login
