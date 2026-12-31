---
layout: assignment
permalink: /Assignments/ClientServer
title: "CS471: Web and Mobile Development - Clients and Servers"


info:
  coursenum: CS471
  purpose: "To see how HTTP works on the wire by building a minimal HTTP client and server over raw TCP sockets in Python."
  githubclassroom:
    clonelink: "https://classroom.github.com/a/9dtX1zXH"
  points: 100
  goals:
    - To observe and implement an underlying communications protocol using HTTP
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Divide your rubric score by 21 and multiply by 9 to get your course points. For example, 14 out of 21 earns 6 out of 9 points. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Client plan and start"
        one: "No plan and no client code."
        two: "A plan or partial client (for example, the socket connects), but no request is sent."
        three: "The client connects and sends a GET request, with a plan for reading and printing the response."
      - description: "Server plan and start"
        one: "No plan and no server code."
        two: "A plan, or a server that binds a port but does not answer."
        three: "The server listens and accepts a connection, with a plan for parsing the request and sending the file."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "A question or blocker is described, but not what you tried."
        three: "Specific questions about what is hard, along with what you already tried."
      - description: "On time"
        one: "Not submitted by the first-draft due date."
        two: "Submitted after the first-draft due date but before the final due date."
        three: "Submitted by the first-draft due date."
      - description: "Documented"
        one: "No README and no comments."
        two: "A short README or some comments, without notes on how to run the draft or what remains."
        three: "A README explaining how to run the draft and what is done or remaining, with comments at non-trivial points."
      - description: "Files and organization"
        one: "Files are missing or dumped together, or generated files are committed."
        two: "Required files are present, but the layout is unclear or one extra file is committed."
        three: "Client file, server file, and README in a clear layout, with no generated files, build output, or secrets."
      - description: "Properly named"
        one: "Names are unclear or ignore names this page specifies."
        two: "Some names are descriptive and consistent; others are not."
        three: "Uses every name this page specifies, follows one consistent convention of your choosing elsewhere, and uses clear commit messages."
  rubric:
    - weight: 8
      description: "HTTP client: sends a well-formed GET request"
      preemerging: "Missing, or the client crashes before sending a request."
      beginning: "Connects to a socket, but the request line, Host header, or trailing blank line is malformed."
      progressing: "Sends GET path HTTP/1.1, Host header, and blank line to the host on the command line (port 80 or optional port), but mishandles missing or bad arguments."
      proficient: "Sends GET path HTTP/1.1, Host header, and blank line to the command-line host (port 80 by default, optional custom port) and handles bad arguments cleanly."
    - weight: 6
      description: "HTTP client: reads the entire response"
      preemerging: "Missing, or crashes while reading from the socket."
      beginning: "Reads only one chunk or stops before the server closes the connection."
      progressing: "Reads until the server closes the connection, but mishandles empty responses or decoding errors."
      proficient: "Reads all chunks until the server closes the connection and handles empty or error responses without crashing."
    - weight: 8
      description: "HTTP client: prints headers and body"
      preemerging: "Missing, or prints nothing."
      beginning: "Prints raw text without separating headers from the body."
      progressing: "Separates headers from the body at the first blank line, but misparses header values containing colons or skips the status line."
      proficient: "Prints each header key and value clearly, then prints the full body after the first blank line, including error responses."
    - weight: 8
      description: "HTTP server: listens and accepts connections"
      preemerging: "Missing, or fails to bind and listen."
      beginning: "Binds a port above 1023, but exits after one request or fails to accept connections."
      progressing: "Listens on a port above 1023 and serves sequential requests, but crashes on unexpected disconnects."
      proficient: "Listens on a port above 1023, serves connections one after another, and recovers cleanly from client disconnects."
    - weight: 6
      description: "HTTP server: parses the request"
      preemerging: "Missing, or does not read the incoming request."
      beginning: "Reads bytes from the client, but does not extract the requested path from the request line."
      progressing: "Extracts the second token of the request line as the file path, but crashes on empty or malformed requests."
      proficient: "Reads the request headers, extracts the path from the request line, and handles empty or malformed requests without crashing."
    - weight: 10
      description: "HTTP server: sends a proper response"
      preemerging: "Missing, or never sends an HTTP response."
      beginning: "Sends file data or headers, but omits HTTP/1.1 200 OK, Content-Length, or the blank line."
      progressing: "Returns HTTP/1.1 200 OK, Content-Length, a blank line, and the file bytes for an existing file, but crashes when a file is missing."
      proficient: "Returns HTTP/1.1 200 OK, an accurate Content-Length header, a blank line, and the file bytes, and returns a clean error response (such as 404) when a file is missing."
    - weight: 6
      description: "Testing: client against a real server and your server"
      preemerging: "No evidence of testing."
      beginning: "Tested against only one target (only a public server or only localhost)."
      progressing: "Tested against both a known server and your own server, but browser testing or commands are missing from the README."
      proficient: "Client works against both a known web server and your own server, a browser loads your server at localhost, and the README shows how to run each test."
    - weight: 6
      description: "Written answer: securing the server"
      preemerging: "No answer to the security question in the README."
      beginning: "Answers the question, but does not name a concrete risk or fix."
      progressing: "Names the risk (any readable file on the machine can be served) and one fix, without explaining how to implement or test it."
      proficient: "Names the path-traversal risk, gives a concrete fix (for example, confining paths to one folder and rejecting ..), and explains how to test it."
    - weight: 6
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions with no duplicated blocks and consistent formatting throughout."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that first-draft feedback was read, and the submission does not mention it."
      beginning: "Mentions the feedback, but the final code changes little."
      progressing: "Revises the code based on feedback and includes a short note on what changed."
      proficient: "Responds to first-draft feedback throughout and includes a short reflection in the README on what changed, what did not, and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the assignment locks (10 days after the due date, or the last day of class)."
      beginning: "Submitted two or more days late, before the lock."
      progressing: "Submitted up to one day late."
      proficient: "Submitted by 11:59 PM Eastern on the due date, with final commit and submission both on time."
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in GitHub Classroom, or the grader cannot open the repository."
      beginning: "Wrong repository, work left on a side branch, or broken links in the README."
      progressing: "Submitted on main in your GitHub Classroom repository, with one minor link or setup slip."
      proficient: "Submitted once on main in your GitHub Classroom repository (from the clone link on this page), with all links working."
    - weight: 5
      description: "Documented"
      preemerging: "No README and no comments."
      beginning: "Template or one-line README, with missing or unhelpful comments."
      progressing: "README explains what the client and server do and answers the security question, but omits exact run commands; most non-trivial code is commented."
      proficient: "README has your name at the top, explains how to run both programs, answers the security question, and includes your first-draft reflection; comments explain every non-trivial function."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "Client program, server program, and README.md are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains generated folders, IDE files, or secrets."
      beginning: "Several unneeded files are committed (such as IDE configs, OS files, or old copies)."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no build output, IDE or OS files, duplicate copies, saved server output, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with source, documentation, and test files in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - http

