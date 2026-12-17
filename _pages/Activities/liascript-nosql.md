<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-WebMobile/gh-pages/_pages/Activities/liascript-nosql.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# NoSQL and MongoDB Collections

Relational databases require fixed tables and schemas ahead of time. Document stores like MongoDB organize data into collections of JSON-like documents, which map directly onto the JSON objects our web services already speak.

**By the end of today you can:**

- Explain how a NoSQL document collection differs from a relational table
- Connect a Node.js program to a MongoDB cluster using environment variables
- Evaluate trade-offs between relational joins and document collections

<details><summary>Speaker notes</summary>

This activity sets up the NoSQL assignment. Remind students that MongoDB stores BSON (binary JSON) documents, so records in the same collection do not have to share identical columns - which gives flexibility at the cost of less built-in relational enforcement.

</details>

## Model 1: Unstructured Data Stores

![MongoDB Collections from mongodb.com](https://web.archive.org/web/20210303013947/https://docs.mongodb.com/manual/_images/crud-annotated-collection.bakedsvg.svg)

<iframe src="https://www.billmongan.com/Ursinus-WebMobile/assets/code-viewer.html?zip=https%3A%2F%2Fraw.githubusercontent.com%2FBillJr99%2FUrsinus-WebMobile%2Fgh-pages%2Ffiles%2Freplit%2FMongoDBExample.zip&title=MongoDBExample"
  height="600px"
  width="100%"
  scrolling="yes"
  frameborder="no"
  allowfullscreen="true"
  sandbox="allow-scripts allow-same-origin">
</iframe>

**Do:** Create a cluster at [MongoDB.com](http://mongodb.com) with a database user, allow network access, and copy your connection string from the **Connect** button. Pass the connection string and password via environment variables (as shown in the example comments, never hardcoded), and run `MongoDBExample` against your collection.

**Discuss:**

1. What is the format of the data stored in a NoSQL collection?
2. Do you think you can still look up relational data across a NoSQL collection? Why or why not?
3. How can a NoSQL collection make life easier when your web service already sends and receives JSON between browser and server?

<details><summary>Speaker notes</summary>

For question 2, students will implement cross-collection lookups with $lookup (or multiple queries) in the NoSQL assignment. For question 3, highlight how avoiding object-relational mapping (ORM) translation lets JSON travel from client to Express to MongoDB in the same shape.

</details>
