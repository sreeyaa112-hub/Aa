# Slip 03

**Q1:** AngularJS Games List on ng-click

**Q2:** Find Company Workforce > 30

## How to run
- Q1: Open the HTML file in Chrome.
- Q2: Run: node Q2_Find_Company.js.

### Q1 — Games list on button click
```html
<!DOCTYPE html><html ng-app><head><script src="https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js"></script></head><body>
<div ng-init="games=['Cricket','Football','Chess'];show=false">
<button ng-click="show=true">Show Games</button><p ng-show="show" ng-repeat="g in games" ng-bind="g"></p>
</div></body></html>
```
### Q2 — Find company with workforce greater than 30
```js
const companies=[{id:1,name:'ABC',employees:20},{id:2,name:'XYZ',employees:45}];
const result=companies.find(c=>c.employees>30);
console.log(result);
```


> Sample values are for practice. Use the exact values given by your teacher if different.
