# Slip 15

**Q1:** Find Employee Salary > 25000

**Q2:** Filter and Map Students Scoring 85%

## How to run
- Q1: Run: node Q1_Find_Employee_Salary.js.
- Q2: Run: node Q2_Filter_Map_Students_85_Percent.js.

### Q1 — Find employee with salary > 25000
```js
const employees=[{id:1,name:'Amit',salary:20000},{id:2,name:'Ravi',salary:30000},{id:3,name:'Neha',salary:40000}];
console.log(employees.find(e=>e.salary>25000));
```
### Q2 — Filter/map students scoring 85%
```js
const students=[{name:'Amit',marks:80},{name:'Ravi',marks:85},{name:'Neha',marks:90}];
console.log(students.filter(s=>s.marks===85).map(s=>s.name));
```


> Sample values are for practice. Use the exact values given by your teacher if different.
