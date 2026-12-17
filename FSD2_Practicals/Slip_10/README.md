# Slip 10

**Q1:** Node.js HTTP Server

**Q2:** Express Middleware and Validation

## How to run
- Q1: Run: node Q1_Node_Simple_Server.js; open http://localhost:3000.
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_Middleware_Validation.js.

### Q1 — Simple Node.js server
```js
const http=require('http');
http.createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html'});res.end('<h1>Hello Node.js</h1>');}).listen(3000,()=>console.log('http://localhost:3000'));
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
