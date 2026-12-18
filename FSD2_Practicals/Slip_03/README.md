# Slip 03 – AngularJS games list + find company with workforce above 30

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Display games on button click using ng-click; demonstrate ng-init and ng-bind.**

Save as `q1-games.html`.

```html
<!DOCTYPE html>
<html ng-app>
<head>
  <title>Games</title>
  <script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script>
</head>
<body ng-init="games=['Cricket','Football','Hockey']; show=false">
  <h2>Game List</h2>
  <button ng-click="show=true">Show Games</button>
  <p ng-bind="games.length + ' games available'"></p>
  <ul ng-show="show">
    <li ng-repeat="g in games">{{g}}</li>
  </ul>
</body>
</html>
```

**Output:** Click Show Games to display Cricket, Football and Hockey.

## Question 2

**Q2. Find a company whose workforce is greater than 30 using Array.find().**

Save as `q2-find-company.js`.

```javascript
const companies = [
  { id: 1, name: 'ABC Ltd', workforce: 20 },
  { id: 2, name: 'XYZ Ltd', workforce: 50 },
  { id: 3, name: 'PQR Ltd', workforce: 15 }
];

const result = companies.find(c => c.workforce > 30);
console.log(result);
```

**Run:** `node q2-find-company.js`

**Output:** The XYZ Ltd company object is displayed.

## Quick run guide

Q1: Save q1-games.html and open in browser. Q2: Save q2-find-company.js, open VS Code terminal in its folder and run `node q2-find-company.js`.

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
