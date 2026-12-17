---
layout: assignment
permalink: /Labs/FoodBankMap
title: "CS471: Web and Mobile Development - Food Bank Map RESTful Service"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/2v9HyXs8
  points: 100
  goals:
    - To implement a web service in node.js using express and mongoose
    - To develop a front-end page that accesses that web service through the Google Maps API interface
  rubric:
    - weight: 4
      description: "Service stores name and address"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each food bank is stored with its name and address does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each food bank is stored with its name and address; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each food bank is stored with its name and address; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Latitude and longitude looked up"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the service calls the ArcGIS address search when a food bank is created or updated and stores the latitude and longitude does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the service calls the ArcGIS address search when a food bank is created or updated and stores the latitude and longitude; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the service calls the ArcGIS address search when a food bank is created or updated and stores the latitude and longitude; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "GET lists all food banks"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a GET returns the list of all food banks does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a GET returns the list of all food banks; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a GET returns the list of all food banks; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "POST creates a food bank"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a POST given a name and address creates a food bank does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a POST given a name and address creates a food bank; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a POST given a name and address creates a food bank; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "PUT updates a food bank"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a PUT given an ID, a new name or a new address updates that food bank does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a PUT given an ID, a new name or a new address updates that food bank; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a PUT given an ID, a new name or a new address updates that food bank; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "DELETE removes a food bank"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a DELETE given an ID removes that food bank does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a DELETE given an ID removes that food bank; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a DELETE given an ID removes that food bank; bad input, empty results and error responses are handled without crashing"
    - weight: 5
      description: "Endpoint design uses nouns and verbs"
      preemerging: "Endpoints are improper or use verbs instead of a CRUD model"
      beginning: "An arbitrary mapping of endpoints to verbs"
      progressing: "Most endpoints are nouns mapped to the right verbs, but one is ambiguous"
      proficient: "Every endpoint is a noun mapped to the right HTTP verb, as in the GET, POST, PUT and DELETE list in the lab"
    - weight: 5
      description: "Testing shown"
      preemerging: "No testing is shown"
      beginning: "Some endpoints are tested, but results are not shown"
      progressing: "All four verbs are tested, but results are shown for only some"
      proficient: "All four verbs are tested with a client, a browser or cURL, and the results are shown in the README or a screenshot"
    - weight: 3
      description: "CORS enabled"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the browser page can call the service from another origin does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the browser page can call the service from another origin; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the browser page can call the service from another origin; bad input, empty results and error responses are handled without crashing"
    - weight: 5
      description: "Map and key set up"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a Google Map renders and the API key is restricted by referrer and to the Maps API as the lab shows does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a Google Map renders and the API key is restricted by referrer and to the Maps API as the lab shows; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a Google Map renders and the API key is restricted by referrer and to the Maps API as the lab shows; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Food banks plotted"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a marker appears on the map for each food bank returned by your GET does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a marker appears on the map for each food bank returned by your GET; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a marker appears on the map for each food bank returned by your GET; bad input, empty results and error responses are handled without crashing"
    - weight: 4
      description: "Your current location plotted"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a marker shows the browser's location once the user grants permission does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a marker shows the browser's location once the user grants permission; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a marker shows the browser's location once the user grants permission; bad input, empty results and error responses are handled without crashing"
    - weight: 5
      description: "Closest food bank found with Haversine"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the Haversine distance is computed to each food bank and the minimum is kept does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the Haversine distance is computed to each food bank and the minimum is kept; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the Haversine distance is computed to each food bank and the minimum is kept; bad input, empty results and error responses are handled without crashing"
    - weight: 3
      description: "Closest food bank shown"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the nearest food bank has a custom marker and a div shows its name, address and distance does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the nearest food bank has a custom marker and a div shows its name, address and distance; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the nearest food bank has a custom marker and a div shows its name, address and distance; bad input, empty results and error responses are handled without crashing"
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
      progressing: "The README covers the endpoints, how you tested them, how to run the service and open the map, and how to set the Google API key, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers the endpoints, how you tested them, how to run the service and open the map, and how to set the Google API key, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the service code, the map page, package.json, the README with test results, and a screenshot of the map"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (and your Google API key is restricted as the lab shows before it appears in any public file)"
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
  - restservice
  - googlemap
  - html
  
---

In this lab, you will design a RESTful service interface that represents food bank locations, and implement it using node.js and a browser frontend that uses the Google Maps API \[[^1]\].  Users should be able to POST food bank locations, and the browser script should place markers on the map along with the user's current location.

