---
layout: assignment
permalink: /Assignments/PWA
title: "CS471: Web and Mobile Development - PWA"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/P7BL-rBc
  points: 100
  goals:
    - To implement a Progressive Web App (PWA)
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Topic and plan"
        one: "No topic or plan yet"
        two: "A topic, but no plan for the service worker, the cache or the cards"
        three: "A topic, the backend service, and a plan for the worker, the cache and the cards"
      - description: "Working start"
        one: "Little or no code runs yet"
        two: "A page loads, or a service worker is registered, but nothing is cached"
        three: "A page loads, a service worker is registered, and data from the service is shown"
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
        three: "The page, the service worker and a README, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 4
      description: "Topic chosen and described"
      preemerging: "No topic is stated"
      beginning: "A topic is stated, but the README does not say what the app lists"
      progressing: "The README says what the app lists, but not which backend service it uses"
      proficient: "The README says what the app lists and which backend service it uses (ideally one you built earlier)"
    - weight: 10
      description: "Service worker intercepts fetch calls"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a service worker is registered and every fetch the page makes passes through it does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a service worker is registered and every fetch the page makes passes through it; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a service worker is registered and every fetch the page makes passes through it; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Cache is provided"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the service worker caches the app files and data, and the app still loads with the network turned off does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the service worker caches the app files and data, and the app still loads with the network turned off; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the service worker caches the app files and data, and the app still loads with the network turned off; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Web service supplies the data dynamically"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the app calls a web service when it runs and shows what comes back, rather than data typed into the page does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the app calls a web service when it runs and shows what comes back, rather than data typed into the page; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the app calls a web service when it runs and shows what comes back, rather than data typed into the page; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Data is presented as cards"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each item from the service appears as its own card with consistent layout does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each item from the service appears as its own card with consistent layout; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each item from the service appears as its own card with consistent layout; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Each card links or interacts"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each card links to something or opens a working front-end for that item does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each card links to something or opens a working front-end for that item; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each card links to something or opens a working front-end for that item; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open"
      beginning: "A screencast opens, but it shows only part of the program, or it has no narration"
      progressing: "The screencast shows the program running on realistic input with narration, but skips one feature or does not say how to use it"
      proficient: "The screencast shows the program running on realistic input, narrates every feature, and explains to a new developer how to use it"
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
      progressing: "The README covers the topic, the backend service the app calls, how the service worker caches, and how to serve and test it, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the topic, the backend service the app calls, how the service worker caches, and how to serve and test it, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the page, the service worker, the manifest if you used one, the scripts, styles, the README and the screencast link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including downloaded copies of large libraries or a saved cache)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies (for example the service worker at the site root, with scripts and styles in their own folders)"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout (for example the service worker at the site root, with scripts and styles in their own folders)"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide anywhere"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or the names the assignment asks for are not used"
      progressing: "Names are mostly descriptive and consistent; one or two do not match the assignment or style guide"
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example sw.js or service-worker.js for the worker, and a cache name that includes a version); commit messages say what changed"
tags:
  - pwa
  
---

In this assignment, you will create a Progressive Web App (PWA) using the model discussed in class.

## Part 1: PWA
You may choose the topic of your PWA listing, but I suggest developing a client that utilizes a backend service that you've already created.  The requirements are that the PWA must:

- Intercept its fetch calls with a `serviceWorker` and provide a cache
- Call a web service to dynamically obtain data
- Present that data using a card-style PWA
- Link to something or provide a functional front-end to facilitate interaction with each card

## Part 2: Presentation

Make a [Screencast](https://screencast-o-matic.com/) in which you demonstrate your program, and also review your codebase.  Imagine you are explaining how to use these API's to a new web service developer.  Give them a thorough tour!  I hope to solicit volunteers to demo their programs to the class!

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your page, your service worker, your manifest if you used one, and your scripts and styles.
2. The link to your screencast, in your `README.md`.
3. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the assignment asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
