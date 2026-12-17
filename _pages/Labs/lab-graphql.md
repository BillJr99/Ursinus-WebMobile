---
layout: assignment
permalink: /Labs/GraphQL
title: "Web and Mobile Development: GraphQL"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/AV8Ieo_D
  points: 100
  goals:
    - To implement a service interface contract with GraphQL
  rubric:
    - weight: 10
      description: "Previous assignment or lab chosen and still working"
      preemerging: "No earlier work is chosen"
      beginning: "An earlier work is chosen, but the README does not name it, or it no longer runs"
      progressing: "The earlier work is named and runs, but its original behavior is partly changed"
      proficient: "The earlier work is named in the README and its original behavior is intact next to the new GraphQL interface"
    - weight: 14
      description: "GraphQL schema defines the types"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the schema defines a type for each kind of data and the query fields that return them, with correct scalar types does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the schema defines a type for each kind of data and the query fields that return them, with correct scalar types; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the schema defines a type for each kind of data and the query fields that return them, with correct scalar types; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Queries return the correct data"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a query for each kind of data returns the same data as the original interface does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a query for each kind of data returns the same data as the original interface; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a query for each kind of data returns the same data as the original interface; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Resolvers use the existing data or service"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each resolver reads from the data store or code of the earlier work and not from copied sample data does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each resolver reads from the data store or code of the earlier work and not from copied sample data; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each resolver reads from the data store or code of the earlier work and not from copied sample data; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "GraphQL endpoint served and tested"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the GraphQL endpoint starts, and the README shows example queries with their results (from GraphiQL, curl or a client) does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the GraphQL endpoint starts, and the README shows example queries with their results (from GraphiQL, curl or a client); an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the GraphQL endpoint starts, and the README shows example queries with their results (from GraphiQL, curl or a client); bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Invalid queries handled"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a query with an unknown field or bad argument returns a GraphQL error message and the server stays running does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a query with an unknown field or bad argument returns a GraphQL error message and the server stays running; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a query with an unknown field or bad argument returns a GraphQL error message and the server stays running; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Code quality: structure and style guide"
      preemerging: "The code is one tangled block, or it departs sharply from the course style guide throughout"
      beginning: "The code runs, but long functions, repeated code or unclear structure make it hard to read, and the style guide is missed in several places"
      progressing: "The code is split into sensible functions or modules and mostly follows the style guide, with a few slips (for example a long function or inconsistent indentation)"
      proficient: "The code is split into short, single-purpose functions or modules, has no repeated blocks, and follows the style guide throughout"
    - weight: 4
      description: "Submitted on time"
      preemerging: "Not submitted, or submitted after the deliverable closed (10 days after the due date, and never during finals week)"
      beginning: "Submitted 6 to 10 days after the due date, so 60% to 100% of the late penalty applies"
      progressing: "Submitted 1 to 5 days after the due date, with the 10% per day late penalty applied"
      proficient: "Submitted by the due date, with the final commit and the submission both timestamped on or before it"
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in the required place, or the repository or link cannot be opened by the grader"
      beginning: "Submitted, but with a logistics error such as the wrong repository, work left on a side branch, or a broken link in the README"
      progressing: "Submitted correctly in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers which earlier work you extended, the schema, example queries and how to run the server, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers which earlier work you extended, the schema, example queries and how to run the server, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the code, the GraphQL schema file, package.json, and the README with example queries"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords"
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
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example type names in singular nouns and query names that say what they return); commit messages say what changed"

tags:
  - graphql
  
---

In this lab, you will select any previous assignment or lab, and add a GraphQL interface to it.

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your code, extending the earlier assignment or lab you chose (say which one in your `README.md`).
2. Your GraphQL schema file.
3. `package.json`.
4. Example queries, in your `README.md`.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the lab asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
