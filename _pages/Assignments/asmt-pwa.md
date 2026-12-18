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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Topic, backend plan, and working start"
        one: "No topic/plan or running code."
        two: "Page loads or worker registers without fetching/caching."
        three: "Topic and backend named; page loads, worker registers, and live data renders."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "Blocker named without what you tried."
        three: "Specific questions plus what you already tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or node_modules/secrets committed."
        two: "After first-draft date or minor README/layout gaps."
        three: "On time, README explains how to run/status, clean repo."
  rubric:
    - weight: 4
      description: "Topic and backend described"
      preemerging: "No topic stated."
      beginning: "Topic named without what the app lists."
      progressing: "Lists content without naming the backend service."
      proficient: "README states what the app lists and which backend service it calls."
    - weight: 10
      description: "Service worker intercepts fetches"
      preemerging: "Missing or unregistered."
      beginning: "Registered without intercepting fetch events."
      progressing: "Intercepts normal fetches, mishandles failed requests."
      proficient: "Registers cleanly, intercepts every fetch, and handles errors without crashing."
    - weight: 10
      description: "Offline cache works"
      preemerging: "Missing or nothing cached."
      beginning: "Caches assets, but app fails offline."
      progressing: "Loads offline on main path, minor missing assets."
      proficient: "Caches app files and data so the app loads cleanly offline."
    - weight: 10
      description: "Live web service data"
      preemerging: "Hardcoded or missing data."
      beginning: "Fetches without rendering returned data."
      progressing: "Renders live data on normal responses, mishandles empty/errors."
      proficient: "Fetches live data at runtime, renders dynamically, and handles empty/error responses."
    - weight: 8
      description: "Card-style layout"
      preemerging: "No card layout."
      beginning: "Raw text or inconsistent blocks."
      progressing: "Cards render with minor layout slips."
      proficient: "Each item renders in a consistent, readable card."
    - weight: 8
      description: "Interactive cards"
      preemerging: "Static cards with no links or actions."
      beginning: "Only some cards link or interact."
      progressing: "Every card links/interacts, minor edge-case errors."
      proficient: "Every card links out or provides working front-end interaction cleanly."
    - weight: 8
      description: "Screencast: demonstration"
      preemerging: "Missing or broken link."
      beginning: "Partial demo or no narration."
      progressing: "Narrated demo, skips offline test or codebase."
      proficient: "Demonstrates online + offline PWA on realistic input and tours the codebase."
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
      progressing: "Covers topic and caching, missing exact serve/test commands or reflection."
      proficient: "README has name, topic, backend, caching strategy, exact serve/offline-test commands, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or broken link."
      proficient: "On main in GitHub Classroom repo: page, service worker, manifest (if used), scripts, styles, README (working screencast link)."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, saved caches, or secrets committed."
      beginning: "Several unneeded files or large libraries committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, saved caches, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout (service worker at root, scripts/styles in folders) and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - pwa

---

## What to Do

1. **Pick a topic and backend:** Choose any listing topic (using a backend service you built earlier this term works great). Fetch items dynamically at runtime rather than hardcoding them.
2. **Build interactive cards:** Display each item in a consistent card layout with a working link or front-end interaction.
3. **Add a `serviceWorker` cache:** Intercept `fetch` calls and cache your app assets and data so the page still loads when you disable the network in DevTools.
4. **Record a screencast:** Make a [Screencast](https://screencast-o-matic.com/) (or equivalent) showing the PWA online and offline and touring your codebase. In-class demos are optional.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): HTML page, service worker, manifest (if used), scripts, styles, and `README.md` (name, topic, backend service, caching strategy, exact serve/offline-test commands, screencast link, and first-draft reflection). Exclude `node_modules`, saved caches, IDE/OS files, and secrets via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] App fetches live data and renders consistent, interactive cards
- [ ] Service worker registers cleanly, intercepts fetches, and loads the app offline
- [ ] No `node_modules`, saved caches, or secrets committed; screencast opens without login
- [ ] `README.md` has name, serve/offline-test commands, and first-draft reflection
