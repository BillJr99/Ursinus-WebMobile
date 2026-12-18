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
      description: "Earlier project chosen and still works"
      preemerging: "No earlier work chosen."
      beginning: "Broken or unnamed in README."
      progressing: "Named and runs, original behavior partly altered."
      proficient: "Named in README; original behavior intact alongside GraphQL."
    - weight: 14
      description: "GraphQL schema defines types"
      preemerging: "Missing or fails to load."
      beginning: "Missing types, fields, or valid scalars."
      progressing: "Defines types and queries with minor omissions."
      proficient: "Defines every data type and query field cleanly with proper scalar types."
    - weight: 14
      description: "Queries return matching data"
      preemerging: "Queries fail to run."
      beginning: "Wrong or hardcoded fields returned."
      progressing: "Correct on normal input, mishandles empty results."
      proficient: "Every query returns the same data as the original interface cleanly."
    - weight: 12
      description: "Resolvers read real data store"
      preemerging: "Hardcoded sample data only."
      beginning: "Only some resolvers read real store/service."
      progressing: "Reads real store on normal input, weak error handling."
      proficient: "All resolvers read from the earlier project's real data store and handle errors."
    - weight: 12
      description: "GraphQL endpoint served and tested"
      preemerging: "Does not start or untested."
      beginning: "Starts, no example queries in README."
      progressing: "Example queries in README without outputs."
      proficient: "Endpoint runs; README shows example queries and their outputs."
    - weight: 6
      description: "Invalid queries handled"
      preemerging: "Invalid queries crash server."
      beginning: "Unhandled stack trace or hang."
      progressing: "Returns GraphQL error on most bad queries."
      proficient: "Unknown fields or bad args return a GraphQL error while server stays up."
    - weight: 6
      description: "Code quality and style"
      preemerging: "Tangled block ignoring formatting."
      beginning: "Long/repeated functions or inconsistent formatting."
      progressing: "Sensible functions with minor style slips."
      proficient: "Short, single-purpose functions, no duplication, consistent style."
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
      progressing: "Names project and queries, omits exact commands."
      proficient: "README has name, project extended, schema, example queries/outputs, and exact install/run commands; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: source, GraphQL schema, package.json, and README."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, duplicate copies, or secrets."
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
  - graphql

---

## What to Do

1. Pick any earlier assignment or lab, confirm it still runs unchanged, and name it in `README.md`.
2. Define a GraphQL schema (object types, scalar fields, and `Query` fields) and wire resolvers to that project's real data store or service (no hardcoded sample arrays).
3. Serve the GraphQL endpoint, verify both valid queries and invalid queries (bad fields/arguments return GraphQL errors without crashing), and put example queries with outputs in `README.md`.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): extended source code, GraphQL schema file, `package.json`, and `README.md` (name, earlier project extended, example queries + outputs, exact install/run commands). Exclude `node_modules`, IDE/OS files, and secrets via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] Earlier project still works alongside GraphQL; resolvers use its real data store
- [ ] Valid queries return matching data; invalid queries return GraphQL errors cleanly
- [ ] `README.md` has name, install/run commands, and example queries with outputs
