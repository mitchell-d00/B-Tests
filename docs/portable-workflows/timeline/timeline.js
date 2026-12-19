'use strict';
(() => {
 const form=document.getElementById('search-form'),fields=['q','year','topic','kind','status'],controls=Object.fromEntries(fields.map(id=>[id,document.getElementById(id)])),entries=Array.from(document.querySelectorAll('.entry'));
 const fold=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 const haystacks=new Map(entries.map(e=>[e,fold(e.dataset.search)]));
 const params=new URLSearchParams(location.search);
 for(const key of fields){const el=controls[key],value=params.get(key)||'';if(key==='q'||Array.from(el.options).some(o=>o.value===value))el.value=value;}
 function apply(writeURL=true){
  const words=fold(controls.q.value.trim()).split(/\s+/).filter(Boolean);let count=0;
  for(const e of entries){const show=words.every(w=>haystacks.get(e).includes(w))&&(!controls.year.value||e.dataset.year===controls.year.value)&&(!controls.kind.value||e.dataset.kind===controls.kind.value)&&(!controls.status.value||e.dataset.status.split(' ').includes(controls.status.value))&&(!controls.topic.value||e.dataset.topics.split('|').includes(controls.topic.value));e.hidden=!show;if(show)count++;}
  document.getElementById('results').textContent=`${count} of ${entries.length} dated records shown.`;document.getElementById('empty').hidden=count!==0;
  if(writeURL){const u=new URL(location.href);for(const key of fields){const v=controls[key].value.trim();if(v)u.searchParams.set(key,v);else u.searchParams.delete(key);}try{history.replaceState(null,'',u);}catch{}}
 }
 form.addEventListener('submit',event=>event.preventDefault());
 for(const [key,el] of Object.entries(controls))el.addEventListener(key==='q'?'input':'change',()=>apply());
 document.getElementById('reset').addEventListener('click',()=>{for(const el of Object.values(controls))el.value='';apply();controls.q.focus();});
 document.getElementById('filters').disabled=false;apply(false);
})();
