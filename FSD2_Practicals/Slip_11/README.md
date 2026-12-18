# Slip 11 – Express Movie Create + Angular filter/map basketball players

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Express Create route for Movie resource.**

Save as `q1-movies.js`.

```javascript
const express = require('express');
const app = express();
app.use(express.json());

let movies = [];

app.post('/movies', (req, res) => {
  if (!req.body.title) return res.status(400).json({ error: 'Title required' });
  movies.push({ id: movies.length + 1, title: req.body.title });
  res.status(201).json({ message: 'Movie created', movies });
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

**Run:** `npm init -y`, `npm install express`, `node q1-movies.js`. POST `/movies` with `{"title":"3 Idiots"}`.

## Question 2

**Q2. Angular application prints students who play basketball using filter() and map().**

Create project: `ng new basketball-demo --standalone --routing=false --style=css`, then `cd basketball-demo`.

Replace `src/app/app.component.ts`:

```typescript
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>Basketball Players</h2>
    <p *ngFor="let name of players">{{name}}</p>
  `
})
export class AppComponent {
  students = [
    { name: 'Asha', game: 'Basketball' },
    { name: 'Ravi', game: 'Cricket' },
    { name: 'Neha', game: 'Basketball' }
  ];
  players = this.students
    .filter(s => s.game === 'Basketball')
    .map(s => s.name);
}
```

**Run:** `ng serve`, open `http://localhost:4200`. Output: Asha and Neha.

## Quick run guide

Q1: `npm init -y`, `npm install express`, `node q1-movies.js`; test POST /movies. Q2: `ng new basketball-demo --standalone --routing=false --style=css`, `cd basketball-demo`; replace app.component.ts; `ng serve`; open localhost:4200.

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
