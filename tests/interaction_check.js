/* Dependency-free unit smoke test of the actual JavaScript with a minimal DOM adapter.
   This does not replace a real browser accessibility or layout check. */
const vm=require('node:vm'), fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const script=fs.readFileSync(path.join(__dirname,'../assets/app.js'),'utf8');
function el(fields={}){return {events:{},attrs:{},addEventListener(k,fn){this.events[k]=fn},setAttribute(k,v){this.attrs[k]=v},getAttribute(k){return this.attrs[k]},...fields}}
const preventDefault=()=>{};
const buttons=['diagnose','design'].map(n=>el({dataset:{step:n},attrs:{'aria-controls':'panel-'+n}}));
const panels=['diagnose','design'].map(n=>el({id:'panel-'+n,hidden:false}));
const result=el({textContent:''}), form=el({dataset:{answer:'b',explanation:'Yes',hint:'Try again'},querySelector:()=>result,answer:'b'});
const writingResult=el({textContent:''}), writing=el({querySelector:()=>writingResult,querySelectorAll:()=>['Claim','Reason','Example','Impact'].map(value=>({value}))});
const flow=el({querySelectorAll:()=>buttons});
const document=el({querySelector:s=>({'.flow[data-interactive]':flow,'#writing-form':writing}[s]||null),querySelectorAll:s=>({'.flow-panel':panels,'form[data-answer]':[form]}[s]||[])});
vm.runInNewContext(script,{document,location:{search:''},URLSearchParams,FormData:class{constructor(f){this.f=f} get(){return this.f.answer}}});
buttons[1].events.click();assert.equal(panels[1].hidden,false);assert.equal(panels[0].hidden,true);
form.events.submit({preventDefault});assert.match(result.textContent,/Correct/);
form.answer='a';form.events.submit({preventDefault});assert.match(result.textContent,/Not quite/);
form.events.reset();assert.equal(result.textContent,'');
writing.events.submit({preventDefault});assert.match(writingResult.textContent,/Claim Reason Example Impact/);
writing.events.reset();assert.equal(writingResult.textContent,'');
console.log('PASS: curriculum selection, quiz correct/incorrect/reset and argument review/reset (DOM adapter).');
