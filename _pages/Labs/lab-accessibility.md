---
layout: assignment
permalink: /Labs/Accessibility
title: "Web and Mobile Development: Web Accessibility"


info:
  coursenum: CS471
  purpose: "To audit one of your web pages with WAVE, fix its accessibility deficiencies, and explain how those fixes help all audiences."
  githubclassroom:
    clonelink: https://classroom.github.com/a/SwDpHYq1
  points: 100
  goals:
    - To evaluate a web page for accessibility using WAVE and fix the deficiencies found
  rubric:
    - weight: 8
      description: "Earlier page chosen"
      preemerging: "No page chosen."
      beginning: "Page has no meaningful content."
      progressing: "Evaluated without naming which earlier lab/assignment."
      proficient: "Names both the page and its earlier lab/assignment in the report."
    - weight: 10
      description: "WAVE evaluation run"
      preemerging: "WAVE not run."
      beginning: "Mentions WAVE without results."
      progressing: "WAVE run on before version only."
      proficient: "WAVE run on both before and after versions with results recorded."
    - weight: 14
      description: "Deficiencies listed"
      preemerging: "No report."
      beginning: "General comments only."
      progressing: "Lists issues without counts or locations."
      proficient: "Lists every error, contrast error, and alert with counts and locations."
    - weight: 14
      description: "Deficiencies fixed"
      preemerging: "None fixed."
      beginning: "Leaves easily fixable errors."
      progressing: "Fixes most, leaves 1-2 unexplained."
      proficient: "Fixes all deficiencies (or explains why any remaining alert cannot change)."
    - weight: 8
      description: "Before and after versions shown"
      preemerging: "Only one version submitted."
      beginning: "Both submitted, unlabeled."
      progressing: "Labeled, missing after WAVE results."
      proficient: "Both clearly labeled with before and after WAVE results."
    - weight: 10
      description: "Discussion: common deficiencies and prevention"
      preemerging: "No discussion."
      beginning: "Names an issue without how to avoid it."
      progressing: "Names common types and one general tip."
      proficient: "Names common types, why they happen, and concrete ways to avoid each."
    - weight: 10
      description: "Discussion: easier for all audiences"
      preemerging: "No discussion."
      beginning: "One general sentence."
      progressing: "Describes one audience."
      proficient: "Describes multiple audiences (screen-reader, low-vision, keyboard) and how fixes help."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the 10-day lock (or last class)."
      beginning: "Two or more days late, before lock."
      progressing: "Up to one day late."
      proficient: "Submitted on main by 11:59 PM Eastern on the due date."
    - weight: 6
      description: "Documented"
      preemerging: "No README or report."
      beginning: "Template README; missing details."
      progressing: "Covers WAVE/fixes, omits how to open before/after pages."
      proficient: "README has name, how to open both versions, and full report (or link)."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: before page, after page, and report/README."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Before and after files mixed together."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical folders (e.g., before/ and after/) and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - accessibility

---

## What to Do

1. Save an unchanged **before** copy of one web page from an earlier lab or assignment.
2. Audit it with the [WAVE Tool](https://wave.webaim.org/) or [WAVE browser extension](https://wave.webaim.org/extension/), recording all errors, contrast errors, and alerts (counts and locations).
3. Fix the deficiencies in your **after** version and re-run WAVE to confirm the improvements.
4. Write a short report (in `README.md` or a linked file) naming the page/source, showing before and after WAVE results and fixes, discussing **which deficiency types appeared most often and how to avoid them**, and answering: **In what ways will your content be easier to consume by all audiences thanks to the improvements you made?**

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): labeled **before** and **after** versions, your accessibility report, and `README.md` (name + how to open both versions). Exclude IDE/OS files via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] Before and after pages clearly labeled, with WAVE counts/locations for both
- [ ] All fixable deficiencies resolved; remaining alerts (if any) explained
- [ ] Report answers both discussion questions; `README.md` has name and open instructions
