---
layout: assignment
permalink: /Labs/FoodBankMap
title: "CS471: Web and Mobile Development - Food Bank Map RESTful Service"


info:
  coursenum: CS471
  purpose: "To build a CORS-enabled Node.js food bank CRUD service with ArcGIS geocoding, plot locations on Google Maps, and highlight the nearest food bank with Haversine."
  githubclassroom:
    clonelink: https://classroom.github.com/a/2v9HyXs8
  points: 100
  goals:
    - To implement a web service in node.js using express and mongoose
    - To develop a front-end page that accesses that web service through the Google Maps API interface
  rubric:
    - weight: 4
      description: "Stores name and address"
      preemerging: "Missing or crashes."
      beginning: "Stores only one field or loses data."
      progressing: "Stores name/address on valid input, weak validation."
      proficient: "Stores name and address cleanly and validates missing fields."
    - weight: 8
      description: "ArcGIS geocoding on create/update"
      preemerging: "Never looks up coordinates."
      beginning: "Hardcodes coordinates."
      progressing: "Calls ArcGIS on normal addresses, mishandles lookup errors."
      proficient: "Calls ArcGIS on create/update, stores lat/lng, handles lookup errors."
    - weight: 4
      description: "GET lists all food banks"
      preemerging: "Missing or fails."
      beginning: "Malformed output or crashes on empty."
      progressing: "Returns JSON on normal data, minor error slips."
      proficient: "Returns all food banks cleanly as JSON, including empty lists."
    - weight: 6
      description: "POST creates a food bank"
      preemerging: "Missing or fails."
      beginning: "Does not persist or geocode."
      progressing: "Creates on valid input, mishandles missing fields."
      proficient: "Creates, geocodes, and stores food bank; rejects bad input cleanly."
    - weight: 6
      description: "PUT updates a food bank"
      preemerging: "Missing or fails."
      beginning: "Does not update stored record."
      progressing: "Updates by ID, skips re-geocoding or unknown IDs."
      proficient: "Updates name/address by ID (re-geocoding address changes), handles unknown IDs."
    - weight: 4
      description: "DELETE removes a food bank"
      preemerging: "Missing or fails."
      beginning: "Leaves record in storage."
      progressing: "Deletes by ID, crashes on unknown IDs."
      proficient: "Deletes by ID and handles unknown IDs cleanly."
    - weight: 5
      description: "REST endpoint design"
      preemerging: "Non-RESTful or verb-named endpoints."
      beginning: "Arbitrary verb mapping."
      progressing: "Mostly resource nouns, one ambiguous route."
      proficient: "Every endpoint is a noun mapped cleanly to GET, POST, PUT, DELETE."
    - weight: 5
      description: "CRUD testing shown"
      preemerging: "No testing evidence."
      beginning: "Tests only 1-2 verbs or omits results."
      progressing: "Tests all 4 verbs, partial results shown."
      proficient: "Tests GET, POST, PUT, DELETE and shows results in README or screenshots."
    - weight: 3
      description: "CORS enabled"
      preemerging: "Cross-origin browser calls fail."
      beginning: "Partial headers; browser still blocks."
      progressing: "Works for GET, issues on write verbs."
      proficient: "CORS enabled so browser calls all required endpoints cleanly."
    - weight: 5
      description: "Google Map and restricted API key"
      preemerging: "No map renders."
      beginning: "Map renders, key unrestricted or committed publicly."
      progressing: "Map renders and key restricted, minor setup gaps."
      proficient: "Map renders; key restricted by HTTP referrer and to Maps JavaScript API."
    - weight: 8
      description: "Food banks plotted"
      preemerging: "No food bank markers."
      beginning: "Plots hardcoded coordinates."
      progressing: "Plots from GET endpoint, minor error slips."
      proficient: "Fetches all food banks from GET and plots a marker for each."
    - weight: 4
      description: "Current location plotted"
      preemerging: "No geolocation marker."
      beginning: "Calls geolocation without plotting."
      progressing: "Plots on grant, ignores permission denial."
      proficient: "Plots current location on grant and handles denial gracefully."
    - weight: 5
      description: "Closest food bank via Haversine"
      preemerging: "No distance calculation."
      beginning: "Broken formula or wrong bank picked."
      progressing: "Computes Haversine and minimum on normal data."
      proficient: "Computes Haversine accurately, finds nearest bank, handles empty list."
    - weight: 3
      description: "Closest food bank highlighted"
      preemerging: "Not highlighted or displayed."
      beginning: "Missing custom marker or info div."
      progressing: "Custom marker and div present, missing one field."
      proficient: "Custom marker on nearest bank plus div showing name, address, and distance."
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
      progressing: "Covers endpoints/tests/key setup, omits exact commands."
      proficient: "README has name, endpoints, test results, Google API key setup, and exact install/run commands; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: service, map page, package.json, README (tests), and map screenshot."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules or unrestricted API key committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, or unrestricted keys."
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
  - restservice
  - googlemap
  - html

