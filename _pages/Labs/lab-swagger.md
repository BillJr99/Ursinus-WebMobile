---
layout: assignment
permalink: /Labs/Swagger
title: "Web and Mobile Development: Swagger"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/OgaLKaBL
  points: 100
  goals:
    - To document web services in node.js using Swagger
  rubric:
    - weight: 12
      description: "Swagger UI served at /api/doc"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the project serves the Swagger UI at /api/doc with swagger-ui-express does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the project serves the Swagger UI at /api/doc with swagger-ui-express; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the project serves the Swagger UI at /api/doc with swagger-ui-express; bad input, empty results and error responses are handled without crashing"
    - weight: 16
      description: "Every endpoint is documented"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the swaggerDocument lists every path and verb of the chosen assignment or lab does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the swaggerDocument lists every path and verb of the chosen assignment or lab; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the swaggerDocument lists every path and verb of the chosen assignment or lab; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Data schemas documented"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the swaggerDocument defines the schema of each request and response body does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the swaggerDocument defines the schema of each request and response body; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the swaggerDocument defines the schema of each request and response body; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "Parameters, responses and status codes documented"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each endpoint lists its parameters, its response bodies and the status codes it returns does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each endpoint lists its parameters, its response bodies and the status codes it returns; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each endpoint lists its parameters, its response bodies and the status codes it returns; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Authentication documented where it exists"
      preemerging: "The service has authentication, but none is documented"
      beginning: "Authentication is mentioned in text only"
      progressing: "The authentication scheme is declared, but not applied to the endpoints that need it"
      proficient: "The authentication scheme (for example OAuth or a token) is declared and applied to each protected endpoint; if there is no authentication, the README says so"
    - weight: 8
      description: "CORS enabled so the endpoints can be tried"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the Try it out button on the Swagger page sends a request to the service and receives a response does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the Try it out button on the Swagger page sends a request to the service and receives a response; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the Try it out button on the Swagger page sends a request to the service and receives a response; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Screenshot of /api/doc"
      preemerging: "No screenshot"
      beginning: "A screenshot is included, but it is not of /api/doc"
      progressing: "A screenshot of /api/doc is included, but it shows only part of the page"
      proficient: "A screenshot shows the whole /api/doc page for the running project"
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
      progressing: "The README covers which assignment or lab you documented, how to open /api/doc and how to run the project, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers which assignment or lab you documented, how to open /api/doc and how to run the project, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the project with the Swagger document, package.json, the README and the screenshot"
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
      preemerging: "Names do not follow the assignment or the style guide anywhere"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or the names the assignment asks for are not used"
      progressing: "Names are mostly descriptive and consistent; one or two do not match the assignment or style guide"
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example the document in swagger.json and operation names that say what they do); commit messages say what changed"

tags:
  - documentation
  
---

In this lab, you will document a web service using [Swagger](https://swagger.io/docs/specification/2-0/basic-structure/).

You can add a Swagger renderer to your web service via:

```javascript
const swaggerUi = require("swagger-ui-express");
```

You can then document your data schema using a JSON structure:

```javascript
const swaggerDocument = <JSON HERE>
```

You can get an example JSON structure by going [here](https://editor.swagger.io/), and exporting the structure that you find to a JSON file (under the `File` menu at the website).

You can instantiate a path to your Swagger document as follows, which you can access at your usual URL with `/api/doc` appended to the end (as configured below):

```javascript
app.use('/api/doc', swaggerUi.serve, swaggerUi.setup(swaggerDocument));
```

You can even document your authentication paths, such as OAuth!  [See here for additional description of documentation structures supported by Swagger.](https://levelup.gitconnected.com/the-simplest-way-to-add-swagger-to-a-node-js-project-c2a4aa895a3c)

Note that you will need to enable CORS to try out the endpoints!

Here is a minimal working example:

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FSwaggerExample.zip&title=SwaggerExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>  

## Part 1: Adding Swagger Documentation

Add Swagger documentation to one of your assignments or labs, and take a screenshot of the `/api/doc` page that is served when you run the project.

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. The project you documented, including its Swagger document (such as `swagger.json`).
2. `package.json`.
3. A screenshot of the `/api/doc` page.
4. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the lab asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
