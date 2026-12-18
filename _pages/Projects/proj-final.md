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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Proposal, interface, and auth plan"
        one: "Unclear scope or no interface/auth plan."
        two: "Endpoints or auth named, missing schemas or protection details."
        three: "Clear scope, Swagger-style endpoints/schemas, and OAuth/JWT user-store plan."
      - description: "Team milestones and feedback questions"
        one: "No milestones or questions."
        two: "Milestones without owners/dates, or vague questions."
        three: "Dated milestones with owners plus specific questions and what you tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or node_modules/secrets committed."
        two: "Submitted after first-draft date or minor README/layout gaps."
        three: "On time, README lists team and status, clean repo with no secrets."
  rubric:
    - weight: 8
      description: "Proposal and RESTful interface"
      preemerging: "No proposal or interface."
      beginning: "Idea only, no endpoints or schemas."
      progressing: "Endpoints and schemas listed, missing error cases."
      proficient: "Instructor-approved Swagger-style endpoints, schemas, responses, and errors."
    - weight: 10
      description: "REST endpoint design"
      preemerging: "Non-RESTful or verb-named endpoints."
      beginning: "Arbitrary HTTP verb mapping."
      progressing: "Mostly nouns with proper verbs, minor ambiguity."
      proficient: "Clear resource nouns mapped cleanly to CRUD HTTP verbs."
    - weight: 10
      description: "Server implementation"
      preemerging: "Missing or fails to start."
      beginning: "Starts but fails basic endpoints."
      progressing: "Handles normal requests, mishandles bad input or errors."
      proficient: "Implements every endpoint with proper status codes and error handling."
    - weight: 10
      description: "Authenticated user store lookup"
      preemerging: "No authentication."
      beginning: "Auth attempted but accepts unauthenticated calls or skips user lookup."
      progressing: "OAuth/JWT works on valid tokens, mishandles expired/missing tokens."
      proficient: "OAuth/JWT protects user database/NoSQL lookup and rejects bad/missing tokens."
    - weight: 4
      description: "Client implementation"
      preemerging: "Missing or crashes."
      beginning: "Calls only one endpoint or displays raw errors."
      progressing: "Calls service and renders results, minor edge-case slips."
      proficient: "Calls service cleanly, displays results, and handles errors gracefully."
    - weight: 8
      description: "Unit tests"
      preemerging: "No unit tests."
      beginning: "Trivial tests only."
      progressing: "Covers main paths, misses boundary/error cases."
      proficient: "Covers boundary cases and branches; runs with one README command."
    - weight: 4
      description: "Swagger documentation"
      preemerging: "No Swagger docs."
      beginning: "Partial endpoint list."
      progressing: "All endpoints listed, missing schemas or errors."
      proficient: "Every endpoint, parameter, schema, and response served by the app."
    - weight: 6
      description: "Team presentation"
      preemerging: "No presentation or broken link."
      beginning: "Summary only, no demo or broader impacts."
      progressing: "Summary, demo, and broader impacts."
      proficient: "Summary, live/recorded demo, broader impacts, challenges, and team process."
    - weight: 4
      description: "Team version control"
      preemerging: "Only one contributor or one commit."
      beginning: "All contribute, no branches/PRs or clear messages."
      progressing: "Clear commits from all, limited branches/PRs."
      proficient: "All 2-3 members contribute via branches/PRs with clear messages."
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
      progressing: "Covers setup/auth/tests, missing exact commands or reflection."
      proficient: "README lists team, proposal, auth env vars, exact install/test/run commands, public-repo note, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or multiple missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in team GitHub Classroom repo: server, client, tests, Swagger doc, package.json, README, and working presentation link."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, build output, or secrets committed."
      beginning: "Several unneeded files or keys committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, OAuth secrets, JWT keys, or passwords."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical folders (server, client, tests, docs) and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - project

---

## What to Do

Work in a team of **2 or 3** using Git branches and pull requests. Multidisciplinary projects with broader community impact are encouraged; you may consult an outside stakeholder for domain context and testing (no coding - ask me if you need help finding one).

1. **Proposal and interface (First Draft):** Get your topic approved before building. Write a proposal and Swagger-style REST interface (endpoints, verbs, schemas, responses, errors), including at least one **OAuth- or JWT-authenticated user database or NoSQL lookup**. Example ideas: an online debugging board for intro CS students, or a [Canvas](https://canvas.instructure.com/doc/api/) course manager with personal [iCal](https://en.wikipedia.org/wiki/ICalendar) export.
2. **Build, test, and document:** Implement the server and client (reading all OAuth secrets, JWT keys, and DB credentials from environment variables), add unit tests runnable with one command, and serve Swagger docs covering every endpoint.
3. **Present:** Deliver a team screencast (e.g., [Screencast-O-Matic](https://screencast-o-matic.com/)) or live demo covering summary, demo, broader impacts, challenges, and team workflow.
4. **Optional extra credit (up to 30%):** **+10%** for deploying publicly with an open-source repo (note in `README.md`); **+20%** for deploying to a stakeholder group approved up front with the proposal.

## What to Turn In

Submit once per team on `main` in your team GitHub Classroom repo (clone link above): server, client, unit tests, Swagger doc, `package.json`, and `README.md` (team members, proposal, auth env-var setup, exact install/test/run commands, presentation link, public-repo note, and first-draft revision reflection). Add a `.gitignore` to exclude `node_modules`, IDE/OS files, and all secrets.

## How It Is Graded

Your first draft is scored on the 9-point rubric below; your final project is scored on the 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] Topic approved; all team members have commits via branches/PRs on `main`
- [ ] OAuth/JWT lookup enforces auth and rejects bad/missing tokens
- [ ] Unit tests run with one command; Swagger serves every endpoint
- [ ] No `node_modules`, OAuth secrets, JWT keys, or passwords committed
- [ ] Presentation link opens without login; `README.md` has all required sections
