---
layout: assignment
permalink: /Labs/WeatherUSA
title: "Web and Mobile Development: WeatherUSA Client"


info:
  coursenum: CS471
  purpose: "To chain three WeatherUSA REST calls in Node.js: look up coordinates, pick the nearest station, and print current conditions."
  githubclassroom:
    clonelink: https://classroom.github.com/a/En0_7Wun
  points: 100
  goals:
    - To invoke a RESTful web service using node.js
  rubric:
    - weight: 14
      description: "Step 1: place query returns coordinates"
      preemerging: "Missing or crashes before calling place."
      beginning: "Calls place without extracting lat/long."
      progressing: "Extracts lat/long on normal input, mishandles arrays or errors."
      proficient: "Queries place, extracts lat/long (first element if array), handles errors cleanly."
    - weight: 14
      description: "Step 2: stationlist query"
      preemerging: "Missing or does not call stationlist."
      beginning: "Hardcodes coordinates instead of Step 1 results."
      progressing: "Calls stationlist with Step 1 coords, mishandles empty/errors."
      proficient: "Queries stationlist with Step 1 lat/long and handles empty/error responses."
    - weight: 14
      description: "Step 2: nearest station selected"
      preemerging: "Missing or picks an arbitrary station."
      beginning: "Reads station_id without comparing distance."
      progressing: "Finds minimum distance, minor edge-case slips."
      proficient: "Selects minimum-distance station and reads its station_id cleanly."
    - weight: 12
      description: "Step 3: current observations"
      preemerging: "Missing or does not call obs."
      beginning: "Hardcodes station_id or fails to parse."
      progressing: "Calls obs with nearest station_id, mishandles errors."
      proficient: "Queries obs with nearest station_id, parses observations, handles errors."
    - weight: 12
      description: "At least 4 labeled output fields"
      preemerging: "Prints nothing."
      beginning: "Fewer than 4 fields or unlabeled values."
      progressing: "4+ fields with unclear labels or a wrong value."
      proficient: "Prints 4+ weather fields with clear labels matching the feed."
    - weight: 8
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
      progressing: "Names place and API setup, omits exact commands."
      proficient: "README has name, place tested, API env-var notes, and exact install/run commands; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: Node.js source, package.json, and README.md."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, saved responses, or keys committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, saved API responses, or keys."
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
  - restclient

---

## What to Do

Use the [WeatherUSA API](https://www.weatherusa.net/services/weather-api/docs) from Node.js in three chained steps:

1. **Coordinates (`place`):** Query `place` with a town, zip code (e.g., `19426`), or airport code, and extract `lat` and `long` (take the first element if an array).
2. **Nearest station (`stationlist`):** Pass `lat` and `long` to `stationlist`, pick the station with the smallest `distance`, and read its `station_id`.
3. **Current conditions (`obs`):** Query `obs` with that `station_id` and print at least **4 weather fields** with clear labels. Handle failed or empty responses cleanly; read any API key from `process.env`.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): Node.js source, `package.json`, and `README.md` (name, location tested, API setup without keys, exact install/run commands). Exclude `node_modules`, IDE/OS files, saved responses, and keys via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] `place` -> `stationlist` (min `distance`) -> `obs` chained cleanly
- [ ] At least 4 clearly labeled fields printed; errors handled without crashing
- [ ] Clean repo with `README.md` (name + exact run commands) and no `node_modules` or keys
