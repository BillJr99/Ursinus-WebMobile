---
layout: assignment
permalink: /Labs/FoodBankMap
title: "CS471: Web and Mobile Development - Food Bank Map RESTful Service"


info:
  coursenum: CS471
  purpose: "To build a CORS-enabled Node.js CRUD service for food bank locations with ArcGIS geocoding, plot them alongside your current location on Google Maps, and highlight the closest food bank using the Haversine formula."
  githubclassroom:
    clonelink: https://classroom.github.com/a/2v9HyXs8
  points: 100
  goals:
    - To implement a web service in node.js using express and mongoose
    - To develop a front-end page that accesses that web service through the Google Maps API interface
  rubric:
    - weight: 4
      description: "Service stores name and address"
      preemerging: "Missing, or crashes before storing food banks."
      beginning: "Stores only name or address, or loses data."
      progressing: "Stores each food bank's name and address on valid input, with minor edge-case issues."
      proficient: "Stores each food bank's name and address cleanly and validates missing or invalid fields."
    - weight: 8
      description: "Latitude and longitude looked up"
      preemerging: "Missing, or never looks up coordinates."
      beginning: "Hardcodes coordinates instead of calling the ArcGIS address search."
      progressing: "Calls ArcGIS on create/update and stores lat/lng on normal input, but mishandles unknown addresses or errors."
      proficient: "Calls ArcGIS address search on create and update, stores lat/lng, and handles lookup errors cleanly."
    - weight: 4
      description: "GET lists all food banks"
      preemerging: "Missing, or fails to respond."
      beginning: "Returns malformed data or crashes on empty collections."
      progressing: "Returns all food banks as JSON on normal input, with minor error-handling slips."
      proficient: "Returns all stored food banks cleanly as JSON, including empty lists."
    - weight: 6
      description: "POST creates a food bank"
      preemerging: "Missing, or fails to create records."
      beginning: "Accepts POST, but does not persist the record or geocode it."
      progressing: "Creates a food bank from name and address on normal input, but mishandles missing fields."
      proficient: "Creates and stores a food bank from name and address (with coordinates) and rejects bad input cleanly."
    - weight: 6
      description: "PUT updates a food bank"
      preemerging: "Missing, or fails to update records."
      beginning: "Accepts PUT, but does not update the stored record."
      progressing: "Updates name and/or address by ID on normal input, but misses re-geocoding or unknown IDs."
      proficient: "Updates name and/or address by ID (re-geocoding when address changes) and handles unknown IDs cleanly."
    - weight: 4
      description: "DELETE removes a food bank"
      preemerging: "Missing, or fails to delete records."
      beginning: "Accepts DELETE, but leaves the record in storage."
      progressing: "Deletes a food bank by ID on normal input, but crashes on unknown IDs."
      proficient: "Deletes a food bank by ID and handles unknown IDs cleanly."
    - weight: 5
      description: "Endpoint design uses nouns and verbs"
      preemerging: "Endpoints are poorly defined or use verbs instead of a CRUD model."
      beginning: "Arbitrary mapping of endpoints to HTTP verbs."
      progressing: "Most endpoints are resource nouns mapped to the right verbs, with one ambiguous route."
      proficient: "Every endpoint is a resource noun mapped cleanly to GET, POST, PUT, and DELETE."
    - weight: 5
      description: "Testing shown"
      preemerging: "No testing evidence."
      beginning: "Tests only one or two verbs, with no results shown."
      progressing: "Tests all four verbs, with results shown for only some."
      proficient: "Tests GET, POST, PUT, and DELETE (with a client, browser, or curl) and includes the results in the README or screenshots."
    - weight: 3
      description: "CORS enabled"
      preemerging: "Missing, or cross-origin browser calls fail."
      beginning: "Attempts CORS headers, but browser requests are still blocked."
      progressing: "Browser calls succeed from another origin for GET, with minor issues on other verbs."
      proficient: "CORS is enabled so the browser page calls all required service endpoints from another origin."
    - weight: 5
      description: "Map and key set up"
      preemerging: "No Google Map renders."
      beginning: "Map renders, but the API key is unrestricted or committed publicly."
      progressing: "Google Map renders and key is restricted, with minor setup gaps."
      proficient: "Google Map renders cleanly and the API key is restricted by HTTP referrer and to Maps JavaScript API."
    - weight: 8
      description: "Food banks plotted"
      preemerging: "No food bank markers appear."
      beginning: "Plots hardcoded coordinates instead of calling your GET endpoint."
      progressing: "Plots markers from your GET endpoint on normal data, with minor error-handling slips."
      proficient: "Fetches all food banks from your GET endpoint and plots a marker for each on the map."
    - weight: 4
      description: "Your current location plotted"
      preemerging: "No geolocation marker."
      beginning: "Calls geolocation, but does not plot a marker."
      progressing: "Plots the browser's current location when permission is granted, without handling denial."
      proficient: "Plots the browser's current location with a marker once permission is granted and handles denial gracefully."
    - weight: 5
      description: "Closest food bank found with Haversine"
      preemerging: "No distance calculation."
      beginning: "Computes distances, but uses a broken formula or picks the wrong bank."
      progressing: "Computes Haversine distance to each food bank and finds the minimum on normal data."
      proficient: "Computes Haversine distance accurately to every food bank and identifies the closest one, handling empty lists cleanly."
    - weight: 3
      description: "Closest food bank shown"
      preemerging: "Closest food bank is not highlighted or displayed."
      beginning: "Either the custom marker or the page div is missing."
      progressing: "Highlights the closest food bank with a custom marker and shows a div, missing one field (name, address, or distance)."
      proficient: "Highlights the closest food bank with a custom marker and displays its name, address, and distance in a div."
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
      progressing: "README covers endpoints, tests, and Google API key setup, but omits exact install/run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, documents endpoints, test results, Google API key setup, and exact install/run commands; comments explain non-trivial code."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Service code, map page, package.json, README.md (with test results), and a screenshot of the map are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as node_modules or unrestricted API keys)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, or unrestricted API keys and secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with service, map page, screenshots, and documentation in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - restservice
  - googlemap
  - html

