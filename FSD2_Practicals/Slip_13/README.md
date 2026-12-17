# Slip 13

**Q1:** Express Middleware and Validation

**Q2:** Angular Simple Component

## How to run
- Q1: In this folder run npm init -y, npm install express, then node Q1_Express_Middleware_Validation.js.
- Q2: Angular project: run npm install then npm start; open http://localhost:4200.

### Q1 — Express middleware and validation
```js
const express=require('express'),app=express();
app.use(express.json());app.use(express.urlencoded({extended:true}));
app.post('/student',(req,res)=>{
 const {name,age}=req.body;
 if(!name||!age||Number(age)<=0)return res.status(400).json({message:'Invalid input'});
 res.json({message:'Success',student:{name,age}});
});
app.listen(3000,()=>console.log('http://localhost:3000'));
```
### Q2 — Angular component
```ts
import {Component} from '@angular/core';
@Component({selector:'app-root',standalone:true,template:`<h2>Student Details</h2><p>Name: {{name}}</p><p>Age: {{age}}</p>`})
export class AppComponent {name='Navya';age=22;}
```


> Sample values are for practice. Use the exact values given by your teacher if different.