---

## What to Do

1. **Food bank REST backend:** Build a CORS-enabled ([CORS](../Activities/CORS)) Node.js service storing `name`, `address`, `latitude`, and `longitude`, using the [ArcGIS address search API](https://developers.arcgis.com/labs/rest/search-for-an-address/) to geocode on create and update. Support `GET` (list), `POST` (create), `PUT` (update by ID), and `DELETE` (remove by ID). Test all four verbs (client, browser, or `curl`) and record results in `README.md`.
2. **Google Map starter and key setup \[[^1]\]:** Adapt the starter below (open the app in a full browser tab so geolocation works; `Marker.setIcon(image)` changes marker icons; no billing account is needed - the "For development purposes only" watermark is fine):

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FGoogleMapExample.zip&title=GoogleMapExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

   In [Google Cloud Console](https://console.cloud.google.com): **APIs and Services -> Credentials -> Create Credentials -> API key**, enable **Maps JavaScript API** under **Library**, then edit the key to add both an **HTTP referrer** restriction (`<your-url>/*`) and an **API restriction** to **Maps JavaScript API**. Never commit an unrestricted key.

   ![Google API Key](../images/lab-foodbankmap/googleapiappkey.png)
   ![Google API Credentials](../images/lab-foodbankmap/googlemapcreatecredentials.png)
   ![Google API Library of Services](../images/lab-foodbankmap/googleapilibrary.png)
   ![Enabling Maps Service](../images/lab-foodbankmap/googleapienablemaps.png)
   ![Managing the Key](../images/lab-foodbankmap/googleapimanagekey.png)
   ![Adding Key Restrictions](../images/lab-foodbankmap/googleapirestrictkey.png)

3. **Plot food banks and find the closest:** `GET` all food banks from your service into a global array, plot a marker for each, and then call geolocation (`navigator.geolocation.getCurrentPosition`). Inside `showPosition`, compute the [Haversine distance](https://en.wikipedia.org/wiki/Haversine_formula) ([reference code](https://www.movable-type.co.uk/scripts/latlong.html)) from your location to each food bank, mark the nearest one with a custom icon, and display its **name**, **address**, and **distance** in a `<div>`.

[^1]: Google Map starter adapted from [Google Maps Platform Documentation](https://developers.google.com/maps/documentation/javascript/adding-a-google-map) ([Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0)).

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): Node.js service, map HTML/JS page, `package.json`, map screenshot, and `README.md` (name, endpoints, CRUD test results, Google API key setup, exact install/run commands). Exclude `node_modules`, IDE/OS files, and unrestricted keys via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit.

## Self-Check

- [ ] `GET`/`POST`/`PUT`/`DELETE` work with ArcGIS geocoding and CORS; test results in `README.md`
- [ ] Google API key restricted by HTTP referrer and Maps JavaScript API (not committed unrestricted)
- [ ] Map plots all food banks, your location, custom marker for nearest, and info `<div>`
- [ ] `README.md` has name, install/run commands, and map screenshot
