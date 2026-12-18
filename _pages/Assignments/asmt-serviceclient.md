---
layout: assignment
permalink: /Assignments/ServiceClient
title: "CS471: Web and Mobile Development - Service Clients"


info:
  coursenum: CS471
  purpose: "To build a Node.js client that chains two REST APIs by feeding parsed data from the first response into the second request."
  githubclassroom:
    clonelink: https://classroom.github.com/a/Zg7pvINg
  points: 100
  goals:
    - To implement a web service client in node.js
  first_draft:
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Two services and working first call"
        one: "No services chosen or no working call."
        two: "Services named or request sent, without parsing or chaining plan."
        three: "Two services named, first response parsed, and chaining plan clear."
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
      description: "Two REST endpoints chosen and reported"
      preemerging: "Fewer than two endpoints."
      beginning: "Two used, unnamed in README."
      progressing: "Named in README without rationale or prior notice."
      proficient: "Both named in README with rationale, instructor notified, second depends on first."
    - weight: 10
      description: "Call and parse first service"
      preemerging: "Missing or crashes."
      beginning: "Requests without checking status or parsing."
      progressing: "Parses normal response, mishandles errors/empty results."
      proficient: "Checks status, parses response, and handles errors/empty results cleanly."
    - weight: 12
      description: "Chain first result into second request"
      preemerging: "Missing or calls are independent."
      beginning: "Second request uses hardcoded input."
      progressing: "Chains value on normal input, mishandles missing fields."
      proficient: "Extracts value from first response cleanly into second request, handling missing fields."
    - weight: 8
      description: "Process and display second result"
      preemerging: "Missing or prints nothing."
      beginning: "Dumps raw JSON without labels."
      progressing: "Prints readable output, skips empty/error handling."
      proficient: "Presents clear, labeled output and handles empty/error responses."
    - weight: 4
      description: "Errors and API keys handled"
      preemerging: "API keys committed or errors crash app."
      beginning: "Partial error handling or key in file."
      progressing: "Keys via env vars, one unhandled error case."
      proficient: "Keys read from env vars only; failed/empty requests print clear messages."
    - weight: 6
      description: "README: intended audience"
      preemerging: "No audience paragraph."
      beginning: "One-line audience without benefit."
      progressing: "Names audience and one benefit."
      proficient: "Explains who uses it and how it helps them, with a concrete example."
    - weight: 6
      description: "Screencast: demonstration"
      preemerging: "Missing or broken link."
      beginning: "Partial demo or no narration."
      progressing: "Narrated demo, skips a feature or usage."
      proficient: "Narrates every feature on realistic input for a new developer."
    - weight: 6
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
      progressing: "Covers services and audience, missing exact commands or reflection."
      proficient: "README has name, services, audience, env-var setup, exact install/run commands, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in GitHub Classroom repo: source code, package.json, README (audience + working screencast link)."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, build output, or keys committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, saved API responses, or keys."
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
  - restclient

---

## What to Do

1. **Choose two REST endpoints** that work together (notify me before starting so I can check if you need extra resources). Example APIs (any two are fine): [Google Calendar](https://developers.google.com/calendar/v3/reference), [Canvas](https://canvas.instructure.com/doc/api/), [Yahoo! Finance](https://rapidapi.com/apidojo/api/yahoo-finance1), [Pokemon](https://web.archive.org/web/20261120102042/https://pokeapi.co/docs/v2), [Nexmo SMS](https://developer.nexmo.com/api/sms), [ISS Location](https://wheretheiss.at/w/developer), [Spoonacular](https://spoonacular.com/food-api/docs), [OMDb](http://www.omdbapi.com/), [VoiceRSS](http://www.voicerss.org/api/), or [SEPTA](http://www3.septa.org/api/).
2. **Chain them in Node.js:** Call the first service, check status and parse the response, pass a parsed value into the second request, and print a clear, labeled result. Handle failed requests and empty results cleanly; read API keys from `process.env`.
3. **Document your audience:** Add a paragraph to `README.md` explaining who can use your program and how it helps them, with an example.
4. **Record a screencast:** Make a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your app and touring the codebase for a new developer. In-class demos are optional.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): Node.js source, `package.json`, and `README.md` (name, both endpoints and rationale, audience paragraph, env-var setup, exact install/run commands, screencast link, and first-draft reflection). Exclude `node_modules`, IDE/OS files, saved responses, and API keys via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] Both endpoints reported to instructor; second request genuinely uses data from the first
- [ ] Errors and empty results print clear messages; API keys come from `process.env` only
- [ ] Screencast opens without login and covers demo + code tour
- [ ] `README.md` has name, audience paragraph, install/run commands, and first-draft reflection
