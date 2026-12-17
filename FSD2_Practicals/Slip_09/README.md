# Slip 09

**Q1:** Find Company Workforce > 30

**Q2:** Express Middleware and Validation

## How to run
- Q1: Run: node Q1_Find_Company.js.
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_Middleware_Validation.js.

### Q1 — Find company workforce > 30
```js
const companies=[{id:1,name:'ABC',employees:20},{id:2,name:'XYZ',employees:45}];
console.log(companies.find(c=>c.employees>30));
```
### Q2 — Express middleware and validation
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


> Sample values are for practice. Use the exact values given by your teacher if different.
