# Slip 01 – AngularJS directives + asynchronous file reading

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. AngularJS addition using ng-init, ng-model and ng-bind; demonstrate ng-show, ng-disabled and ng-click.**

Save as `q1-angularjs.html` and open it in a browser. Internet is needed once to load the AngularJS CDN.

```html
<!DOCTYPE html>
<html ng-app>
<head>
  <title>AngularJS Directives</title>
  <script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script>
</head>
<body ng-init="a=10; b=20; show=false">
  <h2>Addition</h2>
  <input type="number" ng-model="a">
  <input type="number" ng-model="b">
  <p>Answer: <span ng-bind="a+b"></span></p>
  <button ng-click="show=true" ng-disabled="a==0">Show Message</button>
  <p ng-show="show">Button clicked!</p>
</body>
</html>
```

**Output:** Enter two numbers; their sum appears. Click the button to show the message. The button is disabled when a is zero.

## Question 2

**Q2. Read multiple files asynchronously using Promises and async/await.**

Save as `q2-read-files.js`. This complete program creates two sample files and reads both asynchronously.

```javascript
const fs = require('fs/promises');

async function readFiles() {
  await fs.writeFile('one.txt', 'Hello from file one');
  await fs.writeFile('two.txt', 'Hello from file two');

  try {
    const first = await fs.readFile('one.txt', 'utf8');
    const second = await fs.readFile('two.txt', 'utf8');
    console.log(first);
    console.log(second);
  } catch (error) {
    console.log('Error:', error.message);
  }
}

readFiles();
```

**Run:** Install Node.js, open this folder in VS Code, open Terminal and type `node q2-read-files.js`.

**Output:** The two file messages appear in the terminal.

## Quick run guide

Q1: Save as q1-angularjs.html and double-click the file to open in Firefox/Chrome. Q2: Install Node.js, open the folder in VS Code, Terminal → New Terminal, run `node q2-read-files.js`.

## Common viva questions

1. **What is AngularJS?** A JavaScript framework for building dynamic web pages.
2. **What is Angular?** A TypeScript-based framework for building web applications.
3. **What is Node.js?** A runtime that runs JavaScript outside the browser.
4. **What is Express.js?** A web framework built on Node.js.
5. **What is middleware?** A function that runs between a request and a response.
6. **What is an API?** A way for applications to communicate.
7. **What is GET?** It reads or retrieves data.
8. **What is POST?** It creates or sends new data.
9. **What is PUT?** It updates existing data.
10. **What is npm?** Node Package Manager; it installs JavaScript packages.

## Notes

- Install Node.js LTS and VS Code before starting.
- Angular CLI: `npm install -g @angular/cli`.
- Express projects: run `npm init -y` and `npm install express` inside the project folder.
- Keep the terminal open while a server is running. Press `Ctrl + C` to stop it.
- AngularJS examples use the AngularJS CDN and need internet to load the library. Angular HttpClient examples need internet to fetch the sample API.
- Express POST/PUT requests can be tested with the Thunder Client VS Code extension or Postman.
