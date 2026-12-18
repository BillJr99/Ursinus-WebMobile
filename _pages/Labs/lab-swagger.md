---
layout: assignment
permalink: /Labs/Swagger
title: "Web and Mobile Development: Swagger"


info:
  coursenum: CS471
  purpose: "To document one of your Node.js web services with an interactive Swagger UI at /api/doc so callers can inspect schemas and try endpoints live."
  githubclassroom:
    clonelink: https://classroom.github.com/a/OgaLKaBL
  points: 100
  goals:
    - To document web services in node.js using Swagger
  rubric:
    - weight: 12
      description: "Swagger UI served at /api/doc"
      preemerging: "Missing, or /api/doc fails to load."
      beginning: "Installs swagger-ui-express, but does not serve /api/doc cleanly."
      progressing: "Serves Swagger UI at /api/doc on normal runs, with minor configuration issues."
      proficient: "Serves the complete Swagger UI cleanly at /api/doc with swagger-ui-express."
    - weight: 16
      description: "Every endpoint is documented"
      preemerging: "No endpoints are documented."
      beginning: "Documents only one or two endpoints."
      progressing: "Documents most paths and verbs of the chosen project, missing one."
      proficient: "swaggerDocument lists every path and HTTP verb of the chosen assignment or lab."
    - weight: 12
      description: "Data schemas documented"
      preemerging: "No request or response schemas."
      beginning: "Lists partial or placeholder schemas."
      progressing: "Defines schemas for most request and response bodies, missing some fields or types."
      proficient: "Defines accurate schemas (fields and types) for every request and response body."
    - weight: 10
      description: "Parameters, responses, and status codes documented"
      preemerging: "Parameters and status codes are missing."
      beginning: "Documents parameters or status codes for only one endpoint."
      progressing: "Documents parameters and 200 responses, but omits error status codes."
      proficient: "Documents parameters, response bodies, and both success and error status codes for every endpoint."
    - weight: 6
      description: "Authentication documented where it exists"
      preemerging: "The service has authentication, but none is documented."
      beginning: "Authentication is mentioned in prose only."
      progressing: "Authentication scheme is declared, but not applied to protected endpoints."
      proficient: "Declares and applies the authentication scheme (OAuth, JWT, etc.) on protected endpoints, or notes in the README that the chosen service has no authentication."
    - weight: 8
      description: "CORS enabled so endpoints can be tried"
      preemerging: "Try it out fails due to missing CORS."
      beginning: "CORS headers are partially configured, so Try it out still fails."
      progressing: "Try it out succeeds for GET, with issues on write verbs."
      proficient: "CORS is enabled so Swagger's Try it out button calls your service and receives responses cleanly."
    - weight: 6
      description: "Screenshot of /api/doc"
      preemerging: "No screenshot."
      beginning: "Screenshot is included, but does not show /api/doc."
      progressing: "Screenshot shows only part of /api/doc."
      proficient: "Screenshot shows the complete /api/doc page for your running project."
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
      progressing: "README names the documented project and /api/doc URL, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, names the documented project, explains how to open /api/doc, and gives exact install/run commands; comments explain non-trivial code."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Project source, Swagger document (such as swagger.json), package.json, README.md, and /api/doc screenshot are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, Swagger doc, screenshot, and README in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - documentation

---

## What to Do

Pick one of your earlier Node.js web service assignments or labs and add interactive [Swagger](https://swagger.io/docs/specification/2-0/basic-structure/) documentation served at `/api/doc`.

1. **Add the Swagger renderer.** Install `swagger-ui-express` with `npm install swagger-ui-express`, then import it in your server:

   ```javascript
   const swaggerUi = require("swagger-ui-express");
   ```

2. **Describe your service in a JSON document.** Swagger reads a JSON structure that lists your paths and data schemas. Create `swagger.json` and load it:

   ```javascript
   const swaggerDocument = <JSON HERE>
   ```

   Replace `<JSON HERE>` with your document, for example `require("./swagger.json")`. To get an example structure, open [editor.swagger.io](https://editor.swagger.io/) and export it as JSON (**File -> Convert and save as JSON**), then edit it to match your service. You can also document authentication paths such as OAuth: see [this Node.js Swagger guide](https://levelup.gitconnected.com/the-simplest-way-to-add-swagger-to-a-node-js-project-c2a4aa895a3c).

3. **Mount the documentation.** This line serves the Swagger page at your usual URL with `/api/doc` added to the end:

   ```javascript
   app.use('/api/doc', swaggerUi.serve, swaggerUi.setup(swaggerDocument));
   ```

4. Document **every endpoint** of your chosen project: paths, HTTP verbs, parameters, request/response schemas, status codes, and authentication (if the service uses any).
5. Enable CORS on your Express app so Swagger's **Try it out** button can call your endpoints directly.
6. Start your server, test endpoints via `/api/doc`, and save a full screenshot of `/api/doc`.

Here is a minimal working example for reference:

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FSwaggerExample.zip&title=SwaggerExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your documented project source code and Swagger file (such as `swagger.json`).
2. `package.json`.
3. A screenshot of the running `/api/doc` page.
4. `README.md` with your name at the top, which earlier project you documented, whether it uses authentication, how to open `/api/doc`, and exact install and run commands.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and secrets out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks `/api/doc` serving, complete endpoint/schema/parameter/status documentation, authentication documentation where applicable, CORS for Try it out, your screenshot, and clean submission on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] `/api/doc` loads Swagger UI and lists every path and verb of your chosen project.
- [ ] Every endpoint documents parameters, request/response schemas, and success/error status codes.
- [ ] CORS is enabled and **Try it out** receives a live response from your server.
- [ ] A full screenshot of `/api/doc` is committed in the repo.
- [ ] `README.md` has your name, install/run commands, and how to open `/api/doc`.