---

## What to Do

In this lab, you build a RESTful Node.js backend for food bank locations and a browser front end that plots those food banks and your current location on Google Maps \[[^1]\].

### Part 1: Food Bank RESTful Backend

1. Build a Node.js RESTful service that stores each food bank's `name`, `address`, `latitude`, and `longitude`.
2. When a food bank is created or its address is updated, call the [ArcGIS address search API](https://developers.arcgis.com/labs/rest/search-for-an-address/) to look up and store its latitude and longitude.
3. Support all four CRUD operations using resource nouns and HTTP verbs:
   - `GET`: list all food banks
   - `POST`: create a food bank from its name and address
   - `PUT`: update a food bank's name and/or address by ID
   - `DELETE`: remove a food bank by ID
4. Enable [CORS](../Activities/CORS) on your server so your browser front end can call it from another origin.
5. Test all four verbs with a client, browser, or `curl`, and record the results in `README.md`.

### Part 2: Google Map Front End and API Key Setup

Start from this minimal working example, which plots Ursinus College and your browser's current location (you can change a marker's icon later with `Marker.setIcon(image)`):

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FGoogleMapExample.zip&title=GoogleMapExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

How the starter page fits together:

1. Create a `#map` container with a height and width:

   ```html
   <!DOCTYPE html>
   <html>
   <head>
     <style>
       #map {
         height: 400px;
         width: 100%;
       }
     </style>
   </head>
   <body>
     <div id="map"></div>
     <script defer
       src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY_HERE&callback=initMap">
     </script>
   </body>
   </html>
   ```

