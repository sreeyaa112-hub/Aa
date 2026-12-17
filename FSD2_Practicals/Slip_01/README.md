# Slip 01

**Q1:** AngularJS Addition and Directives

**Q2:** Node.js Read Multiple Files

## How to run
- Q1: Open this HTML file in Chrome (internet required for AngularJS CDN).
- Q2: Run: node Q2_Node_Read_Multiple_Files.js. Keep file1.txt and file2.txt in the same folder.

### Q1 — AngularJS addition
```html
<!DOCTYPE html><html ng-app><head><script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script></head><body>
<div ng-init="a=10;b=20;show=false">
Number 1: <input type="number" ng-model="a"><br>
Number 2: <input type="number" ng-model="b"><br>
Sum: <span ng-bind="a+b"></span><br>
<button ng-click="show=true">Show</button><p ng-show="show">Button clicked!</p>
<button ng-disabled="a==0">Disabled when number 1 is zero</button>
</div></body></html>
```
### Q2 — Read multiple files with async/await
```js
const fs = require('fs').promises;
async function readFiles() {
  try {
    const a = await fs.readFile(__dirname + '/file1.txt', 'utf8');
    const b = await fs.readFile(__dirname + '/file2.txt', 'utf8');
    console.log(a, b);
  } catch (e) { console.log(e.message); }
}
readFiles();
```


> Sample values are for practice. Use the exact values given by your teacher if different.
