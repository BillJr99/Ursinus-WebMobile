---
layout: assignment
permalink: /Assignments/PWA
title: "CS471: Web and Mobile Development - PWA"


info:
  coursenum: CS471
  purpose: "To build a card-based Progressive Web App that fetches live data from a web service and caches assets with a service worker for offline use."
  githubclassroom:
    clonelink: https://classroom.github.com/a/P7BL-rBc
  points: 100
  goals:
    - To implement a Progressive Web App (PWA)
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Topic and plan"
        one: "No topic or plan yet."
        two: "A topic is chosen, without a plan for the service worker, cache, or cards."
        three: "A topic, backend service, and plan for the service worker, cache, and cards."
      - description: "Working start"
        one: "Little or no code runs yet."
        two: "A page loads, or a service worker is registered, but nothing is cached."
        three: "A page loads, a service worker is registered, and data from the service is displayed."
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
        three: "Page, service worker, and README in a clear layout, with no dependency folders, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 4
      description: "Topic chosen and described"
      preemerging: "No topic is stated."
      beginning: "States a topic, without saying what the app lists."
      progressing: "States what the app lists, without naming the backend service."
      proficient: "States what the app lists and which backend service it calls (ideally one you built earlier) in the README."
    - weight: 10
      description: "Service worker intercepts fetch calls"
      preemerging: "Missing, or no service worker is registered."
      beginning: "Registers a service worker, but fetch calls are not intercepted."
      progressing: "Service worker intercepts fetch calls on normal loads, but mishandles failed requests or errors."
      proficient: "Service worker registers cleanly, intercepts every fetch the page makes, and handles failed requests without crashing."
    - weight: 10
      description: "Cache is provided"
      preemerging: "Missing, or nothing is cached."
      beginning: "Creates a cache, but the app fails to load when offline."
      progressing: "Caches core assets and loads offline on normal paths, with minor missing resources or error handling."
      proficient: "Caches app files and data so the app loads cleanly with the network disabled and handles cache misses gracefully."
    - weight: 10
      description: "Web service supplies data dynamically"
      preemerging: "Data is hardcoded or missing."
      beginning: "Attempts a fetch, but fails to render returned data."
      progressing: "Fetches live data from a web service and renders it on normal responses, but mishandles empty or error responses."
      proficient: "Calls a web service at runtime, renders the returned data dynamically, and handles empty or error responses cleanly."
    - weight: 8
      description: "Data is presented as cards"
      preemerging: "No card layout."
      beginning: "Items display as raw text or inconsistent blocks."
      progressing: "Each item renders as a card, with minor layout or responsiveness slips."
      proficient: "Each item from the service renders as a consistent, readable card."
    - weight: 8
      description: "Each card links or interacts"
      preemerging: "Cards are static with no links or interaction."
      beginning: "Only some cards link or respond to user interaction."
      progressing: "Every card links or opens a front-end action, with minor edge-case errors."
      proficient: "Every card links out or provides working front-end interaction for that item without errors."
    - weight: 8
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open."
      beginning: "Opens, but shows only part of the program or has no narration."
      progressing: "Shows the app running (including offline mode) with narration, but skips a feature or omits how to use it."
      proficient: "Demonstrates the PWA online and offline on realistic input, narrates every feature, and walks through the codebase."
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
      progressing: "README covers the topic, backend service, caching strategy, and how to test offline, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, covers the topic, backend service, caching strategy, exact serve/test commands, and first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Page, service worker, manifest (if used), scripts, styles, and README.md (with screencast link) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules, downloaded libraries, or saved caches)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, downloaded large libraries, saved caches, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies (for example, service worker at site root, scripts and styles in their own folders)."
      proficient: "Logical folder layout (service worker at site root, scripts and styles in predictable folders) with consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - pwa

---

## What to Do

In this assignment, you build a Progressive Web App (PWA) following the model we covered in class.

### Part 1: Build the PWA

1. Pick a topic for your app. A great option is to build a front end for a backend web service you already created earlier this term.
2. Fetch your listing data dynamically from a web service at runtime (do not hardcode the items in HTML or JavaScript).
3. Render each item in a consistent **card-style** layout, and give each card a working link or front-end interaction.
4. Register a `serviceWorker` that intercepts `fetch` calls and caches your app assets and data so the app still loads when you disable the network in DevTools.

### Part 2: Record Your Screencast

Record a [Screencast](https://screencast-o-matic.com/) (or equivalent) demonstrating your PWA (both online and offline) and walking through your codebase for a new web-service developer. Volunteers may also demo in class (optional).

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your HTML page, service worker, web app manifest (if used), scripts, and styles.
2. `README.md` with your name at the top, your topic and backend service, how your service worker caches assets, exact commands to serve and test online and offline, the link to your screencast, and (for the final draft) your first-draft revision note.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), downloaded library copies, saved caches, and secrets out of the repository with a `.gitignore`.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Your app fetches live data from a web service and renders it as consistent cards.
- [ ] Every card links out or supports a working interaction.
- [ ] Your `serviceWorker` registers without errors, intercepts `fetch` requests, and serves the app offline.
- [ ] No `node_modules`, saved caches, or secrets are committed.
- [ ] `README.md` includes your name, serve/test instructions, screencast link, and first-draft revision note.
