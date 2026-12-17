---
layout: assignment
permalink: /Labs/GraphQL
title: "Web and Mobile Development: GraphQL"


info:
  coursenum: CS471
  purpose: "To expose an earlier assignment or lab through a typed GraphQL schema and resolvers while keeping its original behavior intact."
  githubclassroom:
    clonelink: https://classroom.github.com/a/AV8Ieo_D
  points: 100
  goals:
    - To implement a service interface contract with GraphQL
  rubric:
    - weight: 10
      description: "Previous assignment or lab chosen and still working"
      preemerging: "No earlier work is chosen."
      beginning: "Names an earlier project, but it no longer runs or is not identified in the README."
      progressing: "Names and runs the earlier project, with part of its original behavior altered."
      proficient: "Names the earlier assignment or lab in the README and keeps its original behavior intact alongside the new GraphQL interface."
    - weight: 14
      description: "GraphQL schema defines the types"
      preemerging: "Missing, or crashes before loading the schema."
      beginning: "Schema exists, but misses types, fields, or valid scalar types."
      progressing: "Defines types and query fields with valid scalar types on normal input, with minor omissions."
      proficient: "Defines every data type and query field cleanly with appropriate scalar types."
    - weight: 14
      description: "Queries return the correct data"
      preemerging: "Missing, or queries fail to execute."
      beginning: "Queries run, but return wrong or hardcoded fields."
      progressing: "Queries return the expected data on normal input, but mishandle empty results."
      proficient: "Queries for each data type return the same data as the original interface and handle empty results cleanly."
    - weight: 12
      description: "Resolvers use the existing data or service"
      preemerging: "Missing, or resolvers return hardcoded sample data."
      beginning: "Only some resolvers read from the existing data store or service."
      progressing: "Resolvers read from the existing data store or service on normal input, with minor error-handling slips."
      proficient: "Every resolver reads from the earlier project's real data store or service and handles errors cleanly."
    - weight: 12
      description: "GraphQL endpoint served and tested"
      preemerging: "Endpoint does not start or is untested."
      beginning: "Endpoint starts, but no example queries or outputs appear in the README."
      progressing: "Endpoint runs and the README includes example queries, without their results."
      proficient: "GraphQL endpoint runs cleanly and the README shows example queries with their outputs (from GraphiQL, curl, or a client)."
    - weight: 6
      description: "Invalid queries handled"
      preemerging: "Invalid queries crash the server."
      beginning: "Returns an unhandled stack trace or hangs."
      progressing: "Returns a GraphQL error on most bad queries, with one unhandled case."
      proficient: "Unknown fields or bad arguments return a clear GraphQL error message while the server stays running."
    - weight: 6
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions or modules with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions or modules with no duplicated blocks and consistent formatting throughout."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the lab locks (10 days after the due date, or the last day of class)."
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
      progressing: "README names the extended project, schema, and example queries, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, names the extended project, documents the schema and example queries with results, and gives exact install/run commands; comments explain non-trivial code."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Source code, GraphQL schema file, package.json, and README.md (with example queries) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with schema, resolvers, server code, and documentation in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - graphql

---

## What to Do

Pick any earlier assignment or lab from this course and add a GraphQL interface alongside its existing behavior.

1. Choose one earlier project and verify it still runs unchanged. Note which project you chose in `README.md`.
2. Write a GraphQL schema defining the object types, scalar fields, and root `Query` fields for that project's data.
3. Implement resolvers backed by the earlier project's actual data store or service (do not hardcode sample data).
4. Serve the GraphQL endpoint and verify both valid queries (returning the same data as the original interface) and invalid queries (returning a GraphQL error without crashing the server).
5. Record example queries and their outputs (from GraphiQL, `curl`, or a client) in `README.md`.

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your extended source code (keeping the earlier project working).
2. Your GraphQL schema file.
3. `package.json`.
4. `README.md` with your name at the top, which earlier project you extended, example queries and outputs, and exact install and run commands.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and secrets out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks that your earlier project still works, your GraphQL schema and resolvers use the real data store, valid and invalid queries behave properly, example queries appear in `README.md`, and everything is submitted cleanly on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Your chosen earlier project still works unchanged alongside GraphQL.
- [ ] Your schema defines every data type and query field with appropriate scalar types.
- [ ] Resolvers read from your real data store or service (not hardcoded sample arrays).
- [ ] Bad field names or arguments return a GraphQL error without crashing the server.
- [ ] `README.md` has your name, install/run commands, and example queries with outputs.
