---
layout: assignment
permalink: /Assignments/ClientServer
title: "CS471: Web and Mobile Development - Clients and Servers"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: "https://classroom.github.com/a/9dtX1zXH"
  points: 100
  goals:
    - To observe and implement an underlying communications protocol using HTTP
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Client plan and start"
        one: "No plan and no client code"
        two: "A plan or part of the client (for example the socket connects) but no request is sent"
        three: "The client connects and sends the GET request, with a plan for reading and printing the response"
      - description: "Server plan and start"
        one: "No plan and no server code"
        two: "A plan, or a server that binds a port but does not answer"
        three: "The server listens and accepts a connection, with a plan for parsing the request and sending the file"
      - description: "Questions for feedback"
        one: "No questions or notes"
        two: "A question or blocker is described, but not what you tried"
        three: "Specific questions about what is hard, with what you already tried"
      - description: "Submitted on time"
        one: "Not submitted by the first-draft due date"
        two: "Submitted after the due date but before the final due date"
        three: "Submitted by the first-draft due date"
      - description: "Documentation"
        one: "No README and no comments"
        two: "A short README or some comments, but no notes on how to run it or what is not done yet"
        three: "A README that says how to run the draft and what is done and not done, with comments at the non-trivial points"
      - description: "Files and organization"
        one: "Files are missing or dumped in one folder, or generated files are committed (for example node_modules)"
        two: "The needed files are present, but the layout is unclear or one extra item is committed"
        three: "The client file, the server file and a README, in a clear layout, with no dependency folders, build output or secrets"
      - description: "Naming"
        one: "Names are unclear or ignore the assignment"
        two: "Some names are descriptive; others are not"
        three: "Files, functions and variables use the assignment's names and the style guide; commit messages say what changed"
  rubric:
    - weight: 8
      description: "HTTP client: sends a well-formed GET request"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the client sends the request line (GET path HTTP/1.1), a Host header and a blank line to the server named on the command line, on port 80 or a port you pass does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the client sends the request line (GET path HTTP/1.1), a Host header and a blank line to the server named on the command line, on port 80 or a port you pass; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the client sends the request line (GET path HTTP/1.1), a Host header and a blank line to the server named on the command line, on port 80 or a port you pass; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "HTTP client: reads the entire response"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the client reads from the socket until the server closes it and holds the whole response does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the client reads from the socket until the server closes it and holds the whole response; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the client reads from the socket until the server closes it and holds the whole response; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "HTTP client: prints headers and body"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the client prints each header and its value separately, then the body after the first blank line does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the client prints each header and its value separately, then the body after the first blank line; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the client prints each header and its value separately, then the body after the first blank line; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "HTTP server: listens and accepts connections"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the server binds to a port above 1023 and accepts one connection after another does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the server binds to a port above 1023 and accepts one connection after another; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the server binds to a port above 1023 and accepts one connection after another; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "HTTP server: parses the request"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the server reads the request headers and takes the second token of the first line as the file path does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the server reads the request headers and takes the second token of the first line as the file path; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the server reads the request headers and takes the second token of the first line as the file path; bad input, empty results and error responses are handled without crashing"
    - weight: 10
      description: "HTTP server: sends a proper response"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the server opens the requested file and returns HTTP/1.1 200 OK, a correct Content-Length header, a blank line and the file data does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the server opens the requested file and returns HTTP/1.1 200 OK, a correct Content-Length header, a blank line and the file data; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the server opens the requested file and returns HTTP/1.1 200 OK, a correct Content-Length header, a blank line and the file data; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Testing: client against browser and against your server"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the client works against a known web server and your server, and a browser loads your server at localhost does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the client works against a known web server and your server, and a browser loads your server at localhost; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the client works against a known web server and your server, and a browser loads your server at localhost; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Written answer: securing the server"
      preemerging: "No answer to the bolded question about preventing the server from reading any path"
      beginning: "An answer is given, but it does not name a concrete risk or fix"
      progressing: "The answer names the risk (any file on the computer can be read) and one fix, without saying how it would be done"
      proficient: "The answer names the risk and a concrete fix (for example restrict requests to one folder and reject paths with ..), and says how you would test it"
    - weight: 6
      description: "Code quality: structure and style guide"
      preemerging: "The code is one tangled block, or it departs sharply from the course style guide throughout"
      beginning: "The code runs, but long functions, repeated code or unclear structure make it hard to read, and the style guide is missed in several places"
      progressing: "The code is split into sensible functions or modules and mostly follows the style guide, with a few slips (for example a long function or inconsistent indentation)"
      proficient: "The code is split into short, single-purpose functions or modules, has no repeated blocks, and follows the style guide throughout"
    - weight: 10
      description: "Use of first-draft feedback"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
    - weight: 4
      description: "Submitted on time"
      preemerging: "Not submitted, or submitted after the deliverable closed (10 days after the due date, and never during finals week)"
      beginning: "Submitted 6 to 10 days after the due date, so 60% to 100% of the late penalty applies"
      progressing: "Submitted 1 to 5 days after the due date, with the 10% per day late penalty applied"
      proficient: "Submitted by the due date, with the final commit and the submission both timestamped on or before it"
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in the required place, or the repository or link cannot be opened by the grader"
      beginning: "Submitted, but with a logistics error such as the wrong repository, work left on a side branch, more than one competing submission, or a broken link in the README"
      progressing: "Submitted correctly in your GitHub Classroom repository for this assignment (the assignment's clone link), with the final work on the main branch, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your GitHub Classroom repository for this assignment (the assignment's clone link), with the final work on the main branch; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers what the client and server do, the answer to the bolded question and the commands to run each, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers what the client and server do, the answer to the bolded question and the commands to run each, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the client program, the server program, and the README with its answers"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords (including saved server output)"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout"
    - weight: 3
      description: "Naming"
      preemerging: "Names do not follow the assignment or the style guide anywhere"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or the names the assignment asks for are not used"
      progressing: "Names are mostly descriptive and consistent; one or two do not match the assignment or style guide"
      proficient: "Files, functions and variables use the names the assignment gives and the style guide's conventions (for example client and server files that say which they are); commit messages say what changed"
