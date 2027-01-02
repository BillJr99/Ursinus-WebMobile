<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-restfulcall.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# RESTful Calls: URLs, Verbs, and JSON

Every web API exposes resources at URLs and operates on them with standard HTTP verbs. In this activity, we read a real URL as a RESTful resource and trace how a client parses a JSON response.

**By the end of today you can:**

- Explain how Representational State Transfer (REST) maps onto HTTP web calls
- Map CRUD operations (Create, Read, Update, Delete) to HTTP verbs
- Locate arrays and fields inside a JSON response

<details><summary>Speaker notes</summary>

Before we write our own services, we read how existing ones are shaped. We start from a single public URL and a weather client example, and work out how nouns, HTTP verbs, and JSON fit together.

</details>

## Model 1: RESTful Resources

Look closely at this URL:

[https://twitter.com/NSF/status/1299367852374450185](https://twitter.com/NSF/status/1299367852374450185)

A RESTful URL names a **resource** (a noun) rather than an action (a verb). The HTTP method carries the action.

**Discuss:**

1. What part of the URL represents the tweet ID?
2. How do we know which user made that tweet?
3. What CRUD verb do you think is executed on this URL (Create, Read, Update, Delete)?
4. What HTTP verb do you think is executed (GET, POST, PUT, DELETE)?
5. What is the noun in this transaction?
6. What changes in the URL if we want to get a different tweet from the same user?

**Do:** Jot down your team's answers to all six questions before we compare across groups.

<details><summary>Speaker notes</summary>

Give teams three to four minutes to dissect the URL. Ask what a browser address bar always does when you press Enter. Follow-up: what would you change in the URL to read a different user's tweet?

</details>

## Model 2: RESTful Exchanges

![A RESTful Exchange Diagram](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/images/restfulexchange.png)

A client sends an HTTP request to a service endpoint, receives a JSON payload, and extracts the fields it needs.

<iframe title="WeatherClientExample" src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FWeatherClientExample.zip&title=WeatherClientExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** Look at the sunrise and sunset fields in the response. Why do APIs often send timestamps as Unix epoch seconds (seconds since January 1, 1970) instead of formatted strings like `"6:42 AM"`?

**Do:** Modify the weather client program to compute and print the length of daylight (between sunrise and sunset) in hours, minutes, and seconds.

<details><summary>Speaker notes</summary>

Ask teams to sketch the arithmetic they need before they write code. Follow-up: what units do the two timestamps use?

</details>
