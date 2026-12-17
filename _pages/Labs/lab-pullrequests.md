---
layout: assignment
permalink: /Labs/PullRequests
title: "Web and Mobile Development: Pull Requests"


info:
  coursenum: CS471
  purpose: "To practice the open-source pull request workflow with a partner by opening, reviewing, and merging code changes in both directions on GitHub."
  githubclassroom:
    clonelink: https://classroom.github.com/a/dQ0D_V7_
  points: 100
  goals:
    - To use pull requests to contribute to open source projects on GitHub
  rubric:
    - weight: 10
      description: "GitHub repository created"
      preemerging: "No GitHub repository created."
      beginning: "Repository exists, but is empty."
      progressing: "Repository exists with code, with minor setup gaps."
      proficient: "GitHub repository is created with working starter code ready for a collaborator."
    - weight: 8
      description: "Repository shared with your partner"
      preemerging: "Repository is not shared."
      beginning: "Partner is named, without access or fork instructions."
      progressing: "Partner has access, with a minor permission or visibility issue."
      proficient: "Repository is shared with your partner so they can fork or branch and open a pull request."
    - weight: 12
      description: "Code changed in the repository"
      preemerging: "No code changes made."
      beginning: "Changes were pushed directly to main instead of a branch or fork."
      progressing: "Code change is committed on a branch or fork, with unclear commit messages."
      proficient: "Meaningful code change is committed cleanly on a branch or fork with clear commit messages."
    - weight: 14
      description: "Pull request opened"
      preemerging: "No pull request."
      beginning: "Pull request has no title or description."
      progressing: "Pull request has a title and description, without explaining why the change was made."
      proficient: "Pull request has a clear title and description explaining what changed and why, linked to the commits."
    - weight: 10
      description: "Owner reviews and merges the pull request"
      preemerging: "Pull request is never reviewed or merged."
      beginning: "Merged without review comments."
      progressing: "Reviewed and merged, with minimal feedback."
      proficient: "Repository owner reviews the pull request thoughtfully and merges it cleanly into main."
    - weight: 14
      description: "Roles reversed with your partner"
      preemerging: "Done in one direction only."
      beginning: "Partner creates a repository, with no pull request opened."
      progressing: "Second pull request is opened, but not merged."
      proficient: "Partner creates a second repository, you open a pull request to it, and it is reviewed and merged."
    - weight: 6
      description: "Links to both pull requests provided"
      preemerging: "No links in the README."
      beginning: "Only one link is provided, or a link does not open."
      progressing: "Both links are provided, without labeling which you opened and which you reviewed."
      proficient: "Both pull request links appear in README.md, clearly labeled as opened vs. reviewed, and both open."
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
      preemerging: "No README."
      beginning: "Template or one-line README."
      progressing: "README names your partner and links both repos and PRs, without explaining what each change did."
      proficient: "README has your name at the top, names your partner, links both repos and both PRs, and summarizes what each change did."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing."
      beginning: "Missing links to one repo or PR."
      progressing: "Missing a summary of one change."
      proficient: "README.md with links to both repositories and both pull requests is present and opens cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical layout with clean formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files or branches have unclear or inconsistent names."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - foss

---

## What to Do

Work with a partner to practice contributing through GitHub [pull requests](https://yangsu.github.io/pull-request-tutorial/) in both directions.

1. **Create and share a repository:** Create a GitHub repository with starter code and share it with your partner so they can fork or branch it.
2. **Modify and open a pull request:** On a branch or fork of your partner's repository, make a meaningful code change, commit it with a clear message, and open a pull request explaining what changed and why.
3. **Review and merge:** As repository owner, review your partner's pull request on your repository and merge it into `main`.
4. **Reverse roles:** Confirm both directions are complete - you opened and had one pull request merged into your partner's repo, and you reviewed and merged your partner's pull request into yours.

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. `README.md` with your name at the top, your partner's name, clearly labeled links to **both repositories** and **both pull requests** (the one you opened and the one you reviewed), and a short note on what each change did.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and secrets out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks creating and sharing the repository, branching and committing changes, opening a well-described pull request, reviewing and merging, reversing roles with your partner, and documenting both links on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Both pull requests are merged into `main` (one you opened, one you reviewed and merged).
- [ ] Both pull requests have clear titles and descriptions explaining what changed and why.
- [ ] `README.md` has your name, your partner's name, labeled links to both repos and both PRs, and a summary of each change.
- [ ] Both links open cleanly without requiring extra permissions.
