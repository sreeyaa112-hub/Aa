# Slip 10 – Simple Node.js server + Express middleware validation

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Implement a simple server using Node.js.**

Save as `q1-server.js`.

```javascript
const http = require('http');

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/html' });
  res.end('<h1>Hello from Node.js</h1>');
});

server.listen(3000, () => console.log('Open http://localhost:3000'));
```

**Run:** `node q1-server.js`; open `http://localhost:3000`.

## Question 2

**Q2. Express middleware for body parsing, validation and JSON responses.**

Save as `q2-middleware.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

function validate(req, res, next) {
  if (!req.body.name || !req.body.email) {
    return res.status(400).json({ error: 'Name and email required' });
  }
  next();
}

app.post('/users', validate, (req, res) => {
  res.status(201).json({ message: 'User added', data: req.body });
});

app.listen(3001, () => console.log('Express server on port 3001'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-middleware.js`. Test POST `http://localhost:3001/users` in Thunder Client.

## Quick run guide

Q1: `node q1-server.js`; open localhost:3000. Q2: `npm init -y`, `npm install express`, `node q2-middleware.js`; test POST /users at localhost:3001.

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
