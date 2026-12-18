# Slip 05 – Angular component input + simple Node.js server

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Create an Angular component that takes input data and displays it.**

Create project: `ng new component-demo --standalone --routing=false --style=css`, then `cd component-demo`.

Replace `src/app/app.component.ts`:

```typescript
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [FormsModule],
  template: `
    <h2>Student Details</h2>
    <input [(ngModel)]="student" placeholder="Enter student name">
    <p>Student name: {{ student }}</p>
  `
})
export class AppComponent {
  student = '';
}
```

**Run:** `ng serve`, open `http://localhost:4200`. Type a name; it appears below.

## Question 2

**Q2. Implement a simple server using Node.js.**

Save as `q2-server.js`.

```javascript
const http = require('http');

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  res.end('Hello from Node.js server');
});

server.listen(3000, () => {
  console.log('Server running at http://localhost:3000');
});
```

**Run:** `node q2-server.js`; open `http://localhost:3000`.

**Output:** Hello from Node.js server.

## Quick run guide

Q1: Install Node.js and Angular CLI; run `ng new component-demo --standalone --routing=false --style=css`, `cd component-demo`; replace app.component.ts; run `ng serve`; open localhost:4200. Q2: run `node q2-server.js`; open localhost:3000.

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
