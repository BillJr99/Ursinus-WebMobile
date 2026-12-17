---
layout: assignment
permalink: /Labs/WeatherUSA
title: "Web and Mobile Development: WeatherUSA Client"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/En0_7Wun
  points: 100
  goals:
    - To invoke a RESTful web service using node.js
  rubric:
    - weight: 14
      description: "Step 1: place query returns coordinates"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program queries the place feed type with a town, zip code or airport code and extracts lat and long from the result (the first element if an array) does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program queries the place feed type with a town, zip code or airport code and extracts lat and long from the result (the first element if an array); an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program queries the place feed type with a town, zip code or airport code and extracts lat and long from the result (the first element if an array); bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Step 2: station list query"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program queries the stationlist feed type with that latitude and longitude does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program queries the stationlist feed type with that latitude and longitude; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program queries the stationlist feed type with that latitude and longitude; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Step 2: nearest station chosen"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program picks the station with the minimum distance value and reads its station_id does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program picks the station with the minimum distance value and reads its station_id; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program picks the station with the minimum distance value and reads its station_id; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Step 3: current observations"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the program queries the obs feed type using the station_id does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the program queries the obs feed type using the station_id; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the program queries the obs feed type using the station_id; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Output of at least 4 labeled fields"
      preemerging: "Nothing is printed"
      beginning: "Fewer than 4 fields are printed, or they have no labels"
      progressing: "Four or more fields are printed, but some labels are unclear or a value is wrong"
      proficient: "Four or more fields are printed, each with a clear label, and the values match the weather feed"
    - weight: 8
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
      progressing: "The README covers what the program does, which place you chose and how to run it and set the API access, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers what the program does, which place you chose and how to run it and set the API access, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the node.js source, package.json, and the README"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including saved API responses)"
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
  - restclient
  
---

In this lab, you will use the [WeatherUSA API](https://www.weatherusa.net/services/weather-api/docs) to access a weather report from a nearby weather station.

## Step 1: Obtaining your FIPS Code
First, we must obtain the latitude and longitude coordinates that correspond to your location.  The `place` Feed Type will allow you to do this.  The query string is a place of your choosing: you can use a town, a zip code, or an airport code.  You can use `19426`, which is the zip code for Collegeville, or any valid query you'd like.  Obtain the `lat` and `long` values from this result.  If you obtain an array as the result, you may choose the coordinates from the first element of the array (or any that you please).

## Step 2: Finding Weather Stations Near You
Use the latitude and longitude to query the `stationlist` Feed Type.  Choose the station from the array with the minimum `distance` field value, and obtain its `station_id` field.

## Step 3: Getting the Current Weather Conditions
Now, use the `obs` Feed Type to obtain the current weather conditions.  You can use the `station_id` that you just obtained as the query parameter here.  Print out at least 4 fields to the console, with appropriate labels so that you can read it.

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your node.js source code.
2. `package.json`.
3. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
