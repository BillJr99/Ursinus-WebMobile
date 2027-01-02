---
layout: assignment
permalink: /Projects/Final
title: "Web and Mobile Development - Final Project"


info:
  coursenum: CS471
  purpose: "To work in a team of 2 or 3 to design, build, test, document with Swagger, and present an authenticated web-service app with real-world impact."
  githubclassroom:
    clonelink: https://classroom.github.com/g/mP1CDFqH
  points: 100
  goals:
    - To demonstrate core web-service concepts in a unified project
    - To collaborate effectively in a small team using Git
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Problem and scope"
        one: "The problem or goal is unclear."
        two: "The problem is stated, but the scope is too big or too vague to finish."
        three: "A clear problem and a scope the team can finish in the time remaining."
      - description: "Interface definition"
        one: "No interface yet."
        two: "Some calls are listed, without data schemas or responses."
        three: "Calls and data schemas written like a Swagger document, with nouns and HTTP verbs mapped cleanly."
      - description: "Authentication plan"
        one: "No authentication plan."
        two: "Names OAuth or JWT, without saying how it protects the database or lookup."
        three: "Describes OAuth or JWT and the authenticated database or NoSQL lookup, including what each call needs."
      - description: "Plan and milestones"
        one: "No plan for remaining work."
        two: "A plan exists, without steps, dates, or owner assignments."
        three: "Concrete steps with dates and who owns each piece."
      - description: "On time"
        one: "Not submitted by the first-draft due date."
        two: "Submitted after the first-draft due date but before the final due date."
        three: "Submitted by the first-draft due date."
      - description: "Documented"
        one: "No README or proposal text."
        two: "A short README, without team member names or how to run anything."
        three: "A README naming every team member, stating the problem, and noting what is done so far."
      - description: "Files, organization, and naming"
        one: "Files are missing, dumped together, or generated files (such as node_modules) are committed."
        two: "Required files are present, with some unclear names or layout."
        three: "Proposal and interface definition in clearly named files in a clean layout, with no generated files or secrets."
  rubric:
    - weight: 8
      description: "Project proposal and RESTful interface definition"
      preemerging: "No proposal or interface definition."
      beginning: "Proposal states an idea, with no endpoints or data schemas."
      progressing: "Proposal lists endpoints and data schemas, missing some responses, error cases, or types."
      proficient: "Instructor-approved proposal with every endpoint, data schema, response, and error defined clearly (as in a Swagger document)."
    - weight: 10
      description: "Service endpoint interface design"
      preemerging: "Endpoints are poorly defined or use verbs instead of a CRUD resource model."
      beginning: "Arbitrary mapping of endpoints to HTTP verbs (for example, only GET or POST)."
      progressing: "Most endpoints are resource nouns mapped to proper HTTP verbs, with a few ambiguous routes."
      proficient: "Endpoints are thoroughly defined as resource nouns mapped cleanly to the appropriate HTTP verbs."
    - weight: 10
      description: "Server implementation"
      preemerging: "Missing, or the server fails to start."
      beginning: "Server starts, but fails on basic calls from the interface definition."
      progressing: "Implements every endpoint on normal input with right status codes and bodies, but mishandles bad input or errors."
      proficient: "Implements every endpoint in the interface definition with right status codes and bodies, handling bad input, empty results, and errors cleanly."
    - weight: 10
      description: "Authenticated user database or NoSQL lookup"
      preemerging: "Missing, or authentication is not enforced."
      beginning: "Attempts OAuth or JWT, but fails to tie identity to a database/NoSQL lookup or accepts unauthenticated calls."
      progressing: "Authenticates with OAuth or JWT and queries the user store on valid tokens, but mishandles missing or expired tokens."
      proficient: "Authenticates with OAuth or JWT, reads from a user database or NoSQL collection using that identity, and rejects missing or invalid tokens cleanly."
    - weight: 4
      description: "Client implementation"
      preemerging: "Missing, or crashes before calling the service."
      beginning: "Calls only one endpoint or fails to display results."
      progressing: "Calls the service and displays results on normal input, with minor edge-case issues."
      proficient: "Calls the service cleanly, displays results clearly to the user, and handles errors or empty results without crashing."
    - weight: 8
      description: "Test cases"
      preemerging: "No unit tests, or testing is outside a test framework."
      beginning: "Only trivial tests in a unit test framework."
      progressing: "Unit tests cover some, but not all, boundary cases and branches."
      proficient: "Unit tests cover boundary cases and branches and run with one command documented in the README."
    - weight: 4
      description: "Code documented with Swagger"
      preemerging: "No Swagger documentation."
      beginning: "Swagger page exists, but lists only a few endpoints."
      progressing: "Swagger documents every endpoint, without schemas or error responses."
      proficient: "Swagger documents every endpoint with parameters, schemas, and responses, and is served by the running project."
    - weight: 6
      description: "Presentation (screencast or live). If you present virtually, your overall project grade cannot exceed a B. If you do not present, it cannot exceed a C."
      preemerging: "No presentation, or it will not open or is off topic."
      beginning: "Summarizes the project, without a live demo or broader impacts."
      progressing: "Summarizes the project, gives a demo, and discusses broader impacts."
      proficient: "Summarizes the project, gives a demo, discusses broader impacts, and highlights challenges overcome and development methods."
    - weight: 4
      description: "Team version control"
      preemerging: "Repository shows work by only one member, or a single commit."
      beginning: "Commits from every member, without branches, pull requests, or clear commit messages."
      progressing: "Commits from every member with clear messages, with limited use of branches or reviews."
      proficient: "Every team member (2 or 3) contributes commits, using branches or pull requests and clear commit messages."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that first-draft feedback was read, and the submission does not mention it."
      beginning: "Mentions the feedback, but the final code changes little."
      progressing: "Revises the project based on feedback and includes a short note on what changed."
      proficient: "Responds to first-draft feedback throughout and includes a short reflection in the README on what changed, what did not, and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the project locks (10 days after the due date, or the last day of class)."
      beginning: "Submitted two or more days late, before the lock."
      progressing: "Submitted up to one day late."
      proficient: "Submitted by 11:59 PM Eastern on the due date, with final commit and submission both on time."
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in GitHub Classroom, or the grader cannot open the repository."
      beginning: "Wrong repository, work left on a side branch, team members unlisted, or broken presentation link."
      progressing: "Submitted on main in your team's GitHub Classroom repository with all team members listed, with one minor link slip."
      proficient: "Submitted once on main in your team's GitHub Classroom repository (from the clone link on this page), all team members listed, and all links working without login."
    - weight: 5
      description: "Documented"
      preemerging: "No README and no comments."
      beginning: "Template or one-line README, with missing or unhelpful comments."
      progressing: "README covers the project, team members, auth setup, tests, and public-repo extra credit note, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README lists all team members, proposal, auth setup, exact install/test/run commands, public-repo note, and first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Server, client, tests, Swagger document, package.json, and README.md (with team members, proposal, and presentation link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules, OAuth secrets, or JWT signing keys)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, OAuth client secrets, JWT keys, or passwords."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies (for example, server, client, tests, and docs separated)."
      proficient: "Logical folder layout (server, client, tests, and docs in predictable folders) with consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - project