## Part 1: Service Backend and Testing
Design a RESTful web service in node.js that stores the name and address of food banks.  In addition to storing the name and address, you should store the latitude and longitude of the location when you create or update a resource.  You can lookup the latitude and longitude for the address by calling [this API from ArcGIS](https://developers.arcgis.com/labs/rest/search-for-an-address/).

You should support:

- GET: Retrieve a list of all food banks
- POST: Create a food bank given its name and address
- PUT: Update a food bank given its ID, its new name and/or new address
- DELETE: Delete a food bank given its ID

Test each of these using a client program, a web browser, or a cURL command, and show the results of your testing.

To support a web-based frontend, we will need to enable [CORS](../Activities/CORS) on this server.

## Part 2: Google Map Frontend Configuration and Tutorial
The example below shows a minimal working example of a Google Map that plots the location of Ursinus College, and plots a custom marker with a location given by the current location as obtained through the browser client.  You can change this marker icon later by calling the `Marker.setIcon(image);` function.

<iframe src="{{ site.baseurl }}/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FGoogleMapExample.zip&title=GoogleMapExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

### Elements of the Working Example

#### Adding an Element to Hold the Map
First, set up a web page with a `div` element to hold the map.  We'll call it `map`.

```javascript
<!DOCTYPE html>
<html>
<body>
<div id="map"></div>
</body>
</html>
```

Between the `html` and `body` opening tags, we can add CSS styling inline to set the size of the map:

```javascript
  <html>
  <head>
    <style>
       /* Set the size of the div element that contains the map */
      #map {
        height: 400px;  /* The height is 400 pixels */
        width: 100%;  /* The width is the width of the web page */
       }
    </style>
  </head>
  <body>
  ...
  </body>
```

Inside the `<body>`, let's call the Google Maps API script to render the map.  We'll provide a `callback` parameter which will invoke a script that we'll write in our page.  We'll call this function `initMap`.  You'll also need an API Key, which we'll discuss shortly.

```javascript
    <body>
    ...
    <script defer
    src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY_HERE&callback=initMap">
    </script>
    ...
    </body>
```

To implement the `initMap` function, add a `<script>` tag inside your `<body>` tag.  Our function creates a marker at a given latitude and longitude, and plots it on the map.

Note that the `map` variable is declared without a `var` tag.  This places the variable into the global scope, so that we can access it from other script functions later.

```javascript
    <body>
    <script>
    function initMap() {
      // The location of Ursinus College
      var ursinus = {lat: 40.1915, lng: -75.4559};
      // The map, centered at Ursinus
      map = new google.maps.Map(
          document.getElementById('map'), {zoom: 4, center: ursinus}); // no var == global scope
      // The marker, positioned at Ursinus College
      var marker = new google.maps.Marker({position: ursinus, map: map});
    }    
    </script>
    ...
    </body>
```

At the end of the `initMap()` function, you can call `navigator.geolocation.getCurrentPosition(showPosition)`, which will callback another function that you'll write shortly, and that we'll call `showPosition`.  This gets the current latitude and longitude of the user, if they grant that permission to the browser.  For clarity, we'll place this geolocation call in another function called `getLocation` and call it from `initMap`.  One note: repl.it doesn't grant location permissions, so this won't work there.  You can take the URL from repl.it's mini browser and open a new browser tab with that URL instead, and grant location permissions there.

```javascript
    function getLocation() {
      // https://www.w3schools.com/html/html5_geolocation.asp 
      if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(showPosition); // callback
      } else {
        //Geolocation is not supported by this browser
      }
    }
    
    function initMap() {
        ...
        getLocation();
    }
```

Finally, let's implement the `showPosition` function, which takes a single parameter representing the user's location.  We'll create a second marker and place it on the map representing the user's current location.  This function goes with the other scripts on the page.  

```javascript
    function showPosition(position) {
      // display your position using a beach flag icon
      // https://developers.google.com/maps/documentation/javascript/markers
      var image = {
        url: 'https://developers.google.com/maps/documentation/javascript/examples/full/images/beachflag.png',
        // This marker is 20 pixels wide by 32 pixels high.
        size: new google.maps.Size(20, 32),
        // The origin for this image is (0, 0).
        origin: new google.maps.Point(0, 0),
        // The anchor for this image is the base of the flagpole at (0, 32).
        anchor: new google.maps.Point(0, 32)
      };

      var currentPosition = {lat: position.coords.latitude, lng: position.coords.longitude};
      var currentLocationMarker = new google.maps.Marker({position: currentPosition, icon: image, map: map});
    }
```

### Setting up a Google Maps API Key

To obtain a Google API key on your account, first go to [https://console.cloud.google.com](https://console.cloud.google.com), and log into your Google account.  Select "Credentials" under the "APIs and Services" menu on the left.

![Google API Key](../images/lab-foodbankmap/googleapiappkey.png)

Select your project from the top (or create a new one if prompted), and click the "Create Credentials" button near the top middle of the page.  Select "API key" to create a new key.

![Google API Credentials](../images/lab-foodbankmap/googlemapcreatecredentials.png)

Fill out the form that appears and you will be given an API key.  Copy this down: it will go into your webpage above at the placeholder `YOUR_API_KEY_HERE`.

Next, click the "Library" menu on the left, and search for the "Maps JavaScript API" service.  Click on it.

![Google API Library of Services](../images/lab-foodbankmap/googleapilibrary.png)

Click "Enable" to add it to your project and key.

![Enabling Maps Service](../images/lab-foodbankmap/googleapienablemaps.png)

Under the Credentials menu on the left, click the "Edit" icon on your key to manage it.  We're going to add "restrictions" to your key so that others cannot use it.  This is especially important if you have enabled billing on your key (which we will not!).

![Managing the Key](../images/lab-foodbankmap/googleapimanagekey.png)

I added an HTTP referrer restriction as shown below.  Specifically, I added my repl.it URL (seen on the repl.it browser page on the right side of your repl.it project), with a `/*` at the end, to show that all URL's under this domain are acceptable.  I added a second variant of the URL for external browser access, which you can see and replicate below.  Now, I can only use this key from my repl.it project web page.

Additionally, I added an API restriction and selected "Google Maps API" so that the key can only be used for calls to the Google Maps API, and not to other Google services.

![Adding Key Restrictions](../images/lab-foodbankmap/googleapirestrictkey.png)

Try it out by copying the repl.it URL into a web browser and allowing location access.  You will get an error that says the map failed to load, and it will display "For development purposes only" as an overlay on the map, if you do not have billing set up for the Google API service.  This is perfectly acceptable, and there is no need to set up any billing accounts!

## Part 3: Plotting Locations
Iterate over the food bank latitude and longitude values obtained by issuing a GET request on your web service, and plot them on the map, using the example provided.

## Part 4: Identifying the Closest Food Bank
Using the [Haversine formula](https://en.wikipedia.org/wiki/Haversine_formula) to compute the distance between two points on a sphere, approximate the distance between your current location and each food bank.  You may use [this example](https://www.movable-type.co.uk/scripts/latlong.html) to compute the distance.  Choose a custom marker image for the nearest one and add it to the map.

You will want to make your json object that you get from your food bank call a global variable, and then call `getPosition()` to get your current location.  The callback from `getPosition` (which is `showPosition`) is where you get the `position` variable that is your current location.  In that function, search your global json array for the closest food bank by computing the distance between each food bank's latitude and longitude, and your current position's latitude and longitude.  Set a custom marker for this position!  For finding the closest location, you can compare each food bank's location to your current position (this was `position.coords.latitude` and `position.coords.longitude` in the `showPosition` function), keeping track of the closest one (with the minimum distance) to drop a custom marker as you go.  You should call `getPosition` during the callback of your food bank web request, so that you have your json with the food bank locations prior to getting your current position.  Put this minimum distance computation loop inside `showPosition`, where you'll learn your current latitutde and longitude for comparison.  You can make variables from your primary function global by removing the `var` tag from them.  For example `map = ...` is global, but `var map = ...` is not.
 
 Finally, add a `div` tag to the webpage, and set its `innerHTML` value to the name, address, and computed distance of that food bank, so that they appear on the browser page.

[^1]: The Google Map code example is adapted from [Google Maps Platform Documentation](https://developers.google.com/maps/documentation/javascript/adding-a-google-map), which is licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0).  Under the terms of this license, the code example here is also licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0), with attribution to the Google Maps Platform and Google.

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your service code and your map page.
2. `package.json`.
3. Your test results, in your `README.md`.
4. A screenshot of your map.
5. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository. Do not commit your Google API key; describe in the README how to set it.
