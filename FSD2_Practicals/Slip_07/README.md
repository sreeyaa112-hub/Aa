# Slip 07 – Asynchronous file reading + Express User Create/Read

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Read multiple files asynchronously using Promises and async/await.**

Save as `q1-read-files.js`.

```javascript
const fs = require('fs/promises');

async function main() {
  await fs.writeFile('first.txt', 'First file data');
  await fs.writeFile('second.txt', 'Second file data');

  const data1 = await fs.readFile('first.txt', 'utf8');
  const data2 = await fs.readFile('second.txt', 'utf8');

  console.log(data1);
  console.log(data2);
}

main().catch(err => console.log(err.message));
```

**Run:** `node q1-read-files.js`. The program creates both files and prints their contents.

## Question 2

**Q2. Express routes for Create and Read operations on Users.**

Save as `q2-users.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());

let users = [];

app.post('/users', (req, res) => {
  users.push(req.body);
  res.status(201).json({ message: 'User created', users });
});

app.get('/users', (req, res) => {
  res.json(users);
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-users.js`. Use POST `/users` with JSON `{"id":1,"name":"Asha"}`, then GET `/users`.

## Quick run guide

Q1: run `node q1-read-files.js`. Q2: run `npm init -y`, `npm install express`, `node q2-users.js`; test POST and GET /users in Thunder Client.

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
