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
      beginning: "Answers only one of the two questions."
      progressing: "Both answered, one incomplete or uncited."
      proficient: "Both answered accurately in README with script line citations."
    - weight: 6
      description: "Step 1: extra animal added"
      preemerging: "Missing or chart fails."
      beginning: "Edited script, no new animal appears."
      progressing: "Extra animal renders with minor label slip."
      proficient: "Different animal with chosen value renders cleanly."
    - weight: 12
      description: "Step 2: GET COVID Tracking API"
      preemerging: "Missing or no request sent."
      beginning: "Requests without parsing JSON or logging."
      progressing: "Fetches, parses with JSON.parse, and logs; mishandles errors."
      proficient: "Fetches daily states JSON, parses, logs, and handles errors cleanly."
    - weight: 14
      description: "Step 2: xarr and yarr for one state"
      preemerging: "Missing or empty arrays."
      beginning: "Does not filter to one state."
      progressing: "Filters one state into xarr/yarr, minor null-count slips."
      proficient: "Builds xarr (dates) and yarr (positives) cleanly for one state."
    - weight: 8
      description: "Step 2: dates formatted yyyy-mm-dd"
      preemerging: "Dates left as yyyymmdd."
      beginning: "Produces invalid date strings."
      progressing: "Converts with substring, minor edge slips."
      proficient: "Converts every yyyymmdd date cleanly to yyyy-mm-dd."
    - weight: 14
      description: "Step 3: line plot in plotly-div"
      preemerging: "No plot renders."
      beginning: "Wrong chart type or missing layout."
      progressing: "Renders in plotly-div with outdated x-axis range."
      proficient: "Renders line plot in plotly-div with updated x-axis range."
    - weight: 6
      description: "Step 3: accurate values and labels"
      preemerging: "Values mismatch API data."
      beginning: "Missing or wrong title/axes/trace name."
      progressing: "Values match, one minor label slip."
      proficient: "Plotted counts match API data with clear title, axes, and trace name."
    - weight: 6
      description: "Code quality and style"
      preemerging: "Tangled block ignoring formatting."
      beginning: "Long/repeated functions or inconsistent formatting."
      progressing: "Sensible functions with minor style slips."
      proficient: "Short, single-purpose functions, no duplication, consistent style."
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
      progressing: "Has Step 1 answers and state, omits how to open page."
      proficient: "README has name, Step 1 answers, state plotted, and how to open page; key code commented."
    - weight: 6
      description: "All required files included"
      preemerging: "Repo unreachable or most files missing."
      beginning: "Wrong repo, side branch, or missing files."
      progressing: "On main in GitHub Classroom, one missing file."
      proficient: "On main in GitHub Classroom repo: HTML, script, README (Step 1 answers), and plot screenshot."
    - weight: 4
      description: "Nothing extraneous"
      preemerging: "node_modules, IDE files, or secrets committed."
      beginning: "Several unneeded files committed."
      progressing: "One stray or duplicate file."
      proficient: "Clean repo: no node_modules, IDE/OS files, duplicate copies, or secrets."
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
  - restclient

---

## What to Do

1. **Plot.ly tutorial:** Run [this Plot.ly example](https://chart-studio.plotly.com/~PlotBot/880.js) in an HTML page (uncomment HTML, put JS inside `<script>`). Add one extra animal to a trace, and answer in `README.md` (citing lines):
   - **What makes Plot.ly generate a bar chart here?**
   - **How did the plot "know" to render in the `plotly-div` HTML `div` element?**
2. **Fetch COVID data:** Send a browser [HTTP GET request](https://www.w3schools.com/xml/xml_http.asp) to `https://api.covidtracking.com/v1/states/daily.json` (preview with `curl --silent 'https://api.covidtracking.com/v1/states/daily.json' | jq '.[] | select(.state == "PA")'`), parse with `JSON.parse(xhttp.responseText)`, and log it to the console. Filter to one state (e.g., `PA`) into `xarr` (dates) and `yarr` (`positive`), converting `yyyymmdd` to `yyyy-mm-dd`:

   ```javascript
   var dt = row['date'].toString(10);
   dt = dt.substring(0, 4) + "-" + dt.substring(4, 6) + "-" + dt.substring(6, 8);
   ```

3. **Render the chart:** Plot `xarr` and `yarr` in `plotly-div` (update the end epoch ms in `range` via [currentmillis.com](https://currentmillis.com/)):

   ```javascript
   trace = {
     uid: 'abc123',
     line: { color: 'rgb(255, 127, 14)', shape: 'spline', width: 3 },
     mode: 'lines',
     name: "PA COVID Positives",
     type: 'scatter',
     x: xarr,
     y: yarr
   };

   layout = {
     title: 'COVID Daily Positives',
     width: 1024,
     height: 768,
     xaxis: { type: 'date', title: 'Date', range: [1583020800000, 1598918400000], showgrid: false, autorange: false, tickformat: '' },
     yaxis: { type: 'linear', title: 'Count', autorange: false, range: [0, 300000], gridcolor: 'rgb(208, 208, 208)', ticksuffix: '  ' },
     plot_bgcolor: 'rgb(242, 242, 242)',
     paper_bgcolor: 'rgb(242, 242, 242)'
   };

   Plotly.plot('plotly-div', { data: [trace], layout: layout });
   ```

4. **Optional extra credit (not required):**
   - **Choropleth (+10 pts):** Shade states by current cases using a [Plot.ly USA Choropleth Map](https://plotly.com/javascript/choropleth-maps/#usa-choropleth-map) with parallel `locations`/`z` arrays or [this CSV](https://api.covidtracking.com/v1/states/current.csv).
   - **All states (+10 pts):** Store per-state `xarr`/`yarr` in a dictionary and push one trace per state into `data`.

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

Push to `main` in your GitHub Classroom repo (clone link above): HTML page, JS script, plot screenshot, and `README.md` (name, Step 1 answers, state plotted, how to open the page). Exclude IDE/OS files via `.gitignore`.

## How It Is Graded

Matching Proficient in every rubric row below earns full credit; extra credit is optional.

## Self-Check

- [ ] Step 1 questions answered with line citations; extra animal renders
- [ ] `daily.json` parsed, filtered to one state, dates formatted `yyyy-mm-dd`
- [ ] Line plot renders in `plotly-div` with accurate labels; screenshot committed
