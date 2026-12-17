# Slip 06

**Q1:** Express Products Create and Read

**Q2:** Find Company Workforce > 30

## How to run
- Q1: In this folder run npm init -y, npm install express, then node Q1_Express_Products_Create_Read.js.
- Q2: Run: node Q2_Find_Company.js.

### Q1 — Express create and read products
```js
const express=require('express'),app=express(); app.use(express.json());
let products=[];
app.post('/products',(req,res)=>{products.push(req.body);res.status(201).json(products);});
app.get('/products',(req,res)=>res.json(products));
app.listen(3000,()=>console.log('http://localhost:3000'));
```
Send JSON to POST /products, e.g. `{"id":1,"name":"Pen"}`.
### Q2 — Find company with workforce > 30
```js
const companies=[{id:1,name:'ABC',employees:20},{id:2,name:'XYZ',employees:45}];
console.log(companies.find(c=>c.employees>30));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
