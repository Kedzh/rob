const fs = require('fs');
const f = 'C:\\Users\\WORK_PC\\Documents\\Проекты\\Обучение\\робот-уборщик.html';
let c = fs.readFileSync(f, 'utf8');
const i1 = c.indexOf('wall: `');
const i2 = c.indexOf('floyd:');
c = c.substring(0, i1) + c.substring(i2);
fs.writeFileSync(f, c, 'utf8');
console.log('Done. Removed wall..lee block.');
