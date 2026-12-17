---
layout: assignment
permalink: /Labs/COVIDPlotlyBrowser
title: "Web and Mobile Development: COVID Plot.ly Browser Client"


info:
  coursenum: CS471
  githubclassroom:
    clonelink: https://classroom.github.com/a/ZLKU7ftG
  points: 100
  goals:
    - To invoke a RESTful web service using the web browser
    - To use JavaScript to manipulate web page elements dynamically
  rubric:
    - weight: 8
      description: "Step 1: tutorial questions answered"
      preemerging: "No answers"
      beginning: "One of the two questions (what makes plot.ly draw a bar chart, how the plot knew to render in plotly-div) is answered"
      progressing: "Both are answered, but one is incomplete or wrong"
      proficient: "Both are answered correctly in the README, citing the lines of the script"
    - weight: 6
      description: "Step 1: a different animal added to a trace"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the sample plot shows an extra animal with a value you chose does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the sample plot shows an extra animal with a value you chose; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the sample plot shows an extra animal with a value you chose; bad input, empty results and error responses are handled without crashing"
    - weight: 12
      description: "Step 2: GET request to the COVID Tracking API"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the page requests the daily states JSON, parses it with JSON.parse and logs it to the browser console does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the page requests the daily states JSON, parses it with JSON.parse and logs it to the browser console; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the page requests the daily states JSON, parses it with JSON.parse and logs it to the browser console; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Step 2: xarr and yarr built for one state"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the arrays xarr (dates) and yarr (positive counts) hold only the records for the state you chose, such as PA does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the arrays xarr (dates) and yarr (positive counts) hold only the records for the state you chose, such as PA; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the arrays xarr (dates) and yarr (positive counts) hold only the records for the state you chose, such as PA; bad input, empty results and error responses are handled without crashing"
    - weight: 8
      description: "Step 2: dates converted to yyyy-mm-dd"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: each yyyymmdd date is converted with substring to the yyyy-mm-dd form plot.ly expects does not happen, or happens incorrectly"
      progressing: "Met on the basic case: each yyyymmdd date is converted with substring to the yyyy-mm-dd form plot.ly expects; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: each yyyymmdd date is converted with substring to the yyyy-mm-dd form plot.ly expects; bad input, empty results and error responses are handled without crashing"
    - weight: 14
      description: "Step 3: plot rendered in plotly-div"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: a line plot with the trace and layout appears in the plotly-div element, with the x axis range running to the current date does not happen, or happens incorrectly"
      progressing: "Met on the basic case: a line plot with the trace and layout appears in the plotly-div element, with the x axis range running to the current date; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: a line plot with the trace and layout appears in the plotly-div element, with the x axis range running to the current date; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Step 3: plot values and labels are correct"
      preemerging: "Missing, or the program crashes or will not start before it reaches this requirement"
      beginning: "Attempted, but the requirement is not met on the basic case: the plotted counts match the API data and the title, axis labels and trace name read correctly does not happen, or happens incorrectly"
      progressing: "Met on the basic case: the plotted counts match the API data and the title, axis labels and trace name read correctly; an edge case (bad input, an empty result or an error response) is mishandled or untested"
      proficient: "Met on the basic case and the edge cases: the plotted counts match the API data and the title, axis labels and trace name read correctly; bad input, empty results and error responses are handled without crashing"
    - weight: 6
      description: "Code quality: structure and style guide"
      preemerging: "The code is one tangled block, or it departs sharply from the course style guide throughout"
      beginning: "The code runs, but long functions, repeated code or unclear structure make it hard to read, and the style guide is missed in several places"
      progressing: "The code is split into sensible functions or modules and mostly follows the style guide, with a few slips (for example a long function or inconsistent indentation)"
      proficient: "The code is split into short, single-purpose functions or modules, has no repeated blocks, and follows the style guide throughout"
    - weight: 4
      description: "Submitted on time"
      preemerging: "Not submitted, or submitted after the deliverable closed (10 days after the due date, and never during finals week)"
      beginning: "Submitted 6 to 10 days after the due date, so 60% to 100% of the late penalty applies"
      progressing: "Submitted 1 to 5 days after the due date, with the 10% per day late penalty applied"
      proficient: "Submitted by the due date, with the final commit and the submission both timestamped on or before it"
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in the required place, or the repository or link cannot be opened by the grader"
      beginning: "Submitted, but with a logistics error such as the wrong repository, work left on a side branch, or a broken link in the README"
      progressing: "Submitted correctly in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch, with one small slip (for example one link that needs fixing)"
      proficient: "Submitted once, correctly, in your GitHub Classroom repository for this lab (the lab's clone link), with the final work on the main branch; every required link opens without asking for a login, and nothing is left on a side branch"
    - weight: 5
      description: "Documentation"
      preemerging: "No README and no comments"
      beginning: "A README exists but is a template or a single line, and comments are missing or restate the code line by line"
      progressing: "The README covers your answers to the Step 1 questions, the state you plotted and how to open the page, but leaves out how to install and run it; comments explain most non-trivial code"
      proficient: "The README covers your answers to the Step 1 questions, the state you plotted and how to open the page, and gives the exact commands to install and run; comments and docstrings explain every non-trivial function and decision"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, or the submission does not open"
      beginning: "Several required files are missing or will not open"
      progressing: "One required file is missing or will not open"
      proficient: "Every required file is present and opens: the HTML page and script, the README with the Step 1 answers and a screenshot of your plot"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is full of generated or private material (dependency folders, build output, IDE or OS files, keys or passwords)"
      beginning: "Several unneeded items are committed, such as a dependency folder, IDE or OS files, or old copies of the work"
      progressing: "One unneeded item is committed (for example a stray file or a duplicate copy)"
      proficient: "Only needed files are committed: no dependency folders (node_modules), no build output, no IDE or OS files, no old or duplicate copies, and no keys, tokens or passwords"
    - weight: 3
      description: "Organization"
      preemerging: "Files are dumped in one folder with no structure, or cannot be told apart"
      beginning: "Some structure exists, but related files are scattered or formatting varies from file to file"
      progressing: "A clear folder layout with one or two inconsistencies"
      proficient: "A clear, logical folder layout, with source, documentation and supporting files in separate, predictable places, and consistent formatting throughout"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention"
      beginning: "Many files, functions or variables have unclear or inconsistent names (for example x, temp, final2), or names the assignment specifies are not used"
      progressing: "Uses the names the assignment specifies, and a mostly consistent convention elsewhere; one or two names are unclear or inconsistent"
      proficient: "Uses every name the assignment specifies; everything else follows a reasonable convention of your choosing, applied consistently, with names that say what each file, function and variable is for; no particular convention is required"

