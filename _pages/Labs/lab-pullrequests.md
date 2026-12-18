---
layout: assignment
permalink: /Labs/PullRequests
title: "Web and Mobile Development: Pull Requests"


info:
  coursenum: CS471
  purpose: "To practice the GitHub pull request workflow with a partner by opening, reviewing, and merging code changes in both directions."
  githubclassroom:
    clonelink: https://classroom.github.com/a/dQ0D_V7_
  points: 100
  goals:
    - To use pull requests to contribute to open source projects on GitHub
  rubric:
    - weight: 10
      description: "GitHub repository created"
      preemerging: "No repository created."
      beginning: "Empty repository."
      progressing: "Has starter code, minor setup gaps."
      proficient: "GitHub repo created with working starter code for a collaborator."
    - weight: 8
      description: "Shared with partner"
      preemerging: "Not shared."
      beginning: "Partner named without access/fork setup."
      progressing: "Partner has access, minor permission slip."
      proficient: "Shared so partner can fork/branch and open a PR."
    - weight: 12
      description: "Code changed on branch/fork"
      preemerging: "No code changes."
      beginning: "Pushed directly to main."
      progressing: "Committed on branch/fork with vague messages."
      proficient: "Meaningful change committed on branch/fork with clear messages."
    - weight: 14
      description: "Pull request opened"
      preemerging: "No PR."
      beginning: "Missing title or description."
      progressing: "Title/description without explaining why."
      proficient: "Clear title and description explaining what changed and why."
    - weight: 10
      description: "Owner reviews and merges PR"
      preemerging: "Never reviewed or merged."
      beginning: "Merged without review comments."
      progressing: "Reviewed and merged with minimal feedback."
      proficient: "Owner reviews thoughtfully and merges cleanly into main."
    - weight: 14
      description: "Roles reversed with partner"
      preemerging: "One direction only."
      beginning: "Partner repo created, no PR opened."
      progressing: "Second PR opened, not merged."
      proficient: "Partner creates repo; you open a PR and it is reviewed and merged."
    - weight: 6
      description: "Both PR links documented"
      preemerging: "No links."
      beginning: "One link or broken link."
      progressing: "Both links without opened/reviewed labels."
      proficient: "Both working PR links in README, labeled opened vs. reviewed."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the 10-day lock (or last class)."
      beginning: "Two or more days late, before lock."
      progressing: "Up to one day late."
      proficient: "Submitted on main by 11:59 PM Eastern on the due date."
    - weight: 6
      description: "Documented"
      preemerging: "No README."
      beginning: "Template or one-line README."
      progressing: "Links repos/PRs without summarizing changes."
      proficient: "README has name, partner, both repo/PR links, and summary of each change."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or README missing."
      beginning: "Wrong repo, side branch, or missing links."
      progressing: "On main in GitHub Classroom, one missing summary."
      proficient: "On main in GitHub Classroom repo: README with working links to both repos and PRs."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout and consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear file or branch names."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - foss

---

## What to Do

Practice the GitHub [pull request](https://yangsu.github.io/pull-request-tutorial/) workflow with a partner in both directions:

1. Create a GitHub repo with starter code and share it with your partner.
2. On a branch or fork of your partner's repo, make a meaningful code change, commit clearly, and open a PR explaining what changed and why.
3. Review and merge your partner's PR into `main` on your repo, and have your partner review and merge yours.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): `README.md` with your name, your partner's name, labeled links to **both repos** and **both PRs** (opened vs. reviewed), and a brief summary of each change.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] Both PRs reviewed and merged into `main` (one opened, one reviewed)
- [ ] `README.md` has name, partner, labeled working links to both repos and PRs, and summaries
