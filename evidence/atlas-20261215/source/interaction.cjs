const {launch,open,source,url}=require('./look.cjs'),fs=require('fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const digest=()=>crypto.createHash('sha256').update(fs.readFileSync(source)).digest('hex');
const report={file:source,sha256:digest(),contexts:[],failures:[],externalRequests:[]};
const write=()=>fs.writeFileSync(process.argv[3]||'interactive-report.json',JSON.stringify(report,null,1));
const legacy=require('./precheck/content.json');
async function verify(b,w,h,deep){
 const record={width:w,height:h,steps:[],pins:0,photos:0,quizImages:0,answers:0};report.contexts.push(record);let stage='launch';
 const ctx=await b.newContext({offline:true,viewport:{width:w,height:h},reducedMotion:'reduce',hasTouch:w<821});
 ctx.on('request',r=>{if(!r.url().startsWith('file:')&&!r.url().startsWith('data:'))report.externalRequests.push(r.url().slice(0,100))});
 const p=await ctx.newPage();p.setDefaultTimeout(4500);p.on('pageerror',e=>report.failures.push([stage,e.message]));p.on('dialog',d=>d.accept());
 const el=s=>p.locator(s), act=(a,arg='')=>el(`[data-a="${a}"]${arg}:visible`).first(),click=(a,arg)=>act(a,arg).click();
 const nav=k=>click('area',`[data-area=${k}]`), lang=l=>click('language',`[data-lang=${l}]`);
 const test=(name)=>{stage=name;record.steps.push(name)}, expectFocus=async sel=>{await p.waitForFunction(s=>document.activeElement.matches(s),sel,{timeout:2500})};
 try{
 await p.goto(url);assert.equal(p.url(),url);await p.evaluate(()=>document.fonts.ready);assert.equal(await p.evaluate(()=>navigator.onLine),false);assert.equal(await p.evaluate(()=>[...document.fonts].some(f=>f.family==='Geist'&&f.status==='loaded')),true);
 test('offline home, embedded logo and font');assert.deepEqual(await el('.tile-caption strong').allTextContents(),['CPU','RAM','Motherboard','Storage']);assert(await p.evaluate(()=>$('.brand-mark use').getBBox().width>80));
 await p.keyboard.press('Tab');await expectFocus('.skip');await p.keyboard.press('Enter');await expectFocus('#main');
 test('menu Escape, profile focus trap, save profile');await el('#profile').click();await expectFocus('[data-a=account]');await p.keyboard.press('Escape');await expectFocus('#profile');await el('#profile').click();await click('account');await expectFocus('#profileName');
 assert(await el('#dialog').evaluate(e=>e.open&&!!document.getElementById(e.getAttribute('aria-labelledby'))));for(let i=0;i<6;i++){await p.keyboard.press('Tab');assert(await p.evaluate(()=>$('#dialog').contains(document.activeElement)||document.activeElement===document.body))}
 await p.keyboard.press('Escape');await expectFocus('#profile');await el('#profile').click();await click('account');await el('#profileName').fill('Penyimpanan');await el('#accountForm [type=submit]').click();await lang('en');assert.equal(await el('#access').textContent(),'Local profile · Penyimpanan');await lang('id');
 test('filtered catalog and navigation');await click('catalog');await click('filter','[data-f=storage]');assert.deepEqual(await el('.catalog-item strong').allTextContents(),['Storage']);await click('filter','[data-f=all]');await click('home');
 const gallery={cpu:['cpu1','cpu2'],ram:['ram'],board:['board'],storage:['ssd1','ssd2']};
 for(const k of deep?Object.keys(gallery):['storage']){
  test('lesson and photo zoom '+k);await click('topic',`[data-k=${k}]`);await expectFocus('#screen h1');
  for(const [n,id]of gallery[k].entries()){
   if(n)await click('gnext');assert(await p.evaluate(key=>$('.gallery img').src===media[key],id));await click('zoom');await p.waitForFunction(()=>$('#dialog img')?.naturalWidth>0);assert(await p.evaluate(key=>$('#dialog img').src===media[key]&&$('#dialog a').href===photo[key].url,id));await p.keyboard.press('Escape');await expectFocus('[data-a=zoom]');record.photos++;
  }
  if(gallery[k].length>1)await click('gprev');if(w<821){await click('read');await expectFocus('#reading')}
  test('diagram and keyboard selection '+k);await click('parts');assert.equal(await el('.pin').count(),3);for(let i=0;i<3;i++){
   if(w<821)await el('.pin').nth(i).tap();else await el('.pin').nth(i).click();assert.equal(await el('.definition').nth(i).getAttribute('aria-pressed'),'true');assert.equal(await el('.definition strong').nth(i).textContent(),await p.evaluate(([k,i])=>parts[k][i][3],[k,i]));await el('.definition').nth(i).press('Space');assert.equal(await el('.pin').nth(i).getAttribute('aria-pressed'),'false');record.pins++;
  }
  test('quiz, language round trips and score '+k);await click('quiz');for(let i=0;i<5;i++){
   if(k==='cpu'&&i===0){assert(!/CPU/.test(await el('.quiz-top').innerText()));if(w>=821)assert.equal(await el('.quiz-mosaic svg').count(),4)}
   assert(await act('next').isDisabled());const choice=i===3?1:0;const imgs=el('.quiz-photos button:visible');let n=await imgs.count();assert.equal(n,({board4:1,storage2:1,storage4:2})[k+i]||0);
   for(let m=0;m<n;m++){
    const button=imgs.nth(m),id=await button.getAttribute('data-photo');await button.click();await p.waitForFunction(()=>$('#dialog img')?.naturalWidth>0);assert(await p.evaluate(key=>$('#dialog img').src===media[key],id));assert(!/SATA|AM4/.test(await el('#dialog-title').textContent()));await p.keyboard.press('Escape');await expectFocus('.quiz-photos button');record.quizImages++;
   }
   await act('answer','[data-j="2"]').press('Space');await click('answer',`[data-j="${choice}"]`);const letter=await el('#choice').textContent();assert.match(letter,/^[ABCD]$/);
   if(deep||i===2){await lang('en');assert.equal(await el('.answer[aria-pressed=true]').getAttribute('data-j'),String(choice));assert.equal(await el('#choice').textContent(),letter);await lang('id')}
   await click('next');record.answers++;await expectFocus('#screen h1');
  }
  assert.equal(await p.evaluate(()=>result.score),4);assert.equal(await el('.review-list details[open] .wrong').count(),1);assert(await el('.review-list details[open] .explanation').isVisible());await lang('en');assert.match(await el('details[open] .explanation').innerText(),/Correct answer/);await lang('id');await click('retry');assert(await act('next').isDisabled());await click('home');
 }
 test('history after file reload');await p.reload();await nav('history');assert.equal(await el('.history-item').count(),deep?4:1);await click('history-result');assert.equal(await p.evaluate(()=>result.score),4);await lang('en');assert.match(await el('.answers-review').innerText(),/Answer review/);
 test('draft, arrow-key tabs and bilingual field persistence');await nav('manage');if(w<821)await click('lesson-list');await click('pick-edit','[data-k=storage]');await el('#ei').fill('Edited English introduction for this lesson.');await act('tab','[data-tab=content]').press('ArrowRight');assert.equal(await act('tab','[data-tab=questions]').getAttribute('aria-selected'),'true');assert.equal(await el('select#qa0 option:checked').textContent(),await p.evaluate(()=>letter('storage',0,0)));await act('tab','[data-tab=questions]').press('End');assert.equal(await el('.media-item').count(),2);await act('tab','[data-tab=media]').press('Home');await lang('id');await el('#ei').fill('Pengantar untuk materi ini.');await click('draft');await p.reload();await nav('manage');if(w<821)await click('lesson-list');await click('pick-edit','[data-k=storage]');assert.equal(await el('#ei').inputValue(),'Pengantar untuk materi ini.');await lang('en');assert.equal(await el('#ei').inputValue(),'Edited English introduction for this lesson.');
 test('submit, request revision, edit and publish');await click('submit');assert(await el('#ei').isDisabled());assert(await act('submit').isDisabled());await nav('review');await click('revise');await expectFocus('#note');await el('#note').fill('Please clarify how long an SSD stores files.');await lang('id');assert.match(await el('#note').inputValue(),/clarify/);await click('revise');await nav('manage');await el('#ei').fill('SSD menyimpan berkas meski komputer mati.');await click('submit');await nav('review');await click('approve');await nav('learn');await click('topic','[data-k=storage]');assert.equal(await el('.intro').textContent(),'SSD menyimpan berkas meski komputer mati.');await nav('history');await click('history-result');assert.notEqual(await p.evaluate(()=>result.snapshot.intro),'SSD menyimpan berkas meski komputer mati.');
 test('legacy curriculum migration without rewriting custom work');const migration=await p.evaluate(prev=>{
  const s=base();delete s.atlasRevision;s.profile=cp(state.profile);s.profiles=cp(state.profiles);s.history=cp(state.history);const orig=s.history[0];delete orig.orderVersion;
  for(const k of builtins){const t=cp(prev.id[k]);t.translations={en:prev.en[k]};s.content[k].live=normalizeLesson(t)}
  const c=s.content.storage;orig.snapshot=cp(c.live);const historic=JSON.stringify(orig.snapshot);
  c.live.intro='Own intro';c.live.translations.en.qs[4].options[2]='Author option';c.draft=cp(c.live);c.draft.name='Penyimpanan';c.submission=cp(c.draft);c.status='pending';const locked=JSON.stringify(c.submission);
  const data=cp(c);data.live.id='custom-abcdef123456';data.live.n='05';data.live.name='Penyimpanan';data.submission=null;data.draft=null;data.status='approved';s.content[data.live.id]=data;
  const u=validState(cp(s)),d=u.content.storage;return [u.profile.name,d.live.name,d.live.intro,d.live.translations.en.qs[4].options[2],d.live.qs[0].q===topics.storage.qs[0].q,JSON.stringify(d.submission)===locked,d.draft.name,u.content[data.live.id].live.name,JSON.stringify(u.history[0].snapshot)===historic,u.history[0].orderVersion,JSON.stringify(u.content.cpu.live)===JSON.stringify(topics.cpu)]
 },legacy);assert.deepEqual(migration,['Penyimpanan','Storage','Own intro','Author option',true,true,'Penyimpanan','Penyimpanan',true,1,true]);
 test('guest separation and saved-data failure notice');await el('#profile').click();await click('guest');await nav('history');assert.equal(await el('.history-item').count(),0);await p.evaluate(()=>{Storage.prototype.setItem=()=>{throw Error('no storage')};save()});assert.match(await el('#toast').textContent(),/Storage lokal/);record.passed=true;console.log('passed',w,record.steps.length);
 }catch(e){report.failures.push([w,stage,e.message.slice(0,500)]);console.error(w,stage,e.message.slice(0,500));await p.screenshot({path:`fail-${w}.png`});throw e}finally{await ctx.close();write()}
}
(async()=>{const b=await launch();report.engine=b.version();try{for(const [w,h]of [[390,844],[1440,960],[320,720],[768,1024]])await verify(b,w,h,w===390||w===1440);assert.deepEqual(report.externalRequests,[]);assert.deepEqual(report.failures,[]);assert.equal(report.sha256,digest())}finally{await b.close();write()}})().catch(()=>process.exitCode=1);
