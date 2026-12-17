# Slip 05

**Q1:** Angular Simple Component

**Q2:** Node.js HTTP Server

## How to run
- Q1: Angular project: run npm install then npm start; open http://localhost:4200.
- Q2: Run: node Q2_Node_Simple_Server.js; open http://localhost:3000.

### Q1 — Angular component input/display
```ts
import {Component} from '@angular/core';
@Component({selector:'app-root',standalone:true,template:`<h2>Student Details</h2><p>Name: {{name}}</p><p>Age: {{age}}</p>`})
export class AppComponent { name='Navya'; age=22; }
```
### Q2 — Simple Node.js server
```js
const http=require('http');
const server=http.createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html'});res.end('<h1>Hello Node.js</h1>');});
server.listen(3000,()=>console.log('Server running at http://localhost:3000'));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
