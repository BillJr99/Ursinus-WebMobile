<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-cache.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# HTTP Caching and Internal Service Caches

Fetching the same resource over the network or recomputing the same database query wastes time and bandwidth. Caches speed up web apps, but they introduce a classic trade-off: freshness versus speed.

**By the end of today you can:**

- Explain the benefits and risks of caching web responses
- Use the HTTP `HEAD` method to check whether a cached resource has changed before downloading it again
- Explain how an internal Node.js cache (`node-cache`) reduces repeated work

<details><summary>Speaker notes</summary>

This ties directly back to our PWA activity question: what happens when server data changes while a client holds a cached copy? Today we look at caching on both the HTTP side (HEAD / Last-Modified) and the server side (node-cache).

</details>

## Model 1: Checking Modification Dates with HTTP `HEAD`

![HTTP HEAD Example](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/images/activity-cache/httphead.png)

An HTTP `HEAD` request asks the server for the response headers only - no response body.

**Discuss:**

1. Why is `HEAD` less expensive than a full `GET`, even though we still issue a `GET` when the modification date is newer than our cached copy?
2. Besides the response body itself (such as the web page), what metadata do you need to store in your cache for it to work?
3. What data structure would you use to store and look up cached entries?
4. How often should you refresh a cache?

**Do:** Run `curl -I https://example.com` in a terminal to send a `HEAD` request and identify the headers that describe freshness or modification time (`Last-Modified`, `ETag`, `Cache-Control`).

<details><summary>Speaker notes</summary>

Students quickly see that HEAD returns a few hundred bytes of headers instead of megabytes of HTML, JSON, or media. For question 4, the right refresh interval depends on how fast the underlying data changes and how much staleness the user can tolerate.

</details>

## Model 2: Internal Caches with `node-cache`

Review [Caching Like a Boss in NodeJS](https://medium.com/@danielsternlicht/caching-like-a-boss-in-nodejs-9bccbbc71b9b), which uses `node-cache` to return a cached result immediately and calls the expensive loader function only when the entry is missing or expired.

**Discuss:** What data structure do you think underlies `node-cache`, and what happens when a cached key's TTL (time to live) expires?

**Do:** Trace the cache-aside pattern: check cache -> on hit, return value -> on miss, fetch from DB/API, store in cache with TTL, and return value.

<details><summary>Speaker notes</summary>

A hash table (JavaScript object or Map) gives O(1) average lookup by key, paired with expiration timestamps or timers for TTL eviction.

</details>
