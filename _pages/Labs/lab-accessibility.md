---
layout: assignment
permalink: /Labs/Accessibility
title: "Web and Mobile Development: Web Accessibility"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/SwDpHYq1
  points: 100
  goals:
    - To invoke a RESTful web service using node.js
  rubric:
    - weight: 8
      description: "A page from an earlier lab or assignment is chosen"
      preemerging: "No page is chosen"
      beginning: "A page is named, but it has no content to evaluate"
      progressing: "A page is named and evaluated, but the README does not say where it came from"
      proficient: "The page and the earlier lab or assignment it came from are named in the report"
    - weight: 10
      description: "The page is evaluated with WAVE"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the WAVE tool or extension is run on the page and its results are recorded in the report does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the WAVE tool or extension is run on the page and its results are recorded in the report; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the WAVE tool or extension is run on the page and its results are recorded in the report; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Report lists the deficiencies found"
      preemerging: "No report"
      beginning: "The report mentions problems in general terms"
      progressing: "The report lists the deficiencies, but not how many or where"
      proficient: "The report lists each deficiency (for example errors, contrast errors and alerts) with counts and where it occurs"
    - weight: 14
      description: "Deficiencies are fixed"
      preemerging: "None of the deficiencies are fixed"
      beginning: "Some are fixed, but others that are easy to fix remain"
      progressing: "Most are fixed, with one or two remaining and not explained"
      proficient: "All are fixed, and any left are explained in the report"
    - weight: 8
      description: "Before and after versions are shown"
      preemerging: "Only one version is submitted"
      beginning: "Both versions are submitted, but they are not labeled"
      progressing: "Both versions are labeled, but the report does not re-run WAVE on the after version"
      proficient: "Both versions are labeled, and the report shows WAVE results for each so the improvement can be seen"
    - weight: 10
      description: "Discussion: most common deficiencies and how to avoid them"
      preemerging: "No discussion"
      beginning: "The discussion names a type of deficiency without how to avoid it"
      progressing: "The discussion names the most common types and one way to avoid them"
      proficient: "The discussion names the most common types, why they happen, and a concrete way to avoid each"
    - weight: 10
      description: "Discussion: easier for all audiences"
      preemerging: "No discussion"
      beginning: "A general sentence is given"
      progressing: "One audience and how the improvements help it are described"
      proficient: "Several audiences (for example screen reader or low vision users) and how each of your fixes helps them are described"
    - weight: 4
      description: "Submitted on time"
      preemerging: "Not submitted, or submitted after the deliverable closed (10 days after the due date, and never during finals week)"
      beginning: "Submitted 6 to 10 days after the due date, so 60% to 100% of the late penalty applies"
      progressing: "Submitted 1 to 5 days after the due date, with the 10% per day late penalty applied"
      proficient: "Submitted by the due date, with the final commit and the submission both timestamped on or before it"
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in the required place, or the repository or link cannot be opened by the grader"
      beginning: "Submitted, but with a logistics error such as the wrong repository, work left on a side branch, or a broken link in the README"
      progressing: "Submitted correctly in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers the page chosen, the WAVE findings, the fixes and the two discussions, written in the README or a report file, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the page chosen, the WAVE findings, the fixes and the two discussions, written in the README or a report file, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the before version, the after version and the report"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords"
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
  - accessibility
  
---

In this lab, you will identify one of your webpages from any lab or assignment, and evaluate it using the [WAVE Accessibility Evaluation Tool](https://wave.webaim.org/) or [WAVE plugin extension](https://wave.webaim.org/extension/).

Write up a report of the deficiencies that you identify, and fix them.  Submit your "before" and "after" versions.  In your report, discuss the types of deficiencies that were most commonly identified and how you can avoid these.  In what ways will your content be easier to consume by all audiences thanks to the improvements that you've made?

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. The "before" version of your page.
2. The "after" version of your page.
3. Your report on the deficiencies, the fixes, and the two discussion questions, either in your `README.md` or in a separate report file.
4. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