---

## What to Do

Every web browser and web server speaks HTTP over a TCP socket. In this assignment, you build both sides in Python so you can see every byte of an HTTP exchange.

Because this is our first programming assignment, the starter snippets below walk you through the socket setup. You will submit a **first draft** first (client connecting and sending GET, server binding and accepting, plus your questions in the README), then revise for the final submission.

### Part 1: HTTP Client

1. Accept the target host as a command-line argument (and optionally a port, defaulting to `80`, and a URL path, defaulting to `/`).
2. Open a TCP socket and send a well-formed HTTP/1.1 GET request ending with a blank line (`\r\n\r\n`):

   ```text
   GET /index.html HTTP/1.1\r\n
   Host: www.example.com\r\n
   \r\n
   ```

   Use this starter function to connect and send the request:

   ```python
   import socket

   def connect(host, port, url):
       conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP over IPv4
       conn.connect((host, port))
       connstr = "GET " + url + " HTTP/1.1\r\n"
       conn.send(connstr.encode())
       hoststr = "Host: " + host + "\r\n"
       conn.send(hoststr.encode())
       conn.send("Connection: close\r\n".encode())
       conn.send("\r\n".encode())  # blank line ends headers

       return conn  # caller reads the response
   ```

3. Read the entire response until the server closes the connection:

   ```python
   def read_response(conn):
       data = ""
       while True:
           chunk = conn.recv(1024)
           if not chunk:
               break
           data += chunk.decode("utf-8", errors="replace")

       return data
   ```

