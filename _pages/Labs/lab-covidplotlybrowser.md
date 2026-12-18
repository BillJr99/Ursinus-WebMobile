---
layout: assignment
permalink: /Labs/COVIDPlotlyBrowser
title: "Web and Mobile Development: COVID Plot.ly Browser Client"


info:
  coursenum: CS471
  purpose: "To fetch public COVID JSON directly from the browser, format the dates in JavaScript, and render a Plot.ly line chart."
  githubclassroom:
    clonelink: https://classroom.github.com/a/ZLKU7ftG
  points: 100
  goals:
    - To invoke a RESTful web service using the web browser
    - To use JavaScript to manipulate web page elements dynamically
  rubric:
    - weight: 8
      description: "Step 1: tutorial questions answered"
      preemerging: "No answers."
      beginning: "Answers only one of the two questions (what makes Plot.ly draw a bar chart, and how the plot knew to render in plotly-div)."
      progressing: "Answers both questions, with one incomplete or wrong."
      proficient: "Answers both questions accurately in the README, citing the relevant lines of the script."
    - weight: 6
      description: "Step 1: extra animal added to a trace"
      preemerging: "Missing, or the page fails to render."
      beginning: "Edits the script, but no new animal appears on the chart."
      progressing: "Adds an extra animal to a trace, with a minor label or display slip."
      proficient: "Adds a different animal with a chosen value to one or both traces and renders cleanly."
    - weight: 12
      description: "Step 2: GET request to the COVID Tracking API"
      preemerging: "Missing, or never sends the request."
      beginning: "Sends a request, but does not parse the JSON or log the result."
      progressing: "Fetches the daily states JSON, parses it with JSON.parse, and logs it on normal responses, but mishandles errors."
      proficient: "Fetches the daily states JSON, parses it with JSON.parse, logs it to the console, and handles network or parse errors cleanly."
    - weight: 14
      description: "Step 2: xarr and yarr built for one state"
      preemerging: "Missing, or arrays are empty."
      beginning: "Builds arrays without filtering to one state."
      progressing: "Filters to one chosen state (such as PA) into xarr (dates) and yarr (positive counts), with minor missing-value issues."
      proficient: "Builds xarr and yarr cleanly for one chosen state (such as PA), handling missing or null positive counts without crashing."
    - weight: 8
      description: "Step 2: dates converted to yyyy-mm-dd"
      preemerging: "Dates are left in yyyymmdd format or missing."
      beginning: "Attempts date formatting, but produces invalid yyyy-mm-dd strings."
      progressing: "Converts yyyymmdd dates to yyyy-mm-dd using substring, with minor edge-case slips."
      proficient: "Converts every yyyymmdd date cleanly to yyyy-mm-dd for Plot.ly."
    - weight: 14
      description: "Step 3: plot rendered in plotly-div"
      preemerging: "No plot renders."
      beginning: "Plot renders, but uses the wrong chart type or missing layout."
      progressing: "Renders a line plot in plotly-div, but leaves the x-axis range outdated."
      proficient: "Renders a line plot in plotly-div with trace and layout configured and the x-axis range updated to the desired end date."
    - weight: 6
      description: "Step 3: plot values and labels are correct"
      preemerging: "Plotted values do not match the API data."
      beginning: "Values appear, but title, axis labels, or trace name are missing or wrong."
      progressing: "Plotted values match the API data with one minor label slip."
      proficient: "Plotted counts match the API data and the title, axis labels, and trace name are accurate and clear."
    - weight: 6
      description: "Code quality: structure and style"
      preemerging: "One tangled block of code that ignores readability and formatting."
      beginning: "Runs, but long functions, repeated code, or inconsistent formatting make it hard to read."
      progressing: "Split into sensible functions with mostly consistent formatting and a few minor slips."
      proficient: "Split into short, single-purpose functions with no duplicated blocks and consistent formatting throughout."
    - weight: 4
      description: "On time"
      preemerging: "Not submitted before the lab locks (10 days after the due date, or the last day of class)."
      beginning: "Submitted two or more days late, before the lock."
      progressing: "Submitted up to one day late."
      proficient: "Submitted by 11:59 PM Eastern on the due date, with final commit and submission both on time."
    - weight: 4
      description: "Submission logistics"
      preemerging: "Nothing arrives in GitHub Classroom, or the grader cannot open the repository."
      beginning: "Wrong repository, work left on a side branch, or broken links in the README."
      progressing: "Submitted on main in your GitHub Classroom repository, with one minor link or setup slip."
      proficient: "Submitted once on main in your GitHub Classroom repository (from the clone link on this page), with all links opening without a login."
    - weight: 5
      description: "Documented"
      preemerging: "No README and no comments."
      beginning: "Template or one-line README, with missing or unhelpful comments."
      progressing: "README includes your Step 1 answers and chosen state, but omits how to open/run the page; most non-trivial code is commented."
      proficient: "README has your name at the top, answers both Step 1 questions, names the state plotted, and explains how to open/run the page; comments explain non-trivial code."
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing or will not open."
      beginning: "Several required files are missing."
      progressing: "One required file is missing."
      proficient: "HTML page, script, README.md (with Step 1 answers), and a screenshot of your plot are all present and open cleanly."
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "Repository contains node_modules, build output, IDE files, or secrets."
      beginning: "Several unneeded files are committed."
      progressing: "One stray or duplicate file is committed."
      proficient: "Only needed files are committed: no node_modules, build output, IDE or OS files, duplicate copies, or secrets."
    - weight: 3
      description: "Well organized"
      preemerging: "Files are dumped together with no clear structure."
      beginning: "Some structure exists, but related files are scattered or formatting varies."
      progressing: "Clear layout with one or two inconsistencies."
      proficient: "Logical folder layout with HTML, scripts, screenshot, and documentation in predictable places and consistent formatting."
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore what this page specifies and follow no consistent convention."
      beginning: "Several files, functions, or variables have unclear or inconsistent names (such as x, temp, final2)."
      progressing: "Uses every name this page specifies and a mostly consistent convention elsewhere, with one or two unclear names."
      proficient: "Uses every name this page specifies; everything else follows one consistent, descriptive convention of your choosing."

