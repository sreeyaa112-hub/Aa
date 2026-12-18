# Slip 06 – Express Products Create/Read + find company workforce above 30

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Express routes for Create and Read operations on Products.**

Save as `q1-products.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());

let products = [{ id: 1, name: 'Pen' }];

app.post('/products', (req, res) => {
  products.push(req.body);
  res.status(201).json({ message: 'Product created', products });
});

app.get('/products', (req, res) => {
  res.json(products);
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q1-products.js`. GET `/products` to view; POST `/products` with JSON `{"id":2,"name":"Book"}` to add.

## Question 2

**Q2. Find a company with workforce greater than 30.**

Save as `q2-find-company.js`.

```javascript
const companies = [
  { id: 1, name: 'ABC Ltd', workforce: 20 },
  { id: 2, name: 'XYZ Ltd', workforce: 50 },
  { id: 3, name: 'PQR Ltd', workforce: 15 }
];

const company = companies.find(c => c.workforce > 30);
console.log(company);
```

**Run:** `node q2-find-company.js`.

**Output:** XYZ Ltd is displayed.

## Quick run guide

Q1: `npm init -y`, `npm install express`, `node q1-products.js`; test GET/POST /products in Thunder Client. Q2: `node q2-find-company.js`.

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
