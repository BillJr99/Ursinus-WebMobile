<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-graphql.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# GraphQL: Typed Interface Contracts

With REST, the server decides which fields each endpoint returns, which can lead to over-fetching or extra round trips. With GraphQL, the server publishes a typed schema and the client asks for the exact fields it needs.

**By the end of today you can:**

- Read a GraphQL schema and explain how it acts as an interface contract
- Write and run a GraphQL query requesting specific fields
- Compare GraphQL queries against fixed REST endpoints

<details><summary>Speaker notes</summary>

This short activity prepares students for the GraphQL lab. Adapted from the DigitalOcean GraphQL Node.js guide (CC BY-NC-SA 4.0) and graphql.org/graphql-js.

</details>

## Model 1: Running a GraphQL Query

![GraphQL Query Window](https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/images/activity-graphql/graphql.png)

Here is a query asking only for each user's `age` and `name`:

```graphql
{
    users {
        age,
        name
    }
}
```

<iframe title="GraphQLExample" src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FGraphQLExample.zip&title=GraphQLExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Run the GraphQL example, open the GraphiQL query window, and execute the query above. Then remove `age` or add another field from the schema and observe how the JSON response changes.

**Discuss:** How does a GraphQL schema protect both client and server developers compared to an undocumented REST endpoint?

This activity is adapted from [A Practical GraphQL Getting Started Guide with Node.js](https://www.digitalocean.com/community/tutorials/a-practical-graphql-getting-started-guide-with-nodejs) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)) and [graphql-js](https://graphql.org/graphql-js/).

<details><summary>Speaker notes</summary>

Encourage students to intentionally ask for a nonexistent field (such as `height`) so they see GraphQL validate the query against the schema and return a structured error rather than silently returning undefined.

</details>
