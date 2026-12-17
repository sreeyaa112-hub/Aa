# Slip 04

**Q1:** AngularJS ng-repeat Details

**Q2:** Express Middleware and Validation

## How to run
- Q1: Open the HTML file in Chrome.
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_Middleware_Validation.js.

### Q1 — Display details using ng-repeat
```html
<!DOCTYPE html><html ng-app><head><script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script></head><body>
<div ng-init="employees=[{name:'Amit',id:101,city:'Pune'},{name:'Ravi',id:102,city:'Mumbai'}]">
<table border="1"><tr><th>Name</th><th>ID</th><th>City</th></tr>
<tr ng-repeat="e in employees"><td>{{e.name}}</td><td>{{e.id}}</td><td>{{e.city}}</td></tr></table></div></body></html>
```
### Q2 — Express body parsing and validation
```js
const express=require('express'),app=express();
app.use(express.json()); app.use(express.urlencoded({extended:true}));
app.post('/student',(req,res)=>{
 const {name,age}=req.body;
 if(!name||!age||Number(age)<=0) return res.status(400).json({message:'Invalid input data'});
 res.json({message:'Success',student:{name,age}});
});
app.listen(3000,()=>console.log('http://localhost:3000'));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
