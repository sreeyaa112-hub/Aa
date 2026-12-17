# Slip 02

**Q1:** AngularJS Bank Table using ng-repeat

**Q2:** Angular HttpClient Observable

## How to run
- Q1: Open the HTML file in Chrome (internet required).
- Q2: In the Angular project folder run: npm install, then npm start; open http://localhost:4200.

### Q1 — Bank details with ng-repeat
```html
<!DOCTYPE html><html ng-app><head><script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script></head><body>
<div ng-init="banks=[{name:'SBI',micr:'411002001',ifsc:'SBIN0001234',address:'Pune'},{name:'HDFC',micr:'400240002',ifsc:'HDFC0001234',address:'Mumbai'}]">
<table border="1"><tr><th>Bank</th><th>MICR</th><th>IFSC</th><th>Address</th></tr>
<tr ng-repeat="b in banks"><td>{{b.name}}</td><td>{{b.micr}}</td><td>{{b.ifsc}}</td><td>{{b.address}}</td></tr></table>
</div></body></html>
```
### Q2 — Angular HttpClient + Observable
Create an Angular standalone app. In `main.ts`:
```ts
import {bootstrapApplication} from '@angular/platform-browser';
import {provideHttpClient} from '@angular/common/http';
import {AppComponent} from './app/app.component';
bootstrapApplication(AppComponent,{providers:[provideHttpClient()]});
```
In `app.component.ts`:
```ts
import {Component,OnInit,inject} from '@angular/core';
import {CommonModule} from '@angular/common';
import {HttpClient} from '@angular/common/http';
@Component({selector:'app-root',standalone:true,imports:[CommonModule],template:`<h2>Users</h2><p *ngFor="let u of users">{{u.name}}</p>`})
export class AppComponent implements OnInit {
 private http=inject(HttpClient); users:any[]=[];
 ngOnInit(){this.http.get<any[]>('https://jsonplaceholder.typicode.com/users').subscribe(data=>this.users=data);}
}
```


> Sample values are for practice. Use the exact values given by your teacher if different.
