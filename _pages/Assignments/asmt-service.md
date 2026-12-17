---
layout: assignment
permalink: /Assignments/Service
title: "CS471: Web and Mobile Development - RESTful Services"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/8DnXHFfM
  points: 100
  goals:
    - To implement a web service in node.js using express and mongoose
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Design and endpoints"
        one: "No design yet"
        two: "Some endpoints are listed, but the data types or the verbs are missing"
        three: "Endpoints, verbs and data types are written down, with the partner discussion noted"
      - description: "Working start"
        one: "Little or no code runs yet"
        two: "The express service starts, or the model exists, but no route works"
        three: "The service starts and at least one route stores or returns data"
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
        three: "The service code, the model and a README with the design, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 6
      description: "Stakeholder-based design discussion"
      preemerging: "No discussion with a partner is documented"
      beginning: "A partner is named, but the README does not say what was discussed"
      progressing: "The README records the discussion and one design decision that came from it"
      proficient: "The README records the partner, what was discussed, and the design decisions that came from it, including endpoints and data types"
    - weight: 8
      description: "Design document in the README"
      preemerging: "No design in the README"
      beginning: "The README lists some endpoints but not the data types or how to deploy"
      progressing: "The README lists the endpoints and data types, but a reader could not deploy and use the service from it alone"
      proficient: "A reader can deploy and use your service by reading the README alone: endpoints, verbs, data types, and example requests"
    - weight: 8
      description: "Data model with mongoose"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the model defines every field of the design with types, and saves to and reads from the database does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the model defines every field of the design with types, and saves to and reads from the database; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the model defines every field of the design with types, and saves to and reads from the database; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Express routes and service"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the express service starts and each route in the design responds with the right status and body does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the express service starts and each route in the design responds with the right status and body; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the express service starts and each route in the design responds with the right status and body; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Service endpoint interface design"
      preemerging: "Endpoints are improper or use verbs instead of a CRUD model"
      beginning: "An arbitrary mapping of endpoints to HTTP verbs (for example only GET or POST are used)"
      progressing: "Most endpoints are nouns mapped to the right verbs, but some are ambiguous or mapped improperly"
      proficient: "Endpoints are thoroughly defined for the application, as nouns with create, read, update and delete mapped to the appropriate HTTP verbs"
    - weight: 8
      description: "Service client invokes each operation"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the node.js or browser client calls every operation of the service and shows the result does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the node.js or browser client calls every operation of the service and shows the result; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the node.js or browser client calls every operation of the service and shows the result; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open"
      beginning: "A screencast opens, but it shows only part of the program, or it has no narration"
      progressing: "The screencast shows the program running on realistic input with narration, but skips one feature or does not say how to use it"
      proficient: "The screencast shows the program running on realistic input, narrates every feature, and explains to a new developer how to use it"
    - weight: 4
      description: "Screencast: codebase review"
      preemerging: "The screencast does not look at the code"
      beginning: "The code appears on screen, but the screencast does not explain it"
      progressing: "The screencast walks through most files and says what each does, but skips the key design decisions"
      proficient: "The screencast gives a thorough tour of every file, explains the key design decisions, and is aimed at a new web service developer"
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
      progressing: "The README covers the design, the partner discussion, how to deploy the service and example requests, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the design, the partner discussion, how to deploy the service and example requests, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the service code, the model, the client, package.json, the README with the design document, and the screencast link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including database dumps or a file with the database connection string)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies (for example models, routes and client in their own places)"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout (for example models, routes and client in their own places)"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide anywhere"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or the names the assignment asks for are not used"
      progressing: "Names are mostly descriptive and consistent; one or two do not match the assignment or style guide"
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example route, model and field names that match the README design); commit messages say what changed"
tags:
  - restservice
  
---

In this assignment, you will design a RESTful service interface and implement it using node.js.  You will test your service with a client that you will implement in node.js or in a web browser using JavaScript.

## Part 1: Stakeholder-Based Design

Choose a partner with whom you will discuss your model interface.  Your RESTful endpoints and data types should be well-established here.  Please document the results of this discussion and your overall design in your README.  I should be able to deploy and use your service by just reading your design document in the README.

Prior to proceeding, notify the instructor of the general service that you plan to implement, and the design and interface you plan to utilize.

## Part 2: Service Implementation
Craete your model, routes, and `express` service in node.js, according to the design you determined with your partner.

## Part 3: Service Client
Develop a service client in node.js or a browser webpage to invoke each operation of your service.

## Part 4: Presentation

Make a [Screencast](https://screencast-o-matic.com/) in which you demonstrate your program, and also review your codebase.  Imagine you are explaining how to use these API's to a new web service developer.  Give them a thorough tour!  I hope to solicit volunteers to demo their programs to the class!

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your service code, including the model, and your client.
2. `package.json`, so the service can be installed with `npm install`.
3. The design document, including the discussion with your partner, in your `README.md` (or linked from it).
4. The link to your screencast, in your `README.md`.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the assignment asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
