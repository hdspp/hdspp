const {chromium}=require('playwright');
const D='/tmp/claude-0/-home-user-hdspp/bec5a729-0a02-5eb1-a2f3-251f26c53aef/scratchpad/';
(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:1080,height:1920},recordVideo:{dir:D+'vid2',size:{width:540,height:960}}});
const p=await c.newPage();await p.goto('file:///home/user/hdspp/dibujos/05_enviados_de_dos_en_dos.svg');
const marks=[2.6,7.0,9.8,12.0];let last=0;let i=1;
for(const m of marks){await p.waitForTimeout((m-last)*1000);last=m;await p.screenshot({path:D+'g'+i+'.png'});i++}
await p.waitForTimeout(2800);await c.close();await b.close();})();
