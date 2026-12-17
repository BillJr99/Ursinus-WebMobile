---
layout: assignment
permalink: /Projects/Final
title: "Web and Mobile Development - Final Project"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/g/mP1CDFqH
  points: 100
  goals:
    - To demonstrate the fundamental concepts of programming in a unified project
    - To work effectively as a member of a small group using collaborative tools for software development
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Problem and scope"
        one: "The problem or the goal is unclear"
        two: "The problem is stated, but the scope is too big or too vague to finish"
        three: "A clear problem and a scope the team can finish in the time left"
      - description: "Interface definition"
        one: "No interface yet"
        two: "Some calls are listed, but data schemas or responses are missing"
        three: "Calls and data schemas written as if in a Swagger document, with verbs and nouns mapped properly"
      - description: "Authentication plan"
        one: "No plan for authentication"
        two: "OAuth or JWT is named, but not how it protects the database or lookup"
        three: "OAuth or JWT, and the authenticated database or NoSQL lookup, are described with what each call needs"
      - description: "Plan and milestones"
        one: "No plan for the remaining work"
        two: "A plan, but steps, dates or who does what are missing"
        three: "Steps with dates and who does what, ready to check against"
      - description: "Submitted on time"
        one: "Not submitted by the first-draft due date"
        two: "Submitted after the due date but before the final due date"
        three: "Submitted by the first-draft due date"
      - description: "Documentation"
        one: "No README or proposal text"
        two: "A short README, but no team members or no way to run anything"
        three: "A README that names the team members, states the problem and says what is done so far"
      - description: "Files, organization and naming"
        one: "Files are missing, dumped in one folder, or generated files are committed (for example node_modules)"
        two: "The needed files are present, with some unclear names or layout"
        three: "The proposal and interface definition are in clearly named files in a clear layout, with no generated files or secrets"
  rubric:
    - weight: 8
      description: "Project proposal and RESTful interface definition"
      preemerging: "No proposal or interface definition"
      beginning: "A proposal with an idea, but no calls or data schemas"
      progressing: "A proposal with calls and data schemas, missing some responses, errors or data types"
      proficient: "A proposal with every call and data schema (as in a Swagger document), including responses and errors, approved by the instructor"
    - weight: 10
      description: "Service endpoint interface design"
      preemerging: "Improper service endpoints, or verbs instead of a CRUD model"
      beginning: "An arbitrary mapping of endpoints to HTTP verbs (for example only GET or POST)"
      progressing: "Some endpoints are ambiguous or improperly mapped"
      proficient: "Endpoints are thoroughly defined for the application, as nouns mapped to the appropriate HTTP verbs"
    - weight: 10
      description: "Server implementation"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the server starts and implements each call in the interface definition with the right status and body does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the server starts and implements each call in the interface definition with the right status and body; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the server starts and implements each call in the interface definition with the right status and body; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Authenticated user database or NoSQL lookup"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a user logs in with OAuth or a JWT token, and the service uses that identity to read from a user database or a NoSQL collection, rejecting requests with no or a bad token does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a user logs in with OAuth or a JWT token, and the service uses that identity to read from a user database or a NoSQL collection, rejecting requests with no or a bad token; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a user logs in with OAuth or a JWT token, and the service uses that identity to read from a user database or a NoSQL collection, rejecting requests with no or a bad token; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "Client implementation"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the client calls the service and shows the results to the user does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the client calls the service and shows the results to the user; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the client calls the service and shows the results to the user; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Test cases"
      preemerging: "Testing is performed outside the unit test framework, or not at all"
      beginning: "Trivial test cases are in a unit test framework"
      progressing: "Test cases cover some, but not all, boundary cases and branches"
      proficient: "Test cases in a unit test framework cover all boundary cases and branches, and run with one command given in the README"
    - weight: 4
      description: "Code documented with Swagger"
      preemerging: "No Swagger documentation"
      beginning: "A Swagger page exists but lists only a few endpoints"
      progressing: "Swagger documents every endpoint, but not its schemas or errors"
      proficient: "Swagger documents every endpoint with its parameters, schemas and responses, and the page is served by the project"
    - weight: 6
      description: "Presentation (screencast or live)"
      preemerging: "No presentation was provided, or it could not be viewed, or it is not about the project"
      beginning: "A presentation summarizes the project, but has no demo and does not discuss broader impacts"
      progressing: "A presentation summarizes the project, gives a demo and discusses broader impacts"
      proficient: "A presentation summarizes the project, gives a demo, discusses broader impacts, and highlights challenges overcome and the methods the group used to develop it"
    - weight: 4
      description: "Team version control"
      preemerging: "The repository shows work by only one member, or a single commit"
      beginning: "Commits from every member, but with no branches, pull requests or messages that say what changed"
      progressing: "Commits from every member with clear messages, but little use of branches or reviews"
      proficient: "Every member (2 or 3) has commits, and the history shows branches or pull requests and clear messages"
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
      beginning: "Submitted, but with a logistics error such as the wrong repository, work on a side branch, team members not listed, or a presentation link that does not open"
      progressing: "Submitted correctly in your team's GitHub Classroom repository (the project's clone link), with the final work on the main branch and all team members listed in the README, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your team's GitHub Classroom repository (the project's clone link), with the final work on the main branch and all team members listed in the README; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers the project, every team member, how to install, configure authentication, run the tests and run the project, and whether the repository is public (extra credit), but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the project, every team member, how to install, configure authentication, run the tests and run the project, and whether the repository is public (extra credit), and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the server, the client, the tests, the Swagger document, the README with team members and the project proposal, and the presentation link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (and no OAuth client secret, JWT signing key or password in the repository)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies (for example server, client, tests and documentation in separate folders)"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout (for example server, client, tests and documentation in separate folders)"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or names the assignment specifies are not used"
      progressing: "Uses the names the assignment specifies, and a mostly consistent convention elsewhere; one or two names are unclear or inconsistent"
      proficient: "Uses every name the assignment specifies; everything else follows a reasonable convention of your choosing, applied consistently, with names that say what each file, function and variable is for; no particular convention is required"
