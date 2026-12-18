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
      preemerging: "Missing or /api/doc fails."
      beginning: "Installed without serving /api/doc cleanly."
      progressing: "Serves /api/doc with minor config issues."
      proficient: "Serves full Swagger UI cleanly at /api/doc via swagger-ui-express."
    - weight: 16
      description: "Every endpoint documented"
      preemerging: "No endpoints documented."
      beginning: "Only 1-2 endpoints documented."
      progressing: "Most paths/verbs listed, one missing."
      proficient: "swaggerDocument lists every path and HTTP verb of the chosen project."
    - weight: 12
      description: "Data schemas documented"
      preemerging: "No schemas."
      beginning: "Partial or placeholder schemas."
      progressing: "Most request/response schemas defined, missing fields/types."
      proficient: "Accurate schemas (fields and types) for every request and response body."
    - weight: 10
      description: "Parameters, responses, and status codes"
      preemerging: "Missing parameters and status codes."
      beginning: "Documented for only one endpoint."
      progressing: "Documents 200 responses, omits error status codes."
      proficient: "Documents parameters, bodies, and success + error status codes for every endpoint."
    - weight: 6
      description: "Authentication documented"
      preemerging: "Service has auth, none documented."
      beginning: "Mentioned in prose only."
      progressing: "Scheme declared, not applied to protected routes."
      proficient: "Auth scheme declared and applied to protected routes (or README notes no auth)."
    - weight: 8
      description: "CORS enabled for Try it out"
      preemerging: "Try it out fails (no CORS)."
      beginning: "Partial CORS headers; Try it out fails."
      progressing: "Works for GET, fails on write verbs."
      proficient: "CORS enabled so Try it out calls every endpoint and gets live responses."
    - weight: 6
      description: "Screenshot of /api/doc"
      preemerging: "No screenshot."
      beginning: "Does not show /api/doc."
      progressing: "Shows only part of /api/doc."
      proficient: "Full screenshot of the running /api/doc page."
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
      progressing: "Names project and /api/doc, omits exact commands."
      proficient: "README has name, project documented, auth note, /api/doc URL, and exact install/run commands; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: project, Swagger doc, package.json, README, and /api/doc screenshot."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, duplicate copies, or secrets."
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
  - documentation

---

## What to Do

Add [Swagger](https://swagger.io/docs/specification/2-0/basic-structure/) documentation to one of your earlier Node.js web service assignments or labs (export a starter JSON from [editor.swagger.io](https://editor.swagger.io/); see [this Node.js Swagger guide](https://levelup.gitconnected.com/the-simplest-way-to-add-swagger-to-a-node-js-project-c2a4aa895a3c) for OAuth/auth paths):

1. Serve your Swagger JSON at `/api/doc` with `swagger-ui-express`:

   ```javascript
   const swaggerUi = require("swagger-ui-express");
   const swaggerDocument = require("./swagger.json");
   app.use('/api/doc', swaggerUi.serve, swaggerUi.setup(swaggerDocument));
   ```

2. Document **every endpoint** (paths, verbs, parameters, request/response schemas, status codes, and auth if used).
3. Enable CORS so **Try it out** calls your endpoints live, then capture a full screenshot of `/api/doc`.

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FSwaggerExample.zip&title=SwaggerExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): documented project, Swagger file (e.g., `swagger.json`), `package.json`, `/api/doc` screenshot, and `README.md` (name, project documented, auth note, `/api/doc` URL, exact install/run commands). Exclude `node_modules`, IDE/OS files, and secrets via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] `/api/doc` loads Swagger UI with every path, verb, schema, parameter, and status code
- [ ] CORS enabled and **Try it out** succeeds; full `/api/doc` screenshot committed
- [ ] `README.md` has name, auth note, and exact install/run commands