tags:
  - restclient
  
---

In this lab, you will use the [plot.ly](http://plot.ly) service to generate a graphical plot that will be fed back to your browser as an image, as if you had loaded it statically from a web server.  Specifically, we will download current COVID positivity data across the United States to generate the graph.

## Step 1: A plot.ly Tutorial
First, deploy [this tutorial](https://chart-studio.plotly.com/~PlotBot/880.js) in [repl.it](http://repl.it) to test out the plot.ly service.  You can save your file as a `html` webpage, uncomment the HTML code, and place the provided JavaScript where specified inside the `<script>` tag.  When you open the webpage, you should see a sample plot with two traces.  Inspect the JavaScript source code, specifically:

- What makes plot.ly generate a bar chart here?
- How did the plot "know" to render in the `plotly-div` HTML `div` element?
- Add a different animal to one or both of the traces, with a value of your choice.

## Step 2: Downloading COVID Data
In the `<script>` section, [make an HTTP GET request](https://www.w3schools.com/xml/xml_http.asp) to the [COVID Tracking API](https://covidtracking.com/data/api).  For now, you can `console.log()` the text returned, so that it prints to the browser console window.  Specifically, you will use this endpoint: [https://api.covidtracking.com/v1/states/daily.json](https://api.covidtracking.com/v1/states/daily.json).  

You can try out this API from the console using curl as follows (this example filters out only those objects whose state is PA):

`curl --silent 'https://api.covidtracking.com/v1/states/daily.json' | jq '.[] | select(.state == "PA")'`

Create two arrays for your plot: the `date` and the `positive` field (for the count of positive cases on that date).  For simplicity, only add those records whose `state` is a particular state, like PA.  You can obtain a JSON object (an array that you can iterate) as follows: `var responseObj = JSON.parse(xhttp.responseText);`.

Note that plot.ly expects dates to be in the form `yyyy-mm-dd`, while this data reports the date in `yyyymmdd` format.  Using the `str.substring` method, convert your date to the proper format.  You can read the date and convert it to a string like this: 

```java
var dt = row['date'].toString(10);
dt = dt.substring(0, 4) + "-" + dt.substring(4, 6) + "-" + dt.substring(6, 8);
```

## Step 3: Plotting COVID Data
Name your two arrays `xarr` and `yarr` for your dates and positive test counts, respectively.  You can use the following layout to plot your values in plot.ly.  Feel free to create your own layout; however, I have provided this one here so that you do not have to manually configure all the settings.  Visit [this page](https://currentmillis.com/) to get the current time in milliseconds since the epoch, which you can use to populate your x-axis `range` variable to plot to the current date.

```javascript
trace = {
    uid: 'abc123',
    line: {
      color: 'rgb(255, 127, 14)', 
      shape: 'spline', 
      width: 3
    },  
    mode: 'lines', 
    name: "PA COVID Positives",
    type: 'scatter', 
    x: xarr,
    y: yarr
};

layout = {
  title: 'COVID Daily Positives', 
  width: 1024, 
  xaxis: {
    type: 'date', 
    title: 'Date', 
    range: [1583020800000, 1598918400000], // 3/1/2020 to 9/1/2020 in epoch milliseconds (https://www.epochconverter.com/); change these to your desired date - for example, you can change the second parameter to the current time in milliseconds from the epoch by visiting here (https://currentmillis.com/)
    showgrid: false, 
    autorange: false, 
    tickformat: ''
  }, 
  yaxis: {
    type: 'linear', 
    title: 'Count', 
    autorange: false,
    range: [0, 300000],
    gridcolor: 'rgb(208, 208, 208)', 
    ticksuffix: '  '
  }, 
  height: 768, 
  legend: {
    x: -0.24796901053454015, 
    y: 0.9713068181818182, 
    bgcolor: 'rgba(242, 242, 242, 0)', 
    traceorder: 'reversed'
  }, 
  autosize: false, 
  annotations: [
    {
      ax: -246, 
      ay: -164, 
      font: {
        size: 14, 
        color: 'rgb(129, 129, 126)'
      }, 
      text: 'Count', 
      arrowcolor: 'rgba(68, 68, 68, 0)'
    }
  ], 
  plot_bgcolor: 'rgb(242, 242, 242)', 
  paper_bgcolor: 'rgb(242, 242, 242)'            
};

data = [trace];

Plotly.plot('plotly-div', {
  data: data,
  layout: layout
}); 
```

## Extra Credit 1 (10 Points): Choropleth Graph
Finally, create a [Choropleth Graph](https://plotly.com/javascript/choropleth-maps/#usa-choropleth-map) that shades the states according to their most recent total case counts.  Notice that the example loads a [csv file of data](https://raw.githubusercontent.com/plotly/datasets/master/2011_us_ag_exports.csv); however, you can continue to generate the data arrays as you have done before.  `locations` is an array of two-letter state codes, and `z` is a parallel array of the value you're plotting.  

### Generating a Choropleth Graph using CSV Data

You may have noticed that the example code can load a CSV file directly.  Modify that initial example to load [this CSV](https://api.covidtracking.com/v1/states/current.csv) to plot total cases by state.

## Extra Credit 2 (10 Points): Modify Step 3 for All States
Create a dictionary of `xarr` and `yarr` arrays, with the state as the key.  Notice that the `data` variable in Step 3 is actually an array of `trace`s.  Append all count data to that appropriate state key array, and then create an array of `trace` dictionaries, which you will `push` to the `data` array.  You can comment out the `data = [trace];` line in Step 3, since you'll be creating it yourself.  Now, you'll have every state plotted together.  An example is provided below, along with a reference regarding using arrays and dictionary structures in JavaScript.

![Example COVID Plot with plot.ly](../images/lab-covidplotlybrowser/covid-plotly.png)

<!-- run: id=webmobile-lab-covidplotlybrowser-1 viz=plain -->
```javascript
var dict = {};
dict['key'] = 'value';
dict['arr'] = [];         // you can append to this
dict['arr'].push(5);      // like any other array!
dict['key']['arr1'] = []; // here is another one
dict['key']['arr2'] = []; // and another one

for(var key in dict) { // you can iterate the dict!
    console.log(key + ": " + dict[key]);
}
```
[Visualize this example](https://billjr99.github.io/Ursinus-WebMobile/viz/#webmobile-lab-covidplotlybrowser-1) <!-- code-viz link -->

## What to Turn In

Submit your work in your GitHub Classroom repository for this lab (the clone link is on this page), with the final work on the `main` branch. Put these files in the repository:

1. Your HTML page and script.
2. A screenshot of your plot, in your `README.md`.
3. Your answers to the Step 1 questions, in your `README.md`.
4. A `README.md` that explains how to install and run your work, with your name at the top.

Use the file names this page gives; otherwise name files clearly and use the same convention throughout. Do not include `node_modules`, build output, IDE or operating system files (such as `.idea`, `.vscode` or `.DS_Store`), old copies of your work, or any keys, tokens or passwords. Add a `.gitignore` so these stay out of the repository.
