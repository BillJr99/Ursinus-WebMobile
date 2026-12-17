<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-restfulservice.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# RESTful Services: JSON Navigation and CRUD Providers

A web service both returns structured JSON and accepts HTTP requests that create, read, update, or delete resources. Today we practice navigating nested JSON objects and arrays, then run a live Express + MongoDB RESTful service.

**By the end of today you can:**

- Navigate nested JSON objects and arrays by path
- Map RESTful CRUD operations onto HTTP verbs (GET, POST, PUT, DELETE)
- Explain how stateless HTTP calls work with a persistent data store

<details><summary>Speaker notes</summary>

In the first half we read real JSON payloads so navigating nested fields becomes second nature. In the second half we switch to the server side and run a full Express and MongoDB service, testing it with Postman or curl.

</details>

## Model 1: JSON Objects from a Live Feed

Open this 7-day forecast for Ursinus College (by latitude and longitude):
[https://api.weatherusa.net/v1/forecast?q=40.1915,-75.4559&daily=0&units=e&maxtime=7d](https://api.weatherusa.net/v1/forecast?q=40.1915,-75.4559&daily=0&units=e&maxtime=7d)

Paste the raw JSON into a [JSON Pretty Printer](https://jsonformatter.org/json-pretty-print) so you can see its structure clearly. In JavaScript, you can iterate an array of objects with `forEach` (see [W3Schools JSON Arrays](https://www.w3schools.com/js/js_json_arrays.asp)):

```javascript
jsonobj.forEach(function(obj) {
    console.log(obj.field_name);
});
```

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FWeatherClientExample.zip&title=WeatherClientExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:**

1. What do the curly braces `{ ... }` represent?
2. What do the square brackets `[ ... ]` represent?

**Do:** Modify the client program to call the forecast endpoint above and loop through the response, printing each day's date (`validt`) and temperature.

<details><summary>Speaker notes</summary>

Have students pretty-print the JSON before touching any code. Once they see that curly braces hold key-value objects and square brackets hold ordered arrays, the forEach loop makes immediate sense.

</details>

## Model 2: Navigating Nested JSON Objects

Read this sample weather JSON payload:

```json
{
    "response": {
        "version": "0.1",
        "termsofService": "http://www.wunderground.com/weather/api/d/terms.html",
        "features": {
            "conditions": 1
        }
    },
    "current_observation": {
        "image": {
            "url": "http://icons-ak.wxug.com/graphics/wu2/logo_130x80.png",
            "title": "Weather Underground",
            "link": "http://www.wunderground.com"
        },
        "display_location": {
            "city": "Philadelphia",
            "state": "PA",
            "zip": "19104",
            "latitude": "39.96150970",
            "longitude": "-75.19716644",
            "elevation": "41.00000000"
        },
        "observation_location": {
            "full": "University City - West Philadelphia, Philadelphia, Pennsylvania",
            "city": "University City - West Philadelphia, Philadelphia",
            "state": "Pennsylvania",
            "latitude": "39.950554",
            "longitude": "-75.211868",
            "elevation": "70 ft"
        },
        "temp_f": 76.5
    }
}
```

**Discuss:**

1. What is the path to `longitude` (notice there are two)?
2. What is the path to `temp_f`?

**Do:** Write down the exact dot-notation paths from the root object for both `longitude` fields and for `temp_f`.

<details><summary>Speaker notes</summary>

Students often miss that longitude appears under both display_location and observation_location. Highlight that the path starts at the root and steps through each enclosing key.

</details>

## Model 3: Navigating JSON Arrays

Now look at an array inside a JSON object:

```json
{
    "forecast": {
        "txt_forecast": {
            "date": "5:00 PM EDT",
            "forecastday": [
                {
                    "period": 0,
                    "icon": "tstorms",
                    "icon_url": "http://icons-ak.wxug.com/i/c/k/tstorms.gif",
                    "title": "Sunday",
                    "fcttext": "Mostly cloudy with thunderstorms and rain showers. High of 88F. Winds from the SSW at 5 to 15 mph. Chance of rain 30%.",
                    "fcttext_metric": "Mostly cloudy with thunderstorms and rain showers. High of 31C. Breezy. Winds from the SSW at 10 to 20 km/h. Chance of rain 30%.",
                    "pop": "30"
                }
            ]
        }
    }
}
```

**Discuss:** Why can you not write `forecast.txt_forecast.forecastday.fcttext` directly?

**Do:** Write the exact path to the first `fcttext` element.

<details><summary>Speaker notes</summary>

Square brackets mean you must index into the array (for example [0]) before accessing fields of the element object.

</details>

## Model 4: Running a RESTful Service

Look at how Postman, MongoDB, and `curl` interact with an Express + Mongoose RESTful service:

![Posting with form parameters](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/postman-restserviceexample.png)
![Posting with application/json Content-Type](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/postman-restserviceexample-contenttype-applicationjson.png)
![A GET request](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/postman-restserviceexample-get.png)
![The data store after posting data](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/mongodb-restserviceexample.png)
![Posting with cURL from the console](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/curl-restserviceexample.png)
![Performing an update with cURL](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/examples/restfulserviceexample/curl-restserviceexample-postputget.png)

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FRESTfulServiceExample.zip&title=RESTfulServiceExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:**

1. Set up a [MongoDB](http://mongodb.com) database with a test user (see [this MongoDB Atlas setup guide](https://dev.to/lennythedev/rest-api-with-mongodb-atlas-cloud-node-and-express-in-10-minutes-2ii1)), supply your connection string via an environment variable (and deactivate or expire your test user when done), and launch the service.
2. Invoke the service with Postman, Advanced REST Client, `curl`, or a Node.js client to test create, read, update, and delete.

**Discuss:**

1. Which HTTP verb creates a new item? Retrieves an item? Updates an item? Deletes an item?
2. Why is `POST` used to create items while `PUT` updates them? Are they interchangeable?
3. Suppose you wanted an action like `putOnSale`. Are REST endpoints typically nouns or verbs, and how would you rework `putOnSale` into a CRUD endpoint?
4. What is the advantage of separating your code into a model and a controller?
5. How would you define a Mongoose schema for an [array of sub-objects](https://mongoosejs.com/docs/2.7.x/docs/embedded-documents.html) or an [embedded sub-object](https://alexanderzeitler.com/articles/mongoose-referencing-schema-in-properties-and-arrays/)?

<details><summary>Speaker notes</summary>

Remind students never to commit a real MongoDB password to Git. For question 2, steer the discussion toward idempotency: repeating a PUT leaves the resource in the same state, whereas repeating a POST may create duplicate records. For question 3, nudge them toward modeling sale status as a property on the item (updated with PUT/PATCH) or a Sale resource.

</details>
