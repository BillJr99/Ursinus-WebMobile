---
layout: assignment
permalink: /Assignments/ServiceClient
title: "CS471: Web and Mobile Development - Service Clients"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/Zg7pvINg
  points: 100
  goals:
    - To implement a web service client in node.js
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Services chosen and plan"
        one: "No services chosen and no plan"
        two: "Services chosen, or a plan, but not how the first result feeds the second"
        three: "Two services named, with a plan showing which value from the first becomes the input to the second"
      - description: "First call working"
        one: "No call works yet"
        two: "A request is sent but the response is not parsed"
        three: "The first service is called and its response is parsed and shown"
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
        three: "The source code and a README, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 6
      description: "Two REST endpoints chosen and reported"
      preemerging: "Fewer than two service endpoints are used"
      beginning: "Two endpoints are used, but the README does not name them"
      progressing: "Both endpoints are named in the README, but not why they were chosen or that the instructor was told"
      proficient: "Both endpoints are named in the README with the reason for choosing them, and the second call depends on the first"
    - weight: 10
      description: "Connect to the first service, download and parse the result"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program calls the first endpoint, checks the status and parses the response body into data it can use does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program calls the first endpoint, checks the status and parses the response body into data it can use; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program calls the first endpoint, checks the status and parses the response body into data it can use; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Use the first result as the input to the second request"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a value taken from the first response is placed in the request to the second endpoint does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a value taken from the first response is placed in the request to the second endpoint; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a value taken from the first response is placed in the request to the second endpoint; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Process the second result and present it"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program parses the second response and shows a clear, labeled result to the user does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program parses the second response and shows a clear, labeled result to the user; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program parses the second response and shows a clear, labeled result to the user; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "Errors and keys handled"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a failed request, an empty result or a missing field produces a clear message, and any API key is read from the environment and not typed into the code does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a failed request, an empty result or a missing field produces a clear message, and any API key is read from the environment and not typed into the code; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a failed request, an empty result or a missing field produces a clear message, and any API key is read from the environment and not typed into the code; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "README: intended audience"
      preemerging: "No audience paragraph"
      beginning: "An audience is named in a sentence but not how the program helps them"
      progressing: "A paragraph names who can use the program and one way it helps"
      proficient: "A paragraph names who can use the program and how it improves their workflow, life or community, with an example"
    - weight: 6
      description: "Screencast: demonstration"
      preemerging: "No screencast link, or the link does not open"
      beginning: "A screencast opens, but it shows only part of the program, or it has no narration"
      progressing: "The screencast shows the program running on realistic input with narration, but skips one feature or does not say how to use it"
      proficient: "The screencast shows the program running on realistic input, narrates every feature, and explains to a new developer how to use it"
    - weight: 6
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
      progressing: "The README covers what the program does, which two services it uses, the intended audience and how to set any API key, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers what the program does, which two services it uses, the intended audience and how to set any API key, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the source code, package.json, the README with the audience paragraph, and the screencast link"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including saved API responses or a file holding your API key)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or names the assignment specifies are not used"
      progressing: "Uses the names the assignment specifies, and a mostly consistent convention elsewhere; one or two names are unclear or inconsistent"
      proficient: "Uses every name the assignment specifies; everything else follows a reasonable convention of your choosing, applied consistently, with names that say what each file, function and variable is for; no particular convention is required"
tags:
  - restclient
  
---

In this assignment, you will choose two REST service endpoints and integrate them together.  You may select any two endpoints you want.  

## Part 1: Service Endpoint Integration

Here are some examples you can choose from (but you don't have to pick one of these!):

- [Google Calendar](https://developers.google.com/calendar/v3/reference)
- [Canvas](https://canvas.instructure.com/doc/api/)
- [Yahoo! Finance](https://rapidapi.com/apidojo/api/yahoo-finance1)
- [Pokemon](https://web.archive.org/web/20261120102042/https://pokeapi.co/docs/v2)
- [Nexmo SMS Text Messaging](https://developer.nexmo.com/api/sms)
- [International Space Station Location](https://wheretheiss.at/w/developer)
- [Spoonacular Recipes](https://spoonacular.com/food-api/docs)
- [Open Movie Database](http://www.omdbapi.com/)
- [Text to Speech](http://www.voicerss.org/api/)
- [SEPTA](http://www3.septa.org/api/)

Please advise the instructor of your choices before you begin (this is not intended to restrict you, but just to determine if you need any additional resources to complete the assignment based on the choices you make).  

Regardless of the services you choose, you should:

1. Connect to one service, download and parse the result
2. Use that result to form the input of a request to a second service endpoint, and then process that result accordingly

In your README, please include a paragraph description of your intended audience: who can use your program, and how does it improve their workflow, their life, and/or their community?

## Part 2: Presentation

Make a [Screencast](https://screencast-o-matic.com/) in which you demonstrate your program, and also review your codebase.  Imagine you are explaining how to use these API's to a new web service developer.  Give them a thorough tour!  I hope to solicit volunteers to demo their programs to the class!

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your source code.
2. `package.json`.
3. The paragraph about your intended audience, in your `README.md`.
4. The link to your screencast, in your `README.md`.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
