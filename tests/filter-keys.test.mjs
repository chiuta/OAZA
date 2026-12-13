// node tests/filter-keys.test.mjs (needs playwright; adjust path if needed)
import {chromium} from 'playwright';
import {fileURLToPath} from 'url';import {dirname,join} from 'path';
const root=join(dirname(fileURLToPath(import.meta.url)),'..');
const b=await chromium.launch();const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+root+'/index.html');
await p.keyboard.press('/');
await p.keyboard.type('zzzzqqq');
const noRes=await p.evaluate(()=>getComputedStyle(document.getElementById('noRes')).display);
await p.keyboard.press('Escape');
const val=await p.inputValue('#filter');
const vis=await p.evaluate(()=>[...document.querySelectorAll('#cats .cw')].filter(c=>c.style.display!=='none').length);
await p.keyboard.type('a');
const pg=ctx.waitForEvent('page',{timeout:5000}).catch(()=>null);
await p.keyboard.press('Enter');
const np=await pg; if(np)await np.close().catch(()=>{});
console.log(noRes,JSON.stringify(val),vis,!!np,errs);
if(noRes!=='block'||val!==''||vis<10||!np||errs.length)process.exit(1);
await b.close();