---

## What to Do

Form a team of **2 or 3 students** and coordinate your work with Git (using branches or pull requests so everyone's contributions are clear). Multidisciplinary projects with a broader community impact are encouraged. You may collaborate with a stakeholder outside the department for domain context, design advice, and testing (they may not write code; ask me if you would like help finding a stakeholder).

### Part 1: Proposal and Interface Design (First Draft)

1. Choose a topic and get it approved by me before you start building. Example ideas:
   - **Online debugging table for introductory students:** a mobile-friendly service for posting exceptions, commenting, resolving, and searching.
   - **[Canvas](https://canvas.instructure.com/doc/api/) Course Manager:** a student organizer with a personal [iCal](https://en.wikipedia.org/wiki/ICalendar) calendar generator.
2. Write your project proposal and full RESTful interface definition (every endpoint, HTTP verb, data schema, response, and error, structured like a Swagger document).
3. Design at least one **authenticated user database or NoSQL lookup** protected by OAuth or a JWT token.

### Part 2: Implementation, Tests, and Swagger Docs

1. Implement your server and client according to your approved interface definition, reading all OAuth secrets, JWT keys, and database credentials from environment variables.
2. Write unit tests in a test framework covering normal paths, boundary cases, and error branches, runnable with a single command.
3. Document every endpoint, schema, and response with Swagger, served directly by your project.

### Part 3: Team Presentation

Prepare a team presentation as a screencast (for example with [Screencast-O-Matic](https://screencast-o-matic.com/)) or a live class demo, as time permits. Summarize the project, demo the working app, discuss its broader impacts, and highlight challenges you overcame and how your team built it.

### Optional Extra Credit (Up to 30%)

- **+10% Open Source Deployment:** Deploy your project publicly and make your repository publicly open source (note this in `README.md`).
- **+20% Stakeholder Deployment:** Propose a stakeholder group up front (when the proposal/interface design is due) and successfully deploy to them. Both the instructor and the stakeholder group must agree up front to participate.

## What to Turn In

Submit once per team on the `main` branch of your team's GitHub Classroom repository (use the clone link at the top of this page):

1. Your server and client code.
2. Your unit tests.
3. Your Swagger document.
4. `package.json` so dependencies install with `npm install`.
5. `README.md` listing every team member, your project proposal and interface definition, auth setup instructions (no secrets), exact install/test/run commands, whether the repo is public (for extra credit), your presentation link, and your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), OAuth secrets, JWT keys, and passwords out of the repository with a `.gitignore`.

## How It Is Graded

Your interface design first draft is graded on the 1-to-3 first-draft rubric below. Your final project and presentation are graded on the 100-point rubric below, including how you revised from first-draft feedback. Matching the Proficient column in every row earns full credit. The 25 interface design points are scored from the "Project proposal and RESTful interface definition" and "Service endpoint interface design" rows, on your revised proposal and interface definition; the remaining rows make the 75 project and presentation points.

## Self-Check

Before you push your final commit, verify:

- [ ] Your topic was approved by the instructor and every team member has clear commits on `main` (via branches/PRs).
- [ ] At least one endpoint authenticates with OAuth or JWT, reads from a user database/NoSQL store, and rejects missing or bad tokens.
- [ ] Unit tests cover boundary cases and run with one command listed in `README.md`.
- [ ] Swagger documents every endpoint and is served by your running project.
- [ ] No `node_modules`, OAuth secrets, JWT keys, or passwords are committed.
- [ ] Your presentation link opens without a login and covers summary, demo, broader impacts, and challenges.