tags:
  - restclient

---

## What to Do

In this lab, you fetch daily COVID positivity data in the browser and plot it with [Plot.ly](http://plot.ly).

### Step 1: Run the Plot.ly Tutorial

1. Deploy [this Plot.ly tutorial](https://chart-studio.plotly.com/~PlotBot/880.js) in an HTML page (for example on [repl.it](http://repl.it) or locally). Uncomment the HTML markup and place the JavaScript inside the `<script>` tag.
2. Open the page and verify you see a bar chart with two traces.
3. Inspect the JavaScript and answer these two questions in your `README.md` (citing the relevant lines):
   - **What makes Plot.ly generate a bar chart here?**
   - **How did the plot "know" to render in the `plotly-div` HTML `div` element?**
4. Add a different animal with a value of your choice to one or both traces, and confirm it renders.

### Step 2: Fetch and Format COVID Data

1. In your `<script>` section, [make an HTTP GET request](https://www.w3schools.com/xml/xml_http.asp) to the [COVID Tracking API](https://covidtracking.com/data/api) endpoint:
   `https://api.covidtracking.com/v1/states/daily.json`
   (You can preview PA records from a terminal with:
   `curl --silent 'https://api.covidtracking.com/v1/states/daily.json' | jq '.[] | select(.state == "PA")'`)
2. Parse the response with `var responseObj = JSON.parse(xhttp.responseText);` and log it to the browser console with `console.log()` to inspect its fields.
3. Filter the records to a single state (such as `PA`) and build two parallel arrays: `xarr` for dates and `yarr` for `positive` counts.
4. Plot.ly expects dates as `yyyy-mm-dd`, while the API returns `yyyymmdd`. Convert each date with `substring`:

   ```javascript
   var dt = row['date'].toString(10);
   dt = dt.substring(0, 4) + "-" + dt.substring(4, 6) + "-" + dt.substring(6, 8);
   ```

### Step 3: Render the Line Plot

Plot `xarr` and `yarr` inside `plotly-div`. You may write your own layout or adapt the starter below (update the second `range` timestamp using [currentmillis.com](https://currentmillis.com/) so the x-axis covers the full date range you want):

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

### Optional Extra Credit

Neither extra-credit item is required for full credit on the lab.

1. **Choropleth Map (+10 points):** Build a [Plot.ly USA Choropleth Map](https://plotly.com/javascript/choropleth-maps/#usa-choropleth-map) shading each state by its most recent total case count. The example loads a [CSV file of data](https://raw.githubusercontent.com/plotly/datasets/master/2011_us_ag_exports.csv), but you can keep building the data arrays as you did in Step 2: `locations` is an array of two-letter state codes, and `z` is a parallel array of the value you plot. Alternatively, modify that example to load [this CSV](https://api.covidtracking.com/v1/states/current.csv) and plot total cases by state.
2. **Plot All States (+10 points):** The `data` variable in Step 3 is an array of `trace` objects, so you can plot many traces at once. Store `xarr` and `yarr` per state in a JavaScript dictionary keyed by state code, build one `trace` object per state, and `push` each trace into `data`. Comment out the `data = [trace];` line, since you now build `data` yourself. The picture below shows the result, and the code after it shows how to use a dictionary of arrays in JavaScript.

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

Submit your work on the `main` branch of your GitHub Classroom repository (use the clone link at the top of this page):

1. Your HTML page and JavaScript file(s).
2. A screenshot of your rendered plot, linked or shown in `README.md`.
3. `README.md` with your name at the top, your answers to the two Step 1 questions, the state you plotted, and how to open and run your page.

Keep `node_modules`, build output, IDE or OS files (`.idea`, `.vscode`, `.DS_Store`), and secrets out of the repository with a `.gitignore`.

## How It Is Graded

The rubric below checks your Step 1 answers and extra animal, fetching and parsing the COVID JSON, building `xarr` and `yarr` with `yyyy-mm-dd` dates, rendering the plot in `plotly-div` with accurate labels, and clean submission on time. Extra credit items are optional. Matching the Proficient column in every row earns full credit.

## Self-Check

Before you push your final commit, verify:

- [ ] Both Step 1 questions are answered in `README.md` with line citations, and your extra animal renders in the tutorial chart.
- [ ] Your page fetches `daily.json`, parses it, filters to one state, and converts every date to `yyyy-mm-dd`.
- [ ] The line chart renders cleanly inside `plotly-div` with accurate title, axis labels, and trace name.
- [ ] A screenshot of your plot is committed and referenced in `README.md`.
- [ ] `README.md` has your name and instructions to open the page.
