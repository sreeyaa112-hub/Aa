# Slip 08 – Angular HttpClient Observable + Express Employee Create/Update

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Angular HttpClient fetches API data using an Observable.**

Create project: `ng new api-demo --standalone --routing=false --style=css`, then `cd api-demo`.

Replace `src/main.ts`:

```typescript
import { bootstrapApplication } from '@angular/platform-browser';
import { provideHttpClient } from '@angular/common/http';
import { AppComponent } from './app/app.component';

bootstrapApplication(AppComponent, { providers: [provideHttpClient()] });
```

Replace `src/app/app.component.ts`:

```typescript
import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>User Details</h2>
    <p *ngFor="let user of users">{{user.name}} - {{user.email}}</p>
  `
})
export class AppComponent implements OnInit {
  private http = inject(HttpClient);
  users: any[] = [];

  ngOnInit() {
    this.http.get<any[]>('https://jsonplaceholder.typicode.com/users')
      .subscribe(data => this.users = data);
  }
}
```

**Run:** `ng serve`; open `http://localhost:4200`. Internet is needed for API data.

## Question 2

**Q2. Express routes for Create and Update Employee operations.**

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
  const employee = employees.find(e => e.id == req.params.id);
  if (!employee) return res.status(404).json({ message: 'Employee not found' });
  employee.name = req.body.name;
  res.json({ message: 'Employee updated', employee });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q2-employees.js`. POST `/employees` to create; PUT `/employees/1` with `{"name":"Rahul"}` to update.

## Quick run guide

Q1: Angular setup: `npm install -g @angular/cli`, `ng new api-demo --standalone --routing=false --style=css`, `cd api-demo`; replace main.ts and app.component.ts; `ng serve`; open localhost:4200. Q2: `npm init -y`, `npm install express`, `node q2-employees.js`; test POST/PUT in Thunder Client.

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
