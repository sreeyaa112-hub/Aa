# Slip 09 – Find company workforce above 30 + Express middleware validation

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Find a company with workforce greater than 30 using find().**

Save as `q1-find-company.js`.

```javascript
const companies = [
  { id: 1, name: 'ABC Ltd', workforce: 20 },
  { id: 2, name: 'XYZ Ltd', workforce: 50 },
  { id: 3, name: 'PQR Ltd', workforce: 15 }
];

const found = companies.find(c => c.workforce > 30);
console.log(found);
```

**Run:** `node q1-find-company.js`.

## Question 2

**Q2. Express middleware parses request body and validates input, returning JSON success/error responses.**

Save as `q2-validation.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

function checkInput(req, res, next) {
  if (!req.body.name) {
    return res.status(400).json({ error: 'Name is required' });
  }
  next();
}

app.post('/items', checkInput, (req, res) => {
  res.status(201).json({ message: 'Success', item: req.body });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-validation.js`. POST `/items` with JSON `{"name":"Book"}`; try an empty body to see the error.

## Quick run guide

Q1: `node q1-find-company.js`. Q2: `npm init -y`, `npm install express`, `node q2-validation.js`; test POST /items in Thunder Client.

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
