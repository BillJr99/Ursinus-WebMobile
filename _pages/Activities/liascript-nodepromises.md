<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-nodepromises.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Node.js and Promises: Asynchronous I/O

Network calls and database queries take milliseconds to seconds - an eternity for a CPU. Node.js does not block while waiting for I/O; instead it schedules work asynchronously using callbacks, Promises, and `async`/`await`.

**By the end of today you can:**

- Explain why Node.js runs I/O asynchronously instead of blocking
- Compare nested callbacks, Promise chains, and `async`/`await` on the same MySQL task
- Predict execution order when asynchronous calls finish later than the main script

<details><summary>Speaker notes</summary>

Students coming from Python or Java expect line 2 to run only after line 1 finishes. Today we look at the exact same MySQL program written three ways - callbacks, Promises, and async/await - so they can feel why Promises and await exist.

</details>

## Model 1: Nested Callbacks

Read through this callback-based MySQL example:

<iframe title="MySQLExample" src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FMySQLExample.zip&title=MySQLExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:**

1. Why is this callback version hard to follow?
2. If you put `process.exit()` at the very bottom of this file, what do you think would happen?

**Do:** Trace the order in which each function body actually executes from top to bottom.

<details><summary>Speaker notes</summary>

Let teams predict the result before running anything, then run it. Ask them to describe in words what the program had finished doing when each callback ran.

</details>

## Model 2: Promise Chains

Now compare the same workflow rewritten with Promises:

<iframe title="MySQLPromiseExample" src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FMySQLPromiseExample.zip&title=MySQLPromiseExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** Why is there a `return` statement in the middle of execution? It does not exit the whole program - what do you think it does?

**Do:** Match each `.then(...)` step in this Promise chain back to its nested callback in Model 1.

<details><summary>Speaker notes</summary>

Ask what the next step in the chain receives from this line. Follow-up: where does an error from any step end up?

</details>

## Model 3: Async and Await

Finally, compare the same task written with `async`/`await`:

<iframe title="MySQLAwaitExample" src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FMySQLAwaitExample.zip&title=MySQLAwaitExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Discuss:** What are the advantages and disadvantages of `await` compared to Promise chains and callbacks?

**Do:** Identify one place where two independent queries could run concurrently instead of waiting one after the other, and explain how you would handle an error thrown by an `await`ed call.

<details><summary>Speaker notes</summary>

Ask teams to list one advantage and one disadvantage each, then compare. Follow-up: what happens when two awaited calls do not depend on each other?

</details>
