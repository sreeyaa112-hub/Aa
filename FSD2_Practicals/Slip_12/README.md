# Slip 12

**Q1:** AngularJS Employee ng-repeat

**Q2:** Express Create User

## How to run
- Q1: Open the HTML file in Chrome.
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_User_Create.js.

### Q1 — Employee details using ng-repeat
```html
<!DOCTYPE html><html ng-app><head><script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script></head><body>
<div ng-init="employees=[{name:'Amit',id:101,pin:411041,address:'Pune'},{name:'Ravi',id:102,pin:400001,address:'Mumbai'}]">
<table border="1"><tr><th>Name</th><th>ID</th><th>PIN</th><th>Address</th></tr>
<tr ng-repeat="e in employees"><td>{{e.name}}</td><td>{{e.id}}</td><td>{{e.pin}}</td><td>{{e.address}}</td></tr></table></div></body></html>
```
### Q2 — Express create user
```js
const express=require('express'),app=express();app.use(express.json());let users=[];
app.post('/users',(req,res)=>{users.push(req.body);res.status(201).json({message:'User created',users});});
app.get('/users',(req,res)=>res.json(users));
app.listen(3000,()=>console.log('http://localhost:3000'));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
