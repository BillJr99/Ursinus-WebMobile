<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-cors.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Cross-Origin Resource Sharing (CORS)

Browsers block JavaScript on one origin from reading responses from another origin by default. CORS is the header handshake that lets a server opt specific origins into cross-origin requests safely.

**By the end of today you can:**

- Explain why browsers enforce the same-origin policy and require CORS for cross-origin API calls
- Trace simple vs. preflighted (`OPTIONS`) CORS requests
- Configure Express to allow only an explicit allowlist of origins

<details><summary>Speaker notes</summary>

Students hit CORS errors the first time a browser page calls their Express API on a different host or port. Today we look at why the browser blocks that call and how to configure an allowlist instead of leaving Access-Control-Allow-Origin wide open as *.

</details>

## Model 1: Simple vs. Preflighted Requests

![Flowchart showing Simple and Preflight XHR](https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Flowchart_showing_Simple_and_Preflight_XHR.svg)

Image: Bluesmoon ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)). Supplemental reading: [Performance and Single-Page Apps](https://developer.akamai.com/blog/2015/08/17/performance-single-page-apps).

Here is an overly permissive Express middleware that allows **every** origin (from [enable-cors.org](https://enable-cors.org/server_expressjs.html)):

```javascript
// A simple and insecure example to allow all CORS requests
app.use(function(req, res, next) {
  res.header("Access-Control-Allow-Origin", "*"); // update to match the domain you will make the request from
  res.header("Access-Control-Allow-Headers", "Origin, X-Requested-With, Content-Type, Accept");
  res.header('Access-Control-Allow-Methods', 'PUT, POST, GET, DELETE, OPTIONS');
  next(); // what does this do?
});
```

And here is a safer allowlist using the `cors` middleware (from [expressjs.com](https://expressjs.com/en/resources/middleware/cors.html), [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/us/)):

```javascript
var express = require('express');
var cors = require('cors');
var app = express();

var allowlist = ['http://example1.com', 'http://example2.com'];
var corsOptionsDelegate = function (req, callback) {
  var corsOptions;
  if (allowlist.indexOf(req.header('Origin')) !== -1) {
    corsOptions = { origin: true }; // reflect allowed origin in Access-Control-Allow-Origin
  } else {
    corsOptions = { origin: false }; // disable CORS for this request
  }
  callback(null, corsOptions);
};

app.get('/products/:id', cors(corsOptionsDelegate), function (req, res, next) {
  res.json({msg: 'This is CORS-enabled for an allowed domain.'});
});

app.listen(80, function () {
  console.log('CORS-enabled web server listening on port 80');
});
```

**Discuss:**

1. What is the danger of allowing arbitrary cross-site JavaScript calls from any webpage?
2. When a browser reports a cross-origin error, which HTTP request header names the originating host, and which response header grants permission?
3. How does that response header change when you allow specific hosts instead of `*`?
4. In the second snippet, which function runs when `/products/:id` is requested to verify CORS for that host, and where on `req` does it read the requesting origin?

**Do:** Trace what `corsOptionsDelegate` returns for an incoming request with `Origin: http://example1.com` versus `Origin: http://evil.example`.

<details><summary>Speaker notes</summary>

Ask where the error appears: in the browser, or in the server log? Follow-up: if the same request works from a terminal tool, what does that tell you about who enforces CORS? Ask what you would expect to happen if a middleware function never continues to the next handler.

</details>
