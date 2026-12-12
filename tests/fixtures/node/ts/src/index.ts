import { readFileSync } from 'node:fs';
const n: number = readFileSync('/dev/null').length;
console.log(n);
