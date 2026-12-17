---
layout: assignment
permalink: /Labs/PullRequests
title: "Web and Mobile Development: Pull Requests"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/dQ0D_V7_
  points: 100
  goals:
    - To use pull requests to contribute to open source projects on GitHub
  rubric:
    - weight: 10
      description: "GitHub repository created"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: you created a GitHub repository for the lab with code in it does not happen, or happens incorrectly"
      progressing: "Met on the basic case: you created a GitHub repository for the lab with code in it; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: you created a GitHub repository for the lab with code in it; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Repository shared with your partner"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: your partner is added so they can fork or contribute does not happen, or happens incorrectly"
      progressing: "Met on the basic case: your partner is added so they can fork or contribute; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: your partner is added so they can fork or contribute; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Code changed in the repository"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a change to the code is made on a branch or fork and committed does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a change to the code is made on a branch or fork and committed; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a change to the code is made on a branch or fork and committed; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Pull request opened"
      preemerging: "No pull request"
      beginning: "A pull request is open, but it has no title or description"
      progressing: "A pull request has a title and a description, but it does not say why the change was made"
      proficient: "A pull request has a clear title and description, says what changed and why, and links to the commits"
    - weight: 10
      description: "Owner reviews and merges the pull request"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the repository owner reviews the pull request and merges it so the change is in the main branch does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the repository owner reviews the pull request and merges it so the change is in the main branch; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the repository owner reviews the pull request and merges it so the change is in the main branch; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Roles reversed with your partner"
      preemerging: "The process is done in one direction only"
      beginning: "The partner starts a repository, but no pull request follows"
      progressing: "The second pull request is opened but not merged"
      proficient: "The second repository is created by your partner, you open a pull request to it, and it is merged"
    - weight: 6
      description: "Links to both pull requests provided"
      preemerging: "No links"
      beginning: "One link is provided, or a link does not open"
      progressing: "Both links are provided, but the README does not say which is which"
      proficient: "Both pull request links are in the README, labeled as the one you opened and the one you reviewed, and both open"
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
      progressing: "The README covers both repositories, the pull request links, your partner's name and what each change did, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers both repositories, the pull request links, your partner's name and what each change did, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the README with links to both repositories and both pull requests"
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
  - foss
  
---

In this lab, you will create a GitHub repository, share it with a partner, and modify the code found within that repository.  Create a [pull request](https://yangsu.github.io/pull-request-tutorial/) to request that the repository owner evaluate those changes and merge them.  Repeat the process with your partner serving as the owner.

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Links to both repositories and both pull requests, in your `README.md`, along with your partner's name and a note on what each change did.
2. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