tags:
  - http
  
---

In this assignment, you will write an HTTP client and a server.

## Part 1: HTTP Client
Using network sockets, write a program that accepts a command-line argument representing the web server to connect to. You can send an HTTP request to a given server over port 80 (you may use another command line argument for the port, if custom ports are desired).  You should send the following over your socket:

```
GET /index.html HTTP/1.1\r\n
Host: www.google.com\r\n
\r\n
```

The following python program will get you started:

```python
import socket

def connect(host, port, url):
    conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # SOCK_STREAM is a TCP connection over AF_INET, which is IP: TCP/IP
    conn.connect((host, port))
    connstr = "GET " + url + " HTTP/1.1\r\n"
    conn.send(connstr.encode())
    hoststr = "Host: " + host + "\r\n"
    conn.send(hoststr.encode())
    conn.send("\r\n".encode()) # blank line
    
    return conn # so we can read the response later
```

Then, read the entire result and display it on the screen.  To do this, you can read the result from the `conn` object as follows:

```python
def read_response(conn):
    data = ""
    while True:
        chunk = conn.recv(1024)
        if not chunk: 
            break
        data += chunk.decode("utf-8")
        
    return data
```

Test your client by connecting to a known webserver and verify that you receive a response.  Print out each header and value via `data.split()`, which returns an array of lines of text in the response.  If `len(line.strip()) == 0`, you know you've reached a blank line.  Until then, you can split the line on the `:` character to separate the key from the value of each line of the header.  Print those separately, and then print the entire body when you have run out of header lines (in other words, after reaching the first blank line!).

## Part 2: HTTP Server
Similarly, write an HTTP server that listens on a port (non-administrators can't listen on ports below 1024, so you might try port 8080 or something similar).  

To do this, you will first listen on a web port, as follows:

```python
def server(port):
    host = "0.0.0.0" # ourselves
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((host, port))
    sock.listen()
    
    while True: # accept one connection after another; do new requests have to wait while we process each one?
        conn, addr = sock.accept()
        data = ""
        while True:
            chunk = conn.recv(1024)
            if not chunk:
                break
            data += chunk.decode("utf-8")
            
        # Process the request here
```

When you get a request, again read the headers.  You can split the first line of the request by space, and you know that the second token will be the URL (see our HTTP request format above!).  That's going to be a file path on your computer.  You can open that file, read it, and send back the response as a properly formatted HTTP response message.

To read a file in python, you can do the following:

```python
f = open(filename, "r")
for line in f:
  print(line)
```  

To send an HTTP response header `HTTP/1.1 200 OK` followed by a `Content-Length` header indicating the number of bytes in the file we read, followed by the file data itself, over a TCP connection, you can do this:

```python
headers = "HTTP/1.1 200 OK\r\nContent-Length: " + str(len(response_data)) + "\r\n\r\n"
conn.sendall(headers)
conn.sendall(response_data)
conn.sendall("\r\n")
```

Test your server by running a web browser and accessing `http://localhost:<your port number>`.  In addition, test your client against your server (run the server first, then run the client!).

Note: please terminate the server as soon as you are finished with it.  We did not take action to secure this server and so it should not run on a computer that is connected to the Internet without a firewall blocking incoming connections!  For example, it will happily read any file path on your computer given as the HTTP request URL.  What might we do to prevent this?

## What to Turn In

Submit your work in your GitHub Classroom repository for this assignment (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your HTTP client program (Python).
2. Your HTTP server program (Python).
3. A `README.md` that explains how to install and run your work, with your name at the top.

Name files as the assignment asks and as the course style guide describes; where it names none, use short descriptive names such as `<assignment>-<lastname>` for any extra document you add. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
