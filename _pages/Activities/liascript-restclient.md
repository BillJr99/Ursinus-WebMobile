<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-restclient.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# RESTful Service Clients and OAuth Login

Many real-world APIs require user authentication before returning personal data. Rather than asking users for their GitHub password, OAuth lets your Node.js service receive a scoped access token through a redirect callback.

**By the end of today you can:**

- Call a RESTful endpoint from a Node.js client
- Walk through a GitHub OAuth login flow using an Express callback route
- Explain how to bind an OAuth token to an account in your own service safely

<details><summary>Speaker notes</summary>

This activity bridges our unauthenticated weather client and the OAuth Receiver lab. Have students trace the redirect callback carefully before they build their own OAuth receiver.

</details>

## Model 1: GitHub OAuth Login in Node.js

Read the walkthrough in [GitHub OAuth Login with Node.js](http://thecodebarbarian.com/github-oauth-login-with-node-js.html) and compare it with our Node.js client structure below:

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FWeatherClientExample.zip&title=WeatherClientExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Following the tutorial, write a small Node.js + Express app that supports GitHub OAuth login and captures the callback at `/oauth-callback` (set your app URL plus `/oauth-callback` as the callback URL on your GitHub OAuth App settings page, and load the app URL in a normal browser tab). Keep your Client Secret in an environment variable.

**Discuss:**

1. How could we use this token in place of a local username and password in our own web services?
2. How can we associate a user with a token so that future tokens for the same person map to the same user account - and so that not just any valid GitHub user can masquerade as another user on our service?

<details><summary>Speaker notes</summary>

Focus discussion on question 2: a raw access token rotates every login, so it is not a permanent user ID. Instead, once you exchange the code for an access token, call GitHub's /user endpoint to read a stable provider user ID (such as id or login), map that stable ID to your own user record, and verify the token server-side rather than trusting a client-supplied username.

</details>
