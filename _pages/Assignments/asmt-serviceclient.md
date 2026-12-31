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
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Services chosen and plan"
        one: "No services chosen and no plan."
        two: "Services chosen, or a plan, without showing how the first result feeds the second."
        three: "Two services named, with a plan showing which value from the first becomes the input to the second."
      - description: "First call working"
        one: "No call works yet."
        two: "A request is sent, but the response is not parsed."
        three: "The first service is called and its response is parsed and displayed."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or blocker is described, but not what you tried."
        three: "Specific questions about what is hard, along with what you already tried."
      - description: "On time"
        one: "Not submitted by the first-draft due date."
        two: "Submitted after the first-draft due date but before the final due date."
        three: "Submitted by the first-draft due date."
      - description: "Documented"
        one: "No README and no comments."
        two: "A short README or some comments, without notes on how to run the draft or what remains."
        three: "A README explaining how to run the draft and what is done or remaining, with comments at non-trivial points."
      - description: "Files and organization"
        one: "Files are missing or dumped together, or generated files (such as node_modules) are committed."
        two: "Required files are present, but the layout is unclear or one extra file is committed."
        three: "Source code and README in a clear layout, with no dependency folders, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 6
      description: "Two REST endpoints chosen and reported"
      preemerging: "Fewer than two service endpoints are used."
      beginning: "Two endpoints are used, but the README does not name them."
      progressing: "Both endpoints are named in the README, without explaining why they were chosen or confirming you notified the instructor."
      proficient: "Both endpoints are named in the README with why you chose them, the instructor was notified beforehand, and the second call depends on the first."
    - weight: 10
      description: "Connect to the first service, download and parse the result"
      preemerging: "Missing, or crashes before calling the first service."
      beginning: "Sends a request, but does not check the status or parse the response."
      progressing: "Calls the first endpoint, checks status, and parses the body on normal input, but mishandles errors or empty results."
      proficient: "Calls the first endpoint, checks status, parses the response into usable data, and handles errors or empty results without crashing."
    - weight: 12
      description: "Use the first result as input to the second request"
      preemerging: "Missing, or the two calls are independent."
      beginning: "Calls a second endpoint, but uses hardcoded input instead of data from the first response."
      progressing: "Passes a parsed value from the first response into the second request, but mishandles missing fields or URL encoding."
      proficient: "Extracts a value from the first response, builds the second request cleanly from it, and handles missing fields or bad values gracefully."
    - weight: 8
      description: "Process the second result and present it"
      preemerging: "Missing, or prints nothing."
      beginning: "Dumps raw JSON or unparsed text with no labels."
      progressing: "Parses the second response and prints a readable result, but skips edge cases such as empty results."
      proficient: "Parses the second response, presents a clear, labeled result to the user, and handles empty or error responses cleanly."
    - weight: 4
      description: "Errors and keys handled"
      preemerging: "API keys are hardcoded in the repository, or failed requests crash the program."
      beginning: "Handles one failure case, or leaves a key in a committed file."
      progressing: "Reads keys from environment variables and catches most errors, with one unhandled failure case."
      proficient: "Reads any API key from environment variables (never committed) and prints clear messages on failed requests, empty results, or missing fields."
    - weight: 6
      description: "README: intended audience"
      preemerging: "No audience paragraph."
      beginning: "Names an audience in one line, without saying how the program helps them."
      progressing: "Explains who can use the program and one way it helps."
      proficient: "Explains who can use the program and how it improves their workflow, life, or community, with a concrete example."
    - weight: 6
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open."
      beginning: "Opens, but shows only part of the program or has no narration."
      progressing: "Shows the program running on realistic input with narration, but skips a feature or omits how to use it."
      proficient: "Shows the program running on realistic input, narrates every feature, and explains how a new developer can use it."
    - weight: 6
      description: "Screencast: codebase review"
      preemerging: "Does not walk through the code."
      beginning: "Shows code on screen without explaining how it works."
      progressing: "Walks through most files and what they do, but skips key design decisions."
      proficient: "Gives a clear tour of every file and explains key design decisions for a new web-service developer."
    - weight: 6
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions or modules with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions or modules with no duplicated blocks and consistent formatting throughout."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that first-draft feedback was read, and the submission does not mention it."
      beginning: "Mentions the feedback, but the final code changes little."
      progressing: "Revises the code based on feedback and includes a short note on what changed."
      proficient: "Responds to first-draft feedback throughout and includes a short reflection in the README on what changed, what did not, and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the assignment locks (10 days after the due date, or the last day of class)."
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
      progressing: "README names both services, intended audience, and API key setup, but omits exact install and run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, names both services, explains the audience, documents API key env vars, gives exact install and run commands, and includes your first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Source code, package.json, README.md (with audience paragraph and screencast link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules, IDE configs, or saved API responses)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, saved API responses, or keys and tokens."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, documentation, and supporting files in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - restclient

---

## What to Do

In this assignment, you choose two REST service endpoints and connect them in Node.js so the output of the first service drives the request to the second.

### Part 1: Choose and Report Two Endpoints

1. Pick any two REST endpoints that make sense together. Here are examples to spark ideas (you do not have to pick from this list):
   - [Google Calendar](https://developers.google.com/calendar/v3/reference)
   - [Canvas](https://canvas.instructure.com/doc/api/)
   - [Yahoo! Finance](https://rapidapi.com/apidojo/api/yahoo-finance1)
   - [PokéAPI endpoints](https://pokeapi.co/api/v2/)
   - [Nexmo SMS Text Messaging](https://developer.nexmo.com/api/sms)
   - [International Space Station Location](https://wheretheiss.at/w/developer)
   - [Spoonacular Recipes](https://spoonacular.com/food-api/docs)
   - [Open Movie Database](http://www.omdbapi.com/)
   - [Text to Speech](http://www.voicerss.org/api/)
   - [SEPTA](http://www3.septa.org/api/)
2. Let me know which two endpoints you chose before you start coding. This is not to restrict your idea, only to check whether you need extra resources or keys.

### Part 2: Build the Chained Client

1. Call the first endpoint from Node.js, check the HTTP status, and parse the response body.
2. Extract a value from that parsed result and use it as input to a request to the second endpoint.
3. Parse the second response and present a clear, labeled result to the user.
4. Handle failed requests, empty results, and missing fields without crashing. Read any API keys from environment variables (`process.env`) and never commit them to the repository.
5. In `README.md`, write a paragraph describing your **intended audience**: who can use your program, and how it improves their workflow, life, or community, with a concrete example.

### Part 3: Record Your Screencast

Record a [Screencast](https://screencast-o-matic.com/) (or equivalent) that both demonstrates your program running on realistic input and walks through your codebase. Imagine you are explaining these APIs to a new web-service developer and give them a clear tour. Volunteers may also demo their work in class (optional).

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Node.js source code.
2. `package.json`.
3. `README.md` with your name at the top, both endpoints and why you chose them, your intended-audience paragraph, API key setup instructions, exact install and run commands, the link to your screencast, and (for the final draft) your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), saved API responses, and API keys out of the repository with a `.gitignore`.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Both endpoints are named in `README.md` and you notified the instructor before starting.
- [ ] The second request genuinely uses parsed data from the first response.
- [ ] Failed requests, empty results, and missing fields print clear messages instead of crashing.
- [ ] No API keys, tokens, or `node_modules` are committed to Git.
- [ ] Your screencast link opens without a login and covers both a live demo and a code walkthrough.
- [ ] `README.md` includes your name, exact install/run commands, audience paragraph, and first-draft revision note.
