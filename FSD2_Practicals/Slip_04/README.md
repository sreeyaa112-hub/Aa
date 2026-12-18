# Slip 04 – AngularJS ng-repeat details + Express middleware and validation

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Fetch and display details using ng-repeat (sample employee details).**

Save as `q1-repeat-details.html`.

```html
<!DOCTYPE html>
<html ng-app>
<head>
  <title>Employee Details</title>
  <script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script>
</head>
<body ng-init="employees=[{name:'Asha',id:1,city:'Pune'},{name:'Ravi',id:2,city:'Mumbai'}]">
  <h2>Employee Details</h2>
  <table border="1">
    <tr><th>ID</th><th>Name</th><th>City</th></tr>
    <tr ng-repeat="e in employees">
      <td>{{e.id}}</td><td>{{e.name}}</td><td>{{e.city}}</td>
    </tr>
  </table>
</body>
</html>
```

**Output:** Employee records appear in a table.

## Question 2

**Q2. Express middleware parses JSON/form data and validates input.**

Save as `q2-middleware.js`.

```javascript
const express = require('express');
const app = express();

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

function validate(req, res, next) {
  if (!req.body.name || !req.body.email) {
    return res.status(400).json({ message: 'Name and email are required' });
  }
  next();
}

app.post('/users', validate, (req, res) => {
  res.status(201).json({ message: 'User saved', user: req.body });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-middleware.js`. Test POST `http://localhost:3000/users` using Thunder Client with JSON body `{"name":"Asha","email":"asha@example.com"}`.

**Output:** Valid input returns “User saved”; missing fields return an error JSON.

## Quick run guide

Q1: Save q1-repeat-details.html and open in browser. Q2: In folder terminal run `npm init -y`, `npm install express`, then `node q2-middleware.js`. Test POST /users in Thunder Client.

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
