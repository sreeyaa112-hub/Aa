# Slip 12 – AngularJS employee ng-repeat + Express User Create

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Display employee name, ID, pin code and address in a table using ng-repeat.**

Save as `q1-employees.html`.

```html
<!DOCTYPE html>
<html ng-app>
<head>
  <title>Employees</title>
  <script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script>
</head>
<body ng-init="employees=[{name:'Asha',id:1,pin:411041,address:'Pune'},{name:'Ravi',id:2,pin:400001,address:'Mumbai'}]">
  <h2>Employee Details</h2>
  <table border="1">
    <tr><th>Name</th><th>ID</th><th>Pin</th><th>Address</th></tr>
    <tr ng-repeat="e in employees">
      <td>{{e.name}}</td><td>{{e.id}}</td><td>{{e.pin}}</td><td>{{e.address}}</td>
    </tr>
  </table>
</body>
</html>
```

**Output:** Employee details appear in a table.

## Question 2

**Q2. Express Create route for User resource.**

Save as `q2-users.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());

let users = [];

app.post('/users', (req, res) => {
  if (!req.body.name) return res.status(400).json({ error: 'Name required' });
  users.push({ id: users.length + 1, name: req.body.name });
  res.status(201).json({ message: 'User created', users });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-users.js`. POST `/users` with JSON `{"name":"Asha"}`.

## Quick run guide

Q1: Save q1-employees.html and open in browser. Q2: `npm init -y`, `npm install express`, `node q2-users.js`; test POST /users in Thunder Client.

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
