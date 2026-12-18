---
layout: assignment
permalink: /Labs/OAuth
title: "Web and Mobile Development: OAuth Receiver"


info:
  coursenum: CS471
  purpose: "To build a 3-legged OAuth callback receiver in Node.js and Express, exchange the code for a token, and fetch authenticated user data."
  githubclassroom:
    clonelink: https://classroom.github.com/a/epgvwhOa
  points: 100
  goals:
    - To implement the OAuth protocol with a node.js receiver
  rubric:
    - weight: 12
      description: "Part 1: redirect to authorize URL"
      preemerging: "Missing or never redirects."
      beginning: "Omits client_id, redirect_uri, or random state."
      progressing: "Redirects with all params, minor edge issues."
      proficient: "Redirects to authorize URL with client_id, redirect_uri, and fresh random state."
    - weight: 10
      description: "Part 2: /oauth/redirect reads code"
      preemerging: "No /oauth/redirect route."
      beginning: "Route ignores code query parameter."
      progressing: "Reads code on normal callback, crashes if missing."
      proficient: "Reads code cleanly and handles missing/denied callbacks."
    - weight: 8
      description: "Part 2: state verified"
      preemerging: "State never checked."
      beginning: "Reads state without comparing."
      progressing: "Checks state without cleanly refusing mismatch."
      proficient: "Verifies returned state matches original and rejects mismatches."
    - weight: 14
      description: "Part 2: code exchanged for access token"
      preemerging: "Never calls access_token endpoint."
      beginning: "Wrong method/header or fails to parse token."
      progressing: "POSTs with accept: application/json, mishandles errors."
      proficient: "POSTs code with accept: application/json, extracts access_token, handles errors."
    - weight: 8
      description: "Token stored per user ID"
      preemerging: "Token only printed or lost."
      beginning: "Single global variable, not per user."
      progressing: "Stored per user ID without expiry re-auth."
      proficient: "Stored per user ID (encrypted if possible); missing/expired token restarts OAuth."
    - weight: 12
      description: "Part 3: user info fetched"
      preemerging: "Never calls api.github.com/user."
      beginning: "Missing Authorization header or no output."
      progressing: "Fetches user info on success, mishandles errors."
      proficient: "GETs api.github.com/user with Authorization: token header and displays account info."
    - weight: 6
      description: "Secrets handled safely"
      preemerging: "Secret or token committed or in README."
      beginning: "Secret hardcoded in source."
      progressing: "Read from env vars, leaked in logs."
      proficient: "Client ID/secret from env vars only; no secrets or tokens in code, logs, or README."
    - weight: 4
      description: "Code quality and style"
      preemerging: "Tangled block ignoring formatting."
      beginning: "Long/repeated functions or inconsistent formatting."
      progressing: "Sensible functions with minor style slips."
      proficient: "Short, single-purpose functions, no duplication, consistent style."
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
      progressing: "Covers OAuth steps and env vars, omits exact commands."
      proficient: "README has name, provider, env-var setup (no secrets), and exact install/run commands; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: Express code, package.json, README, and redacted user-info screenshot/output."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, .env, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, .env, secrets, or tokens."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout and consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - oauth

---

## What to Do

Build a 3-legged OAuth receiver in Node.js and Express \[[^1]\] using [GitHub](https://docs.github.com/en/rest) (or any 3-legged OAuth provider with a callback).

1. **Authorize:** Create an OAuth app on the [GitHub Developer page](https://docs.github.com/en/developers/apps/creating-an-oauth-app) and load your Client ID and Client Secret from `process.env`. Redirect users with a random `state` to:
   `https://github.com/login/oauth/authorize?client_id=<CLIENT ID>&redirect_uri=http://<YOUR URL>/oauth/redirect&state=<RANDOM STRING>`
2. **Callback and token exchange:** In Express at `/oauth/redirect`, read `code` and `state`, reject mismatched `state`, and `POST` to:
   `https://github.com/login/oauth/access_token?client_id=<CLIENT ID>&client_secret=<CLIENT SECRET>&code=<CODE>`
   with header `accept: application/json`. Store the returned `access_token` against a user ID (encrypted if possible), restarting OAuth if missing or expired.
3. **Fetch user info:** Send `GET https://api.github.com/user` with `Authorization: token <ACCESS TOKEN>` and display the account info.

[^1]: [https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/](https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/)

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): Express code, `package.json`, screenshot/output of returned user info (tokens redacted), and `README.md` (name, provider, env-var setup without secrets, exact install/run commands). Exclude `node_modules`, `.env`, secrets, and tokens via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] Authorize redirect sends `client_id`, `redirect_uri`, and random `state`; `/oauth/redirect` rejects bad `state`
- [ ] Token stored per user ID and used to fetch `api.github.com/user`
- [ ] No Client Secret, token, `.env`, or `node_modules` in repo or logs
- [ ] `README.md` has name, env-var setup, exact run commands, and redacted user-info output
