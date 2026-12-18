# Slip 14 – Angular filter/map students scoring 85% + Express Employee Create/Update

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Print names of students who got 85% using filter() and map().**

Create project: `ng new marks-demo --standalone --routing=false --style=css`, then `cd marks-demo`.

Replace `src/app/app.component.ts`:

```typescript
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>Students with 85%</h2>
    <p *ngFor="let name of selected">{{name}}</p>
  `
})
export class AppComponent {
  students = [
    { name: 'Asha', marks: 85 },
    { name: 'Ravi', marks: 70 },
    { name: 'Neha', marks: 85 }
  ];
  selected = this.students.filter(s => s.marks === 85).map(s => s.name);
}
```

**Run:** `ng serve`; open `http://localhost:4200`. Output: Asha and Neha.

## Question 2

**Q2. Express Create and Update routes for Employee.**

Save as `q2-employees.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());

let employees = [{ id: 1, name: 'Amit' }];

app.post('/employees', (req, res) => {
  employees.push(req.body);
  res.status(201).json({ message: 'Employee created', employees });
});

app.put('/employees/:id', (req, res) => {
  const emp = employees.find(e => e.id == req.params.id);
  if (!emp) return res.status(404).json({ error: 'Not found' });
  emp.name = req.body.name;
  res.json({ message: 'Employee updated', emp });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-employees.js`. POST `/employees` to add; PUT `/employees/1` with `{"name":"Rahul"}` to update.

## Quick run guide

Q1: `ng new marks-demo --standalone --routing=false --style=css`, `cd marks-demo`; replace app.component.ts; `ng serve`; open localhost:4200. Q2: `npm init -y`, `npm install express`, `node q2-employees.js`; test POST/PUT in Thunder Client.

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
