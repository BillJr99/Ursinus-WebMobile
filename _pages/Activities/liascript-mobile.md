<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-mobile.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Mobile Web Client Development

A desktop browser gives you a mouse with left-click, right-click, and hover states. On a mobile phone, touch screens have none of those - so mobile web apps have to rethink layout and input from the start.

**By the end of today you can:**

- Trace how HTML5, CSS, and client-side JavaScript work together in an interactive browser app
- Identify desktop-only interaction assumptions (such as right-click) that break on mobile devices
- Design touch-friendly alternatives for mobile web clients

<details><summary>Speaker notes</summary>

Split the class so each group takes one step of the tutorial, walks through its behavior in plain words, and demonstrates it. Then pivot to mobile input design: what breaks the moment you open a desktop web app on a phone?

</details>

## Model 1: An Interactive Client Application

Inspect the [Web Game Tutorial](https://web.archive.org/web/20191206201223/https://repl.it/@rafaelcastrocouto/Web-Game-Tutorial) below:

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FWeb-Game-Tutorial.zip&title=Web+Game+Tutorial"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Walk through each step of the sample application with your group and summarize your assigned step's behavior in your own words, ready to demonstrate it to the class.

**Discuss:** When someone runs this application on a mobile device, right-clicking does not work to move. What touch-friendly alternatives could we design instead, and what trade-offs does each have?

<details><summary>Speaker notes</summary>

Good student answers include on-screen directional buttons or a virtual joystick, touch/drag gestures (touchstart/touchmove), tap-to-move, or long-press - each with trade-offs around screen space, accidental triggers, and accessibility.

</details>
