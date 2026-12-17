# Slip 07

**Q1:** Node.js Read Multiple Files

**Q2:** Express Users Create and Read

## How to run
- Q1: Run: node Q1_Node_Read_Multiple_Files.js (place file1.txt and file2.txt beside it).
- Q2: In this folder run npm init -y, npm install express, then node Q2_Express_Users_Create_Read.js.

### Q1 — Read multiple files
```js
const fs=require('fs').promises;
async function read(){try{console.log(await fs.readFile('file1.txt','utf8'));console.log(await fs.readFile('file2.txt','utf8'));}catch(e){console.log(e.message);}}
read();
```
### Q2 — Express create and read users
```js
const express=require('express'),app=express();app.use(express.json());let users=[];
app.post('/users',(req,res)=>{users.push(req.body);res.status(201).json(users);});
app.get('/users',(req,res)=>res.json(users));
app.listen(3000,()=>console.log('http://localhost:3000'));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
