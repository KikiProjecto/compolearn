function updateHeader(){
 const label=state.profile?`${ui('Profil lokal','Local profile')} · ${state.profile.name}`:ui('Akses tamu · tidak disimpan','Guest access · not saved');
 $('#access').textContent=label;
 const profile=$('#profile');profile.textContent=state.profile?ui('Profil lokal ⌄','Local profile ⌄'):ui('Pilih profil ⌄','Choose profile ⌄');
 profile.setAttribute('aria-label',state.profile?label:ui('Pilih profil','Choose profile'));profile.dataset.active=String(!!state.profile);
 document.querySelectorAll('.nav [data-a=area],.mobile-nav [data-a=area]').forEach(b=>{if(b.dataset.area===state.area)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
}
function render(){
 updateHeader();const screen=$('#screen'),area=state.area,view=state.view;
 const learned={home,catalog,detail,parts:anatomy,quiz,result:resultView};
 if(area==='learn')screen.innerHTML=(learned[view]||home)();else screen.innerHTML=({history:historyView,manage,review}[area])();
 const scene=area==='learn'?view:area;
 screen.dataset.scene=scene;
 const title={home:ui('Jelajah','Explore'),catalog:ui('Indeks','Index'),detail:item(state.topic).name,parts:ui('Bagian utama','Key parts'),quiz:ui('Kuis','Quiz'),result:ui('Hasil','Results'),history:ui('Riwayat','History'),manage:ui('Kelola materi','Manage lessons'),review:ui('Tinjau materi','Review lessons')};
 document.title=`CompoLearn — ${title[scene]}`;
 if(scene==='review'&&$('#note')&&state.content[state.topic].submission)$('#note').value=notes.get(state.topic)||'';
 localizeDOM();
 if(lastScene!==scene){
  if(lastScene){screen.classList.remove('scene-in');void screen.offsetWidth;screen.classList.add('scene-in');sceneFocus()}
  lastScene=scene;
 }
}
function resetScroll(){
 $('#main').scrollTop=0;
 window.scrollTo({top:0,behavior:'instant'});
}
function sceneFocus(){
 const h=$('#screen h1')||$('#main');h.setAttribute('tabindex','-1');h.focus({preventScroll:true});resetScroll();
}
function photoDialog(opener){
 const t=item(state.topic),key=opener.dataset?.photo||t.gallery[gIndex],p=photo[key];if(!p)return;
 const neutralTitle={board:'ASRock A320M-DVS R4.0',ssd1:'Samsung 870 QVO',ssd2:'Patriot P210'};
 const label=opener.dataset?.photo?neutralTitle[key]:photoTitle(p);
 dialogOpener=opener;$('#dialog').classList.add('lightbox');
 $('#dialogBody').innerHTML=`<h2 id="dialog-title" data-user-text>${safe(label)}</h2><img src="${media[key]}" alt="${safe(label)}"><p>${safe(p.who)} · <a href="${safe(p.url)}" target="_blank" rel="noreferrer">Wikimedia Commons</a> · <a href="${safe(p.license)}" target="_blank" rel="noreferrer">${safe(p.lic)}</a></p><p class="local-text">${ui('Salinan WebP. Foto diubah ukuran dan formatnya tanpa dipotong.','WebP copy. Resized and re-encoded without cropping.')}</p>`;
 $('#dialog').showModal();
}
function choosePin(i){
 activePin=activePin===i?-1:i;
 document.querySelectorAll('[data-a=pin]').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.i===activePin)));
}
function pickAnswer(j){
 const q=quizSnapshot?.qs[qIndex];if(!q||!Number.isInteger(j)||j<0||j>=q.options.length)return;
 answers[qIndex]=j;
 document.querySelectorAll('.answer').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.j===j)));
 $('#choice').textContent=letter(quizTopic,qIndex,j);$('[data-a=next]').disabled=false;$('#quizError').textContent='';
}
function showList(button){
 const open=button.getAttribute('aria-expanded')!=='true';
 button.setAttribute('aria-expanded',String(open));
}
function focusEditor(){
 const switcher=$('.switch-lesson');
 const target=switcher?.offsetWidth?switcher:$('.editor h2');
 if(!target)return;
 if(target!==switcher)target.setAttribute('tabindex','-1');
 target.focus({preventScroll:true});target.scrollIntoView?.({block:'nearest'});
}
const notes=new Map();
document.addEventListener('input',e=>{if(e.target.id==='note')notes.set(state.topic,e.target.value)});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&$('.switch-lesson[aria-expanded=true]')){const trigger=$('.switch-lesson[aria-expanded=true]');trigger.setAttribute('aria-expanded','false');trigger.focus()}
 if(e.target?.dataset?.a==='tab'&&['ArrowRight','ArrowLeft','Home','End'].includes(e.key)){
  const tabs=[...document.querySelectorAll('.tabs [data-a=tab]')],i=tabs.indexOf(e.target),dir=e.key==='ArrowRight'?1:-1;
  e.preventDefault();tabs[e.key==='Home'?0:e.key==='End'?tabs.length-1:(i+dir+tabs.length)%tabs.length].click();
 }
});