tags:
  - project
  
---

In this project, you will propose a topic of your choosing and a group of at least 2 and up to 3 total members.  The project must be approved by the instructor before it may commence, but the topic is entirely up to you.  Multidisciplinary projects with a broader impact are encouraged, and you are welcome to collaborate with a stakeholder outside the department for inspiration on potential projects (this person is not to contribute code, only disciplinary context).  You are also encouraged to identify a stakeholder (please see me for assistance in this regard) who will advise you on the design of your project and test the final implementation.  

You will use git or another version control system to coordinate between your team.  

First, propse a project along with its RESTful interface definition.  Include your calls and data schemas (as if you were defining a Swagger document).  Your interface should include at least one authenticated user database or NoSQL lookup, authenticated with OAuth or a JWT token.  Then, implement your project server and client!  Finally, prepare as a team a project presentation using a screencast (such as [Screencast-O-Matic](https://screencast-o-matic.com/)) that you will share with the class for final presentations.  Alternatively, you may choose to present to a live class audience, as time permits.

Some possible projects include:

- Online debugging table for introductory students: a service-based mobile-friendly site that supports exception posting, commenting, resolution, and searching
- [Canvas](https://canvas.instructure.com/doc/api/) Course Manager: An organizational utility for students using Canvas with a personal [iCal](https://en.wikipedia.org/wiki/ICalendar) generator for your personal calendar

## Extra Credit (Up to 30%)
If you deploy your project publicly and make your repository/repositories publicly open source (please note this in your README), I will award 10% extra credit to your project.  Additionally, if you propose to deploy your project to a stakeholder group, and successfully do so, I will award 20% extra credit to your project!  Please note that you must propose the stakeholder group to the instructor when the interface and/or project proposal are due, and the instructor and stakeholder group must agree up front to participate!

## What to Turn In

Each team submits once, in the team's GitHub Classroom repository for this project (the clone link is on this page), with the final work on the `main` branch. Put these in the repository:

1. Your server and your client.
2. Your tests.
3. Your Swagger document.
4. `package.json`, so the project can be installed with `npm install`.
5. A `README.md` that lists every team member, gives the project proposal and your interface definition, explains how to install, configure authentication, run the tests and run the project, and says whether the repository is public (for the extra credit).
6. The link to your team's presentation screencast, in your `README.md`.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files, old copies of your work, or any keys, tokens or passwords, and add a `.gitignore` so these stay out of the repository.
