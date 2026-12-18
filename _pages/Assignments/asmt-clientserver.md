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
    description: "Scored 1 to 3 per row (9 points). Submit by the first-draft due date and use the feedback in your final submission."
    rubric:
      - description: "Client and server working start"
        one: "No plan or working socket code."
        two: "Client connects or server binds, without sending/accepting."
        three: "Client sends GET, server accepts a connection, with plan for parsing/response."
      - description: "Questions for feedback"
        one: "No questions or notes."
        two: "Blocker named without what you tried."
        three: "Specific questions plus what you already tried."
      - description: "On time, documented, and clean repo"
        one: "Late, no README, or extraneous files committed."
        two: "After first-draft date or minor README/layout gaps."
        three: "On time, README explains how to run/status, clean repo."
  rubric:
    - weight: 8
      description: "Client: well-formed GET request"
      preemerging: "Missing or crashes before sending."
      beginning: "Connects, but request line, Host header, or blank line is wrong."
      progressing: "Sends GET/Host/blank line to CLI host (port 80 or custom), mishandles bad args."
      proficient: "Sends valid HTTP/1.1 GET + Host + blank line to CLI host/port and handles bad args."
    - weight: 6
      description: "Client: reads full response"
      preemerging: "Missing or crashes reading."
      beginning: "Reads one chunk only."
      progressing: "Reads until close, crashes on empty/decode errors."
      proficient: "Reads all chunks until close; handles empty or error responses cleanly."
    - weight: 8
      description: "Client: prints headers and body"
      preemerging: "Missing or prints nothing."
      beginning: "Dumps raw text without splitting headers/body."
      progressing: "Splits at blank line, misparses colons in header values."
      proficient: "Prints each header key/value separately, then full body after blank line."
    - weight: 8
      description: "Server: listens and accepts"
      preemerging: "Missing or fails to bind."
      beginning: "Binds port > 1023, exits after one request."
      progressing: "Serves sequential requests, crashes on disconnects."
      proficient: "Listens on port > 1023, serves sequential connections, survives disconnects."
    - weight: 6
      description: "Server: parses request"
      preemerging: "Missing or ignores request."
      beginning: "Reads bytes without extracting path."
      progressing: "Extracts path from request line, crashes on malformed requests."
      proficient: "Parses request line path cleanly and handles empty/malformed requests."
    - weight: 10
      description: "Server: sends HTTP response"
      preemerging: "Missing or no valid HTTP response."
      beginning: "Omits status line, Content-Length, or blank line."
      progressing: "Returns 200 OK + Content-Length + body, crashes on missing file."
      proficient: "Returns 200 OK + accurate Content-Length + body, and 404 for missing files."
    - weight: 6
      description: "Testing against real server and browser"
      preemerging: "No testing evidence."
      beginning: "Tested against only one target."
      progressing: "Tested against both targets, missing browser test or commands."
      proficient: "Client works against a public server and your server; browser loads localhost; documented."
    - weight: 6
      description: "Written answer: securing the server"
      preemerging: "No answer in README."
      beginning: "No concrete risk or fix."
      progressing: "Names risk and fix without how to test."
      proficient: "Names path-traversal risk, concrete fix (e.g., restrict folder, reject ..), and test plan."
    - weight: 6
      description: "Code quality and style"
      preemerging: "Tangled block ignoring formatting."
      beginning: "Long/repeated functions or inconsistent formatting."
      progressing: "Sensible functions with minor style slips."
      proficient: "Short, single-purpose functions, no duplication, consistent style."
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No evidence feedback was used."
      beginning: "Mentions feedback, minimal changes."
      progressing: "Revises from feedback with a brief change note."
      proficient: "Applies feedback throughout with a README reflection on what changed and why."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the 10-day lock (or last class)."
      beginning: "Two or more days late, before lock."
      progressing: "Up to one day late."
      proficient: "Submitted on main by 11:59 PM Eastern on the due date."
    - weight: 6
      description: "Documented"
      preemerging: "No README or comments."
      beginning: "Template README; unhelpful comments."
      progressing: "Answers security question, missing exact run commands or reflection."
      proficient: "README has name, run commands, security answer, and first-draft reflection; key functions commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file or slip."
      proficient: "On main in GitHub Classroom repo: client, server, and README.md."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "Build output, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Only needed files: no IDE/OS files, saved server output, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Unstructured dump of files."
      beginning: "Scattered files or inconsistent formatting."
      progressing: "Clear layout with minor inconsistencies."
      proficient: "Logical layout and consistent formatting throughout."
    - weight: 3
      description: "Properly named"
      preemerging: "Ignores specified names and uses no convention."
      beginning: "Unclear names (x, temp, final2)."
      progressing: "Mostly consistent, descriptive names."
      proficient: "Follows specified names and one consistent, descriptive convention throughout."

tags:
  - http

---

## What to Do

Build both a minimal HTTP client and a minimal HTTP server in Python over raw TCP sockets. Because this is our first assignment, starter snippets are provided below.

### Part 1: HTTP Client

1. Accept the target host from the command line (default port `80`, optional custom port and path `/`).
2. Send an HTTP/1.1 GET request ending with a blank line (`\r\n\r\n`):

   ```python
   import socket

   def connect(host, port, url):
       conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
       conn.connect((host, port))
       conn.send(("GET " + url + " HTTP/1.1\r\n").encode())
       conn.send(("Host: " + host + "\r\n").encode())
       conn.send("Connection: close\r\n\r\n".encode())
       return conn
   ```

3. Read until the server closes the connection:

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

4. Split lines (`data.splitlines()`), print each header key/value (splitting on the first `:`), and after the first blank line (`len(line.strip()) == 0`), print the body. Test against a public server (e.g., `example.com` port `80`).

### Part 2: HTTP Server

1. Bind a port above `1023` (e.g., `8080`) and serve connections sequentially:

   ```python
   def server(port):
       sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
       sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
       sock.bind(("0.0.0.0", port))
       sock.listen()
       while True:  # do new requests wait while we handle the current one?
           conn, addr = sock.accept()
           data = conn.recv(4096).decode("utf-8", errors="replace")
           # parse request, read file, send response
           conn.close()
   ```

2. Take the second space-separated token of the request line as the file path, read the file (`with open(filename, "r", encoding="utf-8") as f:`), and send `HTTP/1.1 200 OK`, `Content-Length`, a blank line, and the file bytes (or `404 Not Found` if missing):

   ```python
   body_bytes = response_data.encode("utf-8")
   headers = "HTTP/1.1 200 OK\r\nContent-Length: " + str(len(body_bytes)) + "\r\n\r\n"
   conn.sendall(headers.encode("utf-8"))
   conn.sendall(body_bytes)
   ```

3. Test your server with both a browser (`http://localhost:<port>/<file>`) and your Part 1 client.

### Part 3: Security Question

Stop your server after testing - it is unsecured and will read any path in the URL. In `README.md`, answer: **What might we do to prevent this?** Name the risk, a concrete fix, and how you would test it.

## What to Turn In

Push to `main` in your GitHub Classroom repo (clone link above): your Python client, Python server, and `README.md` (name, run commands, security answer, and first-draft revision note). Exclude IDE/OS files and saved output via `.gitignore`.

## How It Is Graded

First draft: 9-point rubric below. Final: 100-point rubric below. Matching Proficient in every row earns full credit.

## Self-Check

- [ ] Client prints headers separately from body against a public server and your server
- [ ] Server serves local files to a browser and your client, and returns 404 for missing files
- [ ] `README.md` includes name, run commands, security answer, and first-draft reflection
- [ ] Clean repo with `.gitignore` and no stray output or IDE files
