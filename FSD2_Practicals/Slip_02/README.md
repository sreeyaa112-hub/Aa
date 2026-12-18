# Slip 02 – AngularJS ng-repeat bank table + Angular HttpClient

> **Important:** This slip is self-contained. Both questions have their own complete code below. Repeated questions are written again here; do not open another slip to find code.

## Question 1

**Q1. Display bank details in a table using AngularJS ng-repeat.**

Save as `q1-bank.html`.

```html
<!DOCTYPE html>
<html ng-app>
<head>
  <title>Bank Details</title>
  <script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script>
</head>
<body>
  <h2>Bank Details</h2>
  <table border="1">
    <tr><th>Bank</th><th>MICR</th><th>IFSC</th><th>Address</th></tr>
    <tr ng-repeat="b in banks">
      <td>{{b.name}}</td><td>{{b.micr}}</td><td>{{b.ifsc}}</td><td>{{b.address}}</td>
    </tr>
  </table>
  <script>
    document.body.setAttribute('ng-init',
      "banks=[{name:'SBI',micr:'400002001',ifsc:'SBIN0001234',address:'Pune'},{name:'HDFC',micr:'400240002',ifsc:'HDFC0001234',address:'Mumbai'}]");
  </script>
</body>
</html>
```

**Output:** A table shows two sample banks.

## Question 2

**Q2. Angular application fetches API data using HttpClient and Observable.**

Create project: `ng new api-demo --standalone --routing=false --style=css`, then `cd api-demo`.

Replace `src/main.ts` with:

```typescript
import { bootstrapApplication } from '@angular/platform-browser';
import { provideHttpClient } from '@angular/common/http';
import { AppComponent } from './app/app.component';

bootstrapApplication(AppComponent, {
  providers: [provideHttpClient()]
});
```

Create/replace `src/app/app.component.ts`:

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
    <p *ngFor="let user of users">{{ user.name }} - {{ user.email }}</p>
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

**Run:** `ng serve`, then open `http://localhost:4200`. Internet is required for the sample API.

## Quick run guide

Q1: Save q1-bank.html and open in browser. Q2: Install Node.js; run `npm install -g @angular/cli`, `ng new api-demo --standalone --routing=false --style=css`, `cd api-demo`; replace the two files shown; run `ng serve`; open http://localhost:4200.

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
