# Slip 11

**Q1:** Express Create Movie

**Q2:** Filter and Map Basketball Players

## How to run
- Q1: In this folder run npm init -y, npm install express, then node Q1_Express_Movie_Create.js.
- Q2: Run: node Q2_Filter_Map_Basketball.js.

### Q1 — Express create movie
```js
const express=require('express'),app=express();app.use(express.json());let movies=[];
app.post('/movies',(req,res)=>{movies.push(req.body);res.status(201).json({message:'Movie created',movies});});
app.get('/movies',(req,res)=>res.json(movies));
app.listen(3000,()=>console.log('http://localhost:3000'));
```
### Q2 — Filter/map basketball players
```js
const players=[{name:'Amit',sport:'Basketball'},{name:'Ravi',sport:'Cricket'},{name:'Neha',sport:'Basketball'}];
const names=players.filter(p=>p.sport==='Basketball').map(p=>p.name);
console.log(names);
```


> Sample values are for practice. Use the exact values given by your teacher if different.
