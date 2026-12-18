'use strict';
const menu=document.querySelector('.menu'), nav=document.querySelector('.navlinks');
if(menu&&nav){menu.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.focus();}});}
const flow=document.querySelector('.flow[data-interactive]');
if(flow){const buttons=[...flow.querySelectorAll('button')],panels=[...document.querySelectorAll('.flow-panel')];function select(button){buttons.forEach(b=>b.setAttribute('aria-expanded',String(b===button)));panels.forEach(p=>p.hidden=p.id!==button.getAttribute('aria-controls'));}buttons.forEach(b=>b.addEventListener('click',()=>select(b)));const anchor=new URLSearchParams(location.search).get('step');if(anchor){const b=buttons.find(b=>b.dataset.step===anchor);if(b)select(b);}}
const dlg=document.querySelector('#lightbox');if(dlg){let opener;document.querySelectorAll('[data-enlarge]').forEach(b=>b.addEventListener('click',()=>{opener=b;const img=b.querySelector('img');dlg.querySelector('img').src=img.src;dlg.querySelector('img').alt=img.alt;dlg.querySelector('p').textContent=b.dataset.enlarge;dlg.showModal();dlg.querySelector('button').focus();}));dlg.querySelector('button').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});dlg.addEventListener('close',()=>opener?.focus());}
document.querySelectorAll('form[data-answer]').forEach(form=>{const result=form.querySelector('.result');form.addEventListener('submit',e=>{e.preventDefault();const answer=new FormData(form).get('answer')?.toString().trim().toLowerCase();const correct=form.dataset.answer.toLowerCase().split('|').includes(answer);result.textContent=correct?'Correct. '+form.dataset.explanation:'Not quite. '+form.dataset.hint;});form.addEventListener('reset',()=>{result.textContent=''});});
const writing=document.querySelector('#writing-form');if(writing){const result=writing.querySelector('.result');writing.addEventListener('submit',e=>{e.preventDefault();const values=[...writing.querySelectorAll('textarea')].map(t=>t.value.trim());if(values.some(v=>!v)){result.textContent='Complete all four fields before reviewing.';return;}result.textContent='Your argument:\n'+values.join(' ')+'\n\nReview: Does the explanation support your claim? Is the example specific? Does the impact follow logically?';});writing.addEventListener('reset',()=>{result.textContent=''});}

// Open the German profile when a visitor follows the short profile link.
const germanProfile = document.querySelector('details#de');
if (germanProfile) {
  const openProfile = () => {
    if (location.hash === '#de') germanProfile.open = true;
  };
  openProfile();
  window.addEventListener('hashchange', openProfile);
}
