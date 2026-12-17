---
layout: assignment
permalink: /Labs/OAuth
title: "Web and Mobile Development: OAuth Receiver"


info:
  coursenum: CS471
  purpose: "To implement a 3-legged OAuth callback receiver in Node.js and Express, exchange the authorization code for an access token, and fetch authenticated user data."
  githubclassroom:
    clonelink: https://classroom.github.com/a/epgvwhOa
  points: 100
  goals:
    - To implement the OAuth protocol with a node.js receiver
  rubric:
    - weight: 12
      description: "Part 1: user is sent to the GitHub authorize URL"
      preemerging: "Missing, or never redirects to the provider."
      beginning: "Redirects, but omits client_id, redirect_uri, or a random state value."
      progressing: "Redirects to the provider's authorize URL with client_id, redirect_uri, and random state, with minor edge-case issues."
      proficient: "Redirects to the provider's authorize page with client_id, redirect_uri, and a fresh random state value, handling errors cleanly."
    - weight: 10
      description: "Part 2: /oauth/redirect captures the code"
      preemerging: "Missing, or no /oauth/redirect route exists."
      beginning: "Route exists, but does not read the code query parameter."
      progressing: "Express handler at /oauth/redirect reads code on normal callbacks, but crashes if code is missing."
      proficient: "Express handler at /oauth/redirect reads the code query parameter and handles missing or denied callbacks cleanly."
    - weight: 8
      description: "Part 2: state is checked"
      preemerging: "State is never checked."
      beginning: "Reads state, but does not compare it to the original value."
      progressing: "Checks state against the original value, but fails to refuse mismatches cleanly."
      proficient: "Verifies returned state matches the original random value and refuses any mismatch with an error response."
    - weight: 14
      description: "Part 2: code exchanged for an access token"
      preemerging: "Missing, or never calls the access_token endpoint."
      beginning: "Sends a request, but uses wrong method, missing Accept header, or fails to parse access_token."
      progressing: "POSTs code to the access_token URL with accept: application/json and parses access_token on normal responses, but mishandles errors."
      proficient: "POSTs code with accept: application/json, reads access_token cleanly, and handles provider errors without crashing."
    - weight: 8
      description: "Token stored and tied to a user ID"
      preemerging: "Token is only printed or discarded."
      beginning: "Token is kept in a single variable, not tied to a user."
      progressing: "Token is stored against a user ID, without encryption or an expiry re-auth path."
      proficient: "Token is stored against a user ID (encrypted if possible), and a missing or expired token restarts OAuth cleanly."
    - weight: 12
      description: "Part 3: GitHub user information fetched"
      preemerging: "Missing, or never calls api.github.com/user."
      beginning: "Calls the endpoint without the Authorization header or fails to display user info."
      progressing: "Sends GET to api.github.com/user with Authorization: token header and shows user info, but mishandles errors."
      proficient: "Sends GET to api.github.com/user with Authorization: token header, displays account info cleanly, and handles errors."
    - weight: 6
      description: "Secrets handled safely"
      preemerging: "Client secret or access token is committed or printed in the README."
      beginning: "Client secret is hardcoded in code."
      progressing: "Client secret is read from environment variables, but a token or secret appears in logs."
      proficient: "Client ID and secret come from environment variables or a secrets store, with no secret or token in code, logs, or README."
    - weight: 4
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions or modules with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions or modules with no duplicated blocks and consistent formatting throughout."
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
      preemerging: "No README and no comments."
      beginning: "Template or one-line README, with missing or unhelpful comments."
      progressing: "README covers OAuth steps, provider, and env var names, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, covers the OAuth steps, provider, env var setup (no secrets), and exact install/run commands; comments explain non-trivial code."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Express code, package.json, README.md, and a screenshot or output showing the returned user info are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules or a .env file with secrets)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, .env files, client secrets, or tokens."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, documentation, and supporting files in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - oauth

---

## What to Do

In this lab, you build a 3-legged OAuth receiver in Node.js and Express \[[^1]\]. The steps below use [GitHub](https://docs.github.com/en/rest), though you may use any OAuth provider that supports 3-legged OAuth with a callback URL.

### Part 1: Register Your App and Redirect to Login

1. Create an OAuth app on the [GitHub Developer page](https://docs.github.com/en/developers/apps/creating-an-oauth-app) to get a **Client ID** and **Client Secret**. Store both in environment variables (`process.env`), never in committed files.
2. Redirect the user to the provider's authorize URL with a fresh random `state` string:
   `https://github.com/login/oauth/authorize?client_id=<CLIENT ID>&redirect_uri=http://<YOUR PROJECT URL>/oauth/redirect&state=<RANDOM STRING>`

### Part 2: Handle the `/oauth/redirect` Callback

1. Build an Express route at `/oauth/redirect` to receive the provider's callback.
2. Read the `code` and `state` query parameters. Verify that `state` matches the random value you generated in Part 1; reject the request if it does not match.
3. Exchange `code` for an access token by sending a `POST` request to:
   `https://github.com/login/oauth/access_token?client_id=<CLIENT ID>&client_secret=<CLIENT SECRET>&code=<CODE>`
   with header `accept: application/json`, and read `access_token` from the JSON response.
4. Associate the `access_token` with a user ID in a data store (encrypted if possible). If a user has no token or their token expires, trigger the OAuth flow again automatically.

### Part 3: Fetch Authenticated User Info

Send a `GET` request to `https://api.github.com/user` with header `Authorization: token <ACCESS TOKEN>` and display the returned account information. In a real app, this verified identity lets you authenticate users without storing their passwords.

[^1]: [https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/](https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/)

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Express receiver code.
2. `package.json`.
3. A screenshot or output showing the authenticated user information returned (with any token redacted).
4. `README.md` with your name at the top, which provider you used, how to set your Client ID and Client Secret via environment variables, and exact install and run commands.

Never commit your Client ID, Client Secret, access tokens, `.env` files, or `node_modules`. Add a `.gitignore` so they stay out of the repo.

## How It Is Graded

The rubric below checks the authorize redirect, `/oauth/redirect` code capture, `state` verification, token exchange, user-tied token storage, fetching user info, secret hygiene, and clean submission on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Your app redirects with `client_id`, `redirect_uri`, and a random `state`.
- [ ] `/oauth/redirect` rejects a mismatched `state` and exchanges `code` for `access_token`.
- [ ] The token is tied to a user ID, and missing/expired tokens restart OAuth.
- [ ] `GET https://api.github.com/user` succeeds with `Authorization: token <ACCESS TOKEN>`.
- [ ] No Client Secret, access token, `.env`, or `node_modules` appears in the repo or logs.
- [ ] `README.md` includes your name, env var setup, and exact install/run commands.
