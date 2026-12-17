# Slip 08

**Q1:** Angular HttpClient Observable

**Q2:** Express Employee Create and Update

## How to run
- Q1: Angular project: run npm install then npm start; open http://localhost:4200.
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_Employee_Create_Update.js.

### Q1 — Angular HttpClient + Observable
Use the same Angular setup shown in Slip 02 Q2: import `provideHttpClient` in main.ts, inject `HttpClient`, call `get()`, and subscribe to the Observable. API: https://jsonplaceholder.typicode.com/users.
### Q2 — Express employee create/update
```js
const express=require('express'),app=express();app.use(express.json());
let employees=[{id:1,name:'Amit',salary:20000}];
app.post('/employees',(req,res)=>{employees.push(req.body);res.status(201).json(employees);});
app.put('/employees/:id',(req,res)=>{
 const e=employees.find(x=>x.id===Number(req.params.id));
 if(!e)return res.status(404).json({message:'Not found'});
 e.name=req.body.name??e.name;e.salary=req.body.salary??e.salary;res.json(e);
});
app.get('/employees',(req,res)=>res.json(employees));
app.listen(3000,()=>console.log('http://localhost:3000'));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