4. Parse and print the response:
   - Split the response into lines (for example with `data.splitlines()`).
   - Print the status line, then each header line split on the first `:` (`line.split(":", 1)`) so the header name and value print separately.
   - When `len(line.strip()) == 0`, you have reached the blank line separating headers from the body. Print everything after that line as the response body.
5. Test your client against a public HTTP server (such as `example.com` on port `80`) and verify you see both headers and body.

### Part 2: HTTP Server

1. Bind a TCP socket on a port above `1023` (such as `8080` - non-administrators cannot bind ports below `1024`) and accept connections in a loop:

   ```python
   def server(port):
       host = "0.0.0.0"
       sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
       sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
       sock.bind((host, port))
       sock.listen()

       while True:  # accept one connection after another; do new requests have to wait while we process each one?
           conn, addr = sock.accept()
           data = ""
           while "\r\n\r\n" not in data:  # a request can arrive in several chunks; the blank line ends the headers
               chunk = conn.recv(4096)
               if not chunk:
                   break
               data += chunk.decode("utf-8", errors="replace")
           # Process the request and send a response here
           conn.close()
   ```

   A request can arrive in more than one piece (your own client sends it in three), so the loop keeps reading until it sees the blank line that ends the headers. Reading only once can make the server answer too early and close the connection.

2. Parse the incoming request:
   - Split the first line by spaces. The second token is the requested path (for example `/index.html`).
   - Map that path to a local file, open it, and read its contents:

   ```python
   with open(filename, "r", encoding="utf-8") as f:
       response_data = f.read()
   ```

3. Send a valid HTTP/1.1 response with `HTTP/1.1 200 OK`, a `Content-Length` header giving the byte length of the body, a blank line, and the body itself (return a clean `404 Not Found` if the file does not exist):

   ```python
   body_bytes = response_data.encode("utf-8")
   headers = "HTTP/1.1 200 OK\r\nContent-Length: " + str(len(body_bytes)) + "\r\n\r\n"
   conn.sendall(headers.encode("utf-8"))
   conn.sendall(body_bytes)
   ```

4. Test your server two ways:
   - Open `http://localhost:<your-port>/<your-file>` in a web browser.
   - Run your Part 1 HTTP client against `localhost` and `<your-port>` (start the server first, then run the client in a second terminal).

### Part 3: Security Question

Stop your server as soon as you finish testing. We did not secure it, so it should never run on a machine reachable from the Internet without a firewall. Right now, it will happily read any file path on your computer given in the request URL.

In your `README.md`, answer this question: **What might we do to prevent this?** Name the risk, describe a concrete fix, and explain how you would test that your fix works.

## What to Turn In

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your HTTP client program (Python).
2. Your HTTP server program (Python).
3. A `README.md` with your name at the top, exact commands to run both programs, your answer to the Part 3 security question, and (for the final draft) a short note on how you used your first-draft feedback.

Use clear, consistent filenames of your choosing. Do not commit build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), saved server output, or secrets. Add a `.gitignore` so those stay out of the repo.

## How It Is Graded

Your first draft is graded on the 1-to-3 first-draft rubric below. Your final submission is graded on the 100-point rubric below, including how you revised your work from first-draft feedback. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Your client fetches a page from a known web server and prints headers separately from the body.
- [ ] Your server serves a local file to both a browser (`http://localhost:<port>/...`) and your own client.
- [ ] Requesting a missing file returns a clean error response instead of crashing the server.
- [ ] `README.md` has your name, run commands, your answer to the security question, and your first-draft revision note.
- [ ] `git status` is clean and no IDE, OS, or stray output files are committed.