2. Initialize the map in `initMap()` (assigning `map` without `var` keeps it global for later callbacks), then request geolocation with `getLocation()` (open the app URL in a full browser tab, since embedded mini-browsers like repl.it often block geolocation):

   ```javascript
   function initMap() {
     // The location of Ursinus College
     var ursinus = {lat: 40.1915, lng: -75.4559};
     // The map, centered at Ursinus
     map = new google.maps.Map(
         document.getElementById('map'), {zoom: 4, center: ursinus}); // no var == global scope
     // The marker, positioned at Ursinus College
     var marker = new google.maps.Marker({position: ursinus, map: map});
     getLocation();
   }

   function getLocation() {
     // https://www.w3schools.com/html/html5_geolocation.asp
     if (navigator.geolocation) {
       navigator.geolocation.getCurrentPosition(showPosition); // callback
     }
   }

   function showPosition(position) {
     // https://developers.google.com/maps/documentation/javascript/markers
     var image = {
       url: 'https://developers.google.com/maps/documentation/javascript/examples/full/images/beachflag.png',
       size: new google.maps.Size(20, 32),
       origin: new google.maps.Point(0, 0),
       anchor: new google.maps.Point(0, 32)
     };

     var currentPosition = {lat: position.coords.latitude, lng: position.coords.longitude};
     var currentLocationMarker = new google.maps.Marker({position: currentPosition, icon: image, map: map});
   }
   ```

3. **Create and restrict a Google Maps API key** (no billing account is required; a "For development purposes only" watermark is completely fine):
   - Sign in at [Google Cloud Console](https://console.cloud.google.com), open **APIs and Services -> Credentials**, choose or create a project, and click **Create Credentials -> API key**.

   ![Google API Key](../images/lab-foodbankmap/googleapiappkey.png)
   ![Google API Credentials](../images/lab-foodbankmap/googlemapcreatecredentials.png)

   - Open **Library**, search for **Maps JavaScript API**, and click **Enable**.

   ![Google API Library of Services](../images/lab-foodbankmap/googleapilibrary.png)
   ![Enabling Maps Service](../images/lab-foodbankmap/googleapienablemaps.png)

   - Back in **Credentials**, edit your key and add **both** an **HTTP referrer** restriction (your app URL with `/*`) and an **API restriction** limited to **Maps JavaScript API**. Never commit an unrestricted key.

   ![Managing the Key](../images/lab-foodbankmap/googleapimanagekey.png)
   ![Adding Key Restrictions](../images/lab-foodbankmap/googleapirestrictkey.png)

### Part 3: Plot Food Banks from Your Service

Call your backend's `GET` endpoint from the browser, store the returned JSON array globally, and drop a marker on the map for every food bank's latitude and longitude.

### Part 4: Highlight the Closest Food Bank

1. Call `getLocation()` inside the callback of your food bank `GET` request so the food bank array is loaded before `showPosition(position)` runs.
2. Inside `showPosition(position)`, compute the [Haversine distance](https://en.wikipedia.org/wiki/Haversine_formula) (see [this reference implementation](https://www.movable-type.co.uk/scripts/latlong.html)) from `position.coords.latitude` and `position.coords.longitude` to each food bank, and track the closest one.
3. Give the closest food bank a custom marker icon on the map.
4. Add a `<div>` to your page and set its `innerHTML` to display the closest food bank's **name**, **address**, and **computed distance**.

[^1]: The Google Map code example is adapted from [Google Maps Platform Documentation](https://developers.google.com/maps/documentation/javascript/adding-a-google-map), which is licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). Under the terms of this license, the code example here is also licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0), with attribution to the Google Maps Platform and Google.

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your Node.js service code and your map HTML/JS page.
2. `package.json`.
3. A screenshot of your rendered map showing the markers and closest food bank.
4. `README.md` with your name at the top, your endpoint list, your test results for GET/POST/PUT/DELETE, how to set the Google API key, and exact install and run commands.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and unrestricted API keys out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks your CRUD endpoints and ArcGIS geocoding, CORS, Google Map and key restrictions, plotting all food banks and your location, Haversine nearest-bank detection with custom marker and `div`, and clean submission on time. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] `GET`, `POST`, `PUT`, and `DELETE` all work, with ArcGIS geocoding on create/update and CORS enabled.
- [ ] All four verbs are tested and their results appear in `README.md`.
- [ ] Your Google Maps API key has both HTTP referrer and Maps JavaScript API restrictions (and is not committed unrestricted).
- [ ] The map plots every food bank, your current location, and a custom marker for the closest food bank.
- [ ] A page `<div>` displays the closest food bank's name, address, and Haversine distance.
- [ ] `README.md` has your name, install/run commands, and map screenshot.
