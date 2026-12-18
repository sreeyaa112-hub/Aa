# Slip 13 – Express middleware validation + Angular component input

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Express middleware parses JSON/form data, validates and sends JSON success/error responses.**

Save as `q1-middleware.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

function validate(req, res, next) {
  if (!req.body.name) return res.status(400).json({ error: 'Name required' });
  next();
}

app.post('/students', validate, (req, res) => {
  res.status(201).json({ message: 'Student added', student: req.body });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q1-middleware.js`; POST `/students` with `{"name":"Neha"}`.

## Question 2

**Q2. Angular component accepts input and displays it.**

Create project: `ng new input-demo --standalone --routing=false --style=css`, then `cd input-demo`.

Replace `src/app/app.component.ts`:

```typescript
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [FormsModule],
  template: `
    <h2>Enter Details</h2>
    <input [(ngModel)]="studentName" placeholder="Student name">
    <p>You entered: {{studentName}}</p>
  `
})
export class AppComponent {
  studentName = '';
}
```

**Run:** `ng serve`; open `http://localhost:4200` and type a name.

## Quick run guide

Q1: `npm init -y`, `npm install express`, `node q1-middleware.js`; test POST /students. Q2: `ng new input-demo --standalone --routing=false --style=css`, `cd input-demo`; replace app.component.ts; `ng serve`; open localhost:4200.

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
