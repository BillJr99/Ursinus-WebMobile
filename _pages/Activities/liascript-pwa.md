<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-pwa.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Progressive Web Apps (PWA)

A Progressive Web App uses HTML5, CSS, JavaScript, a manifest, and a service worker so a normal website behaves like an installable, offline-capable mobile app. Today we inspect a static PWA first, then compare it with a dynamic PWA backed by a live web service.

**By the end of today you can:**

- Explain how HTML, CSS grid layout, and JavaScript render card-based views dynamically
- Trace how a service worker intercepts `fetch` calls and serves cached assets
- Compare caching static assets against caching live data from a backend service

<details><summary>Speaker notes</summary>

Walk through the static PWA first so students see the moving parts (HTML container, JS card builder, CSS grid, manifest, and service worker) without network complexity. Then switch to the dynamic version and ask what happens when server data changes.

</details>

## Model 1: A Static Progressive Web App

Inspect the files in this static PWA example:

<iframe
  src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2Fpwa-example-static.zip&title=pwa+example+static"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:**

1. How do we name elements in HTML5 for dynamic updating? What is the name of the main body element we update here?
2. What JavaScript command sets the content of a web page element?
3. How is each list item styled as a card box, and how does CSS place those cards into a dynamically-sized grid?
4. How does the service worker intercept a `fetch` and serve cached content locally?

**Do:** Load the page in Chrome on a mobile device (or in Chrome DevTools device mode), add it to the home screen from the Chrome menu, and try changing the theme/navigation color and home screen icon in the manifest.

<details><summary>Speaker notes</summary>

Point students to document.querySelector / innerHTML for dynamic DOM updates, CSS grid (repeat(auto-fit, ...)) for responsive cards, and self.addEventListener('fetch', ...) inside the service worker.

</details>

## Model 2: A Dynamic PWA with a Backend Web Service

Now compare the static version with a dynamic PWA client and its backend server:

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2Fpwa-example-dynamic.zip&title=pwa+example+dynamic"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2Fpwa-example-server.zip&title=pwa+example+server"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:**

1. In `script.js`, where has the `courses` array gone?
2. How has the service worker changed to intercept fetches and forward remote data calls to the web server?
3. What would happen if the server-side data changed? What could we do about that?

**Do:** Trace one full request from `script.js` through the service worker to the backend server, and sketch a caching strategy (cache-first vs. network-first vs. stale-while-revalidate) for data that changes regularly.

<details><summary>Speaker notes</summary>

The courses array moved from hardcoded client JS onto the Express server. Question 3 sets up our Caches activity: cache-first is fast and offline-friendly but serves stale data; network-first stays fresh when online and falls back to the cache offline.

</details>
