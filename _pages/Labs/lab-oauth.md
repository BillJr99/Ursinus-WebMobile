---
layout: assignment
permalink: /Labs/OAuth
title: "Web and Mobile Development: OAuth Receiver"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/epgvwhOa
  points: 100
  goals:
    - To implement the OAuth protocol with a node.js receiver
  rubric:
    - weight: 12
      description: "Part 1: user is sent to the GitHub authorize URL"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the user is redirected to the provider's authorize page with client_id, redirect_uri and a random state value does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the user is redirected to the provider's authorize page with client_id, redirect_uri and a random state value; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the user is redirected to the provider's authorize page with client_id, redirect_uri and a random state value; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Part 2: /oauth/redirect captures the code"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: an express handler at /oauth/redirect reads the code query parameter does not happen, or happens incorrectly"
      progressing: "Met on the basic case: an express handler at /oauth/redirect reads the code query parameter; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: an express handler at /oauth/redirect reads the code query parameter; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Part 2: state is checked"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the state returned equals the one you sent, and a mismatch is refused does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the state returned equals the one you sent, and a mismatch is refused; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the state returned equals the one you sent, and a mismatch is refused; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Part 2: code exchanged for an access token"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the handler POSTs the code to the access_token URL with accept: application/json and reads access_token from the response does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the handler POSTs the code to the access_token URL with accept: application/json and reads access_token from the response; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the handler POSTs the code to the access_token URL with accept: application/json and reads access_token from the response; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Token stored and tied to a user ID"
      preemerging: "The token is only printed or lost"
      beginning: "The token is kept in a variable, but not tied to a user"
      progressing: "The token is kept against a user ID in a data store, but plain and without a plan for expiry"
      proficient: "The token is kept against a user ID in a data store (encrypted if possible), and a missing or expired token starts OAuth again"
    - weight: 12
      description: "Part 3: GitHub user information fetched"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a GET to api.github.com/user with the Authorization: token header returns and shows the account information does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a GET to api.github.com/user with the Authorization: token header returns and shows the account information; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a GET to api.github.com/user with the Authorization: token header returns and shows the account information; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Secrets handled safely"
      preemerging: "The client secret or an access token is committed or printed in the README"
      beginning: "The client secret is in the code, but not committed to a public place"
      progressing: "The client secret is read from the environment, but a token or secret appears in a log"
      proficient: "The client ID and secret are read from the environment or a secrets store, with no token or secret in the code, the logs or the README"
    - weight: 4
      description: "Code quality: structure and style guide"
      preemerging: "The code is one tangled block, or it departs sharply from the course style guide throughout"
      beginning: "The code runs, but long functions, repeated code or unclear structure make it hard to read, and the style guide is missed in several places"
      progressing: "The code is split into sensible functions or modules and mostly follows the style guide, with a few slips (for example a long function or inconsistent indentation)"
      proficient: "The code is split into short, single-purpose functions or modules, has no repeated blocks, and follows the style guide throughout"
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
      progressing: "The README covers the OAuth steps, which provider you used, how to set the client ID and secret, and how to run the receiver, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the OAuth steps, which provider you used, how to set the client ID and secret, and how to run the receiver, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the express code, package.json, the README, and a screenshot or output showing the user information returned"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (the client secret and any environment file that holds it are the most important to leave out)"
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
  - oauth
  
---

In this lab, you will connect to a service using OAuth and obtain a key \[[^1]\].  We will implement a proper online OAuth protocol, such that a node.js web service will receive the callback from the service provider to parse the token for the user.  We will use [Github](https://docs.github.com/en/rest) in this example, but you may substitute any service provider you choose (as long as it offers a 3-Legged OAuth option with a callback).

## Part 1: Allowing the User to Log In

Direct the user to the github page at `https://github.com/login/oauth/authorize?client_id=<CLIENT ID>&redirect_uri=http://<YOUR REPL.IT PROJECT URL>/oauth/redirect&state=<RANDOM STRING>`

You can generate a Client ID and Client Secret for your application at the [Github Developer page](https://docs.github.com/en/developers/apps/creating-an-oauth-app).

## Part 2: Intercepting the OAuth Callback Redirection

Deploy a repl.it project in node.js that uses `express` to capture a call to `/oauth/redirect` (which will be invoked automatically by OAuth redirection step above).

The HTTP request will contain a query parameter called `code` that you can extract.  You will also receive the `state` string that you originally passed - this should equal your original string.  In the handler for this endpoint, use the code to make a POST request to:

`https://github.com/login/oauth/access_token?client_id=<CLIENT ID>&client_secret=<CLIENT SECRET>&code=<CODE>`

with a header: `accept: application/json`.

The response to this request will contain a body parameter called `access_token`.  This is the user's access token to utilize the Github API on their behalf.

You can pass a user ID back to the user, to which you associate the corresponding `access_token` in a secure data store.  Ideally, this would be encrypted.  If the token should fail at some point due to expiration (or if a token doesn't exist for this user), you could automatically trigger the OAuth process again.

## Part 3: Accessing the Github User's Information

Perform a GET request to `https://api.github.com/user` with header: `Authorization: token <ACCESS TOKEN>` to test that the OAuth protocol you implemented successfully authenticated the user.  You could use this account information as the basis of your own app authentication, avoiding the need to store a password for the user.

[^1]: [https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/](https://www.sohamkamani.com/blog/javascript/2018-06-24-oauth-with-node-js/)

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your express code.
2. `package.json`.
3. A screenshot or output showing the user information that was returned.
4. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository. Never commit your Client ID or Client Secret; describe in the README how to set them.
