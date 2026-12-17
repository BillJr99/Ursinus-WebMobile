---
layout: assignment
permalink: /Labs/Accessibility
title: "Web and Mobile Development: Web Accessibility"


info:
  coursenum: CS471
  purpose: "To audit one of your earlier web pages with the WAVE accessibility tool, fix the deficiencies it surfaces, and explain how those changes make your site easier for all audiences."
  githubclassroom:
    clonelink: https://classroom.github.com/a/SwDpHYq1
  points: 100
  goals:
    - To evaluate a web page for accessibility using WAVE and fix the deficiencies found
  rubric:
    - weight: 8
      description: "A page from an earlier lab or assignment is chosen"
      preemerging: "No page is chosen."
      beginning: "Names a page, but it has no meaningful content to evaluate."
      progressing: "Evaluates a page, without stating which earlier lab or assignment it came from."
      proficient: "Names both the page and the earlier lab or assignment it came from in the report."
    - weight: 10
      description: "The page is evaluated with WAVE"
      preemerging: "WAVE is not run."
      beginning: "Mentions WAVE without recording its findings."
      progressing: "Runs WAVE on the before version and records findings, but omits the after re-check."
      proficient: "Runs the WAVE tool or extension on both the before and after versions and records both results in the report."
    - weight: 14
      description: "Report lists the deficiencies found"
      preemerging: "No report."
      beginning: "Mentions problems only in general terms."
      progressing: "Lists deficiencies, without counts or locations."
      proficient: "Lists every deficiency (errors, contrast errors, and alerts) with counts and where each occurs."
    - weight: 14
      description: "Deficiencies are fixed"
      preemerging: "No deficiencies are fixed."
      beginning: "Fixes a few issues, leaving easily fixable errors behind."
      progressing: "Fixes most issues, leaving one or two unexplained."
      proficient: "Fixes all deficiencies, or explains clearly in the report why any remaining alert cannot be changed."
    - weight: 8
      description: "Before and after versions are shown"
      preemerging: "Only one version is submitted."
      beginning: "Both versions are submitted, but unlabeled."
      progressing: "Both versions are labeled, without WAVE results for the after version."
      proficient: "Both before and after versions are clearly labeled, with WAVE results shown for each."
    - weight: 10
      description: "Discussion: most common deficiencies and how to avoid them"
      preemerging: "No discussion."
      beginning: "Names a deficiency type without saying how to avoid it."
      progressing: "Names the most common types and one general way to avoid them."
      proficient: "Names the most common deficiency types, why they happen, and a concrete way to avoid each during development."
    - weight: 10
      description: "Discussion: easier for all audiences"
      preemerging: "No discussion."
      beginning: "One general sentence."
      progressing: "Describes one audience and how your fixes help."
      proficient: "Describes several audiences (such as screen-reader, low-vision, or keyboard-only users) and how your fixes help each."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the lab locks (10 days after the due date, or the last day of class)."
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
      preemerging: "No README and no report."
      beginning: "Template or one-line README, with missing details."
      progressing: "Report covers the chosen page, WAVE findings, fixes, and discussions, but omits how to open the before/after pages."
      proficient: "README has your name at the top, explains how to open both versions, and includes (or links to) your full report."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Before version, after version, and report (in README.md or a separate report file) are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but before and after files are mixed together."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout (for example, `before/` and `after/` folders) with consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - accessibility

---

## What to Do

1. Pick one web page you built for an earlier lab or assignment and save an unchanged copy as your **before** version.
2. Audit that page using the [WAVE Accessibility Evaluation Tool](https://wave.webaim.org/) or the [WAVE browser extension](https://wave.webaim.org/extension/). Record every deficiency WAVE reports (errors, contrast errors, and alerts), with counts and where each occurs.
3. Fix the deficiencies in your **after** version, then re-run WAVE on the after version to confirm the improvements.
4. Write a short report (in `README.md` or a separate report file) that:
   - Names the page and earlier lab or assignment it came from, and shows your before and after WAVE results.
   - Lists the deficiencies found, what you fixed, and why any remaining alert could not be changed.
   - Discusses **which types of deficiencies appeared most often and how to avoid them** while building pages.
   - Answers: **In what ways will your content be easier to consume by all audiences thanks to the improvements you made?**

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your clearly labeled **before** version of the page.
2. Your clearly labeled **after** version of the page.
3. Your accessibility report (in `README.md` or a linked report file) covering the WAVE results, fixes, and both discussion questions.
4. `README.md` with your name at the top and instructions for opening both versions.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and secrets out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks your before/after WAVE audits, deficiency listing and fixes, both discussion questions, and clean submission on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Both `before` and `after` versions are committed and clearly labeled.
- [ ] WAVE results (counts and locations) appear for both before and after versions.
- [ ] All fixable deficiencies are resolved, and any remaining alert is explained.
- [ ] Both discussion questions (common deficiencies + how to avoid them; how fixes help multiple audiences) are answered thoughtfully.
- [ ] `README.md` has your name and explains how to open both versions.
