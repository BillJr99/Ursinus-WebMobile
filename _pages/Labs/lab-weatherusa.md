---
layout: assignment
permalink: /Labs/WeatherUSA
title: "Web and Mobile Development: WeatherUSA Client"


info:
  coursenum: CS471
  purpose: "To chain three REST API calls in Node.js by turning a place name into coordinates, finding the closest weather station, and printing its current conditions."
  githubclassroom:
    clonelink: https://classroom.github.com/a/En0_7Wun
  points: 100
  goals:
    - To invoke a RESTful web service using node.js
  rubric:
    - weight: 14
      description: "Step 1: place query returns coordinates"
      preemerging: "Missing, or crashes before querying the place feed."
      beginning: "Calls the place feed, but does not extract lat and long from the response."
      progressing: "Queries the place feed with a town, zip code, or airport code and extracts lat and long (taking the first element if an array), but mishandles errors or empty results."
      proficient: "Queries the place feed, extracts lat and long cleanly (handling array or single-object results), and handles bad input or errors without crashing."
    - weight: 14
      description: "Step 2: station list query"
      preemerging: "Missing, or does not call stationlist."
      beginning: "Calls stationlist with hardcoded coordinates instead of Step 1's lat and long."
      progressing: "Queries stationlist using Step 1's coordinates on normal input, but mishandles errors or empty lists."
      proficient: "Queries stationlist using Step 1's coordinates and handles empty lists or API errors cleanly."
    - weight: 14
      description: "Step 2: nearest station chosen"
      preemerging: "Missing, or picks an arbitrary station."
      beginning: "Reads a station_id, but does not compare distance values."
      progressing: "Finds the station with the minimum distance value and reads its station_id, with minor edge-case slips."
      proficient: "Finds the station with the minimum distance value, extracts its station_id, and handles missing distance values cleanly."
    - weight: 12
      description: "Step 3: current observations"
      preemerging: "Missing, or does not call the obs feed."
      beginning: "Calls obs with a hardcoded station_id or fails to parse the response."
      progressing: "Queries the obs feed with the nearest station_id on normal input, but mishandles errors."
      proficient: "Queries the obs feed with the nearest station_id, parses the observations, and handles errors cleanly."
    - weight: 12
      description: "Output of at least 4 labeled fields"
      preemerging: "Nothing is printed."
      beginning: "Prints fewer than 4 fields, or prints raw values without labels."
      progressing: "Prints 4 or more fields, with unclear labels or a mismatched value."
      proficient: "Prints at least 4 weather fields with clear labels matching the observation feed."
    - weight: 8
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
      progressing: "README describes what the program does, the place chosen, and API setup, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, explains what the program does, names the place chosen, documents any API key env vars, and gives exact install/run commands; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Node.js source code, package.json, and README.md are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules or saved API responses)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, saved API responses, or keys and tokens."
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
  - restclient

---

## What to Do

In this lab, you call the [WeatherUSA API](https://www.weatherusa.net/services/weather-api/docs) from Node.js in three chained steps to fetch current weather conditions near a location you pick.

1. **Look up coordinates (`place` feed):**
   - Query the `place` feed type with a town, zip code (such as `19426` for Collegeville), or airport code.
   - Parse the JSON and extract `lat` and `long`. If the response is an array, use the first element (or whichever matching entry you prefer).
2. **Find the nearest weather station (`stationlist` feed):**
   - Pass those `lat` and `long` values to the `stationlist` feed type.
   - Scan the returned station array to find the station with the smallest `distance` value, and save its `station_id`.
3. **Fetch current observations (`obs` feed):**
   - Query the `obs` feed type using that `station_id`.
   - Print at least **4 weather fields** to the console with clear labels (for example, station name, temperature, wind, and sky conditions).
4. **Handle errors cleanly:**
   - Check HTTP status codes and guard against empty results or missing fields so the program prints a helpful message instead of crashing.
   - If your API setup uses a key, read it from an environment variable and never commit it to Git.

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Node.js source code.
2. `package.json`.
3. `README.md` with your name at the top, the location you tested, any API setup notes (no keys), and exact commands to install and run your program.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), saved API responses, and API keys out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks each of the three API steps, your four labeled output fields, error handling, code structure, and clean submission on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Step 1 reads `lat` and `long` from the `place` feed (handling an array response).
- [ ] Step 2 passes those coordinates to `stationlist` and selects the station with the minimum `distance`.
- [ ] Step 3 fetches `obs` for that `station_id` and prints at least 4 clearly labeled fields.
- [ ] No `node_modules`, saved API responses, or keys are committed.
- [ ] `README.md` includes your name and exact `npm install` / `node ...` run commands.
