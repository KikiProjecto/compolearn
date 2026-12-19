const {launch,open,source,shot}=require('./look.cjs'),fs=require('fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const hash=()=>crypto.createHash('sha256').update(fs.readFileSync(source)).digest('hex');
const cases=[[390,844],[1440,960],[320,720],[768,1024],[1024,768],[844,390],[360,800],[375,812],[430,932],[820,1180],[390,844,'scale'],[320,720,'scale'],[768,1024,'scale'],[1440,960,'scale'],[390,844,'spacing'],[320,720,'spacing'],[1440,960,'spacing']];
const sample=async p=>p.evaluate(async()=>{
 const modes=['id','en'],issues=[],inventory=[];const label=e=>e?.id||e?.dataset?.a||e?.className||e?.localName;
 const measure=async(name)=>{
  const key=lang+'/'+name;
  const record=(why,detail)=>issues.push([key,why,detail]);
  await Promise.all(Array.from(document.images,i=>i.decode().catch(()=>record('image failed',i.alt))));
  const main=$('main');const rect=e=>e.getBoundingClientRect();
  const rectY=sel=>{const el=$(sel);return el&&el.offsetWidth?Math.round(rect(el).top+main.scrollTop):null};
  const yy=rectY('[data-a=next]')??rectY('.lesson-nav');
  const targets=Array.from(document.querySelectorAll('button,summary,.brand, .nav a')).filter(e=>e.checkVisibility()&&e.offsetWidth&&e.offsetHeight);
  inventory.push([key,yy,targets.length,document.images.length,Math.round(main.scrollHeight),rectY('.answers')]);
  if(main.scrollWidth>main.clientWidth+1||document.documentElement.scrollWidth>innerWidth+1)record('width',[document.body.scrollWidth,main.scrollWidth]);
  if(/penyimpanan|\bsoket\b|konektor|\bmemori\b|\bprosesor\b|papan utama/i.test(document.body.innerText))record('terms',document.body.innerText.match(/.{0,20}(?:penyimpanan|soket|konektor|memori|prosesor|papan utama).{0,28}/i)[0]);
  for(const e of targets){
   const r=rect(e); if(r.width<43.8||r.height<43.8)record('target',[label(e),r.width,r.height]);
   if(r.left<-.8||r.right>innerWidth+.8)record('edge',[label(e),r.left,r.right]);
  }
  for(let i=0;i<targets.length;i++)for(let j=i+1;j<targets.length;j++){
   const a=targets[i],b=targets[j];if(a.closest('main')!==b.closest('main') || a.contains(b)||b.contains(a))continue;
   const r=rect(a),s=rect(b);let dx=Math.min(r.right,s.right)-Math.max(r.left,s.left),dy=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);if(dx>1&&dy>1)record('overlapping targets',[label(a),label(b),dx,dy]);
  }
  for(const e of document.querySelectorAll('main :is(p,button,span,li,summary,h1,h2,h3,aside,.actions,.stack,figure,figcaption,article,.field,.work-list,.quiz-photos,.dialog),.mobile-nav,.head-inner, .mobile-nav span,.lang-switch,.nav button')){
   if(!e.checkVisibility()||!e.clientWidth||!e.offsetHeight||e.classList.contains('sr')||e.closest('.sr')||e.closest('[aria-pressed=true] .letter span'))continue;
   if(e.scrollWidth>e.clientWidth+2&&!e.classList.contains('diagram'))record('inline overflow',[label(e),e.scrollWidth,e.clientWidth,e.innerText.slice(0,32)]);
  }
  if($('.quiz-photos')){const r=rect($('.quiz-photos')),s=rect($('.quiz aside h2'));if(s.width&&r.bottom>s.top+1)record('reference overlap',[r.bottom,s.top])}
 };
 for(const l of modes){lang=l;state=base();render();await measure('home');state.view='catalog';render();await measure('index');
 for(const k of builtins){goTopic(k);await measure(k);if(item(k).gallery.length>1){gIndex=1;render();await measure('photo-'+k)}
 state.view='parts';render();await measure('anatomy-'+k);
 quizTopic=k;quizSource=cp(state.content[k].live);quizSnapshot=localized(quizSource);state.view='quiz';answers=[];
 for(qIndex=0;qIndex<5;qIndex++){
  const q=quizSnapshot.qs[qIndex];render();pickAnswer(qIndex===3?1:0);await measure('q-'+k+'-'+(qIndex+1));
  if(!$('.answer[aria-pressed=true]')||$('[data-a=next]').disabled)throw Error('selection');
  const num={'storage2':1,'storage4':2,'board4':1}[k+qIndex]||0;if(document.images.length!==num)throw Error('quiz photos');
 }
 qIndex=4;nextQuestion();await measure('score-'+k);
 if(result.score!==4||document.querySelectorAll('.wrong').length!==1||!$('.wrong').closest('details').open)throw Error('review');
 }
 state.area='history';render();await measure('guest');state.area='manage';state.topic='storage';for(const tab of ['content','questions','media']){editTab=tab;render();await measure('edit-'+tab);if(tab==='questions'){document.querySelectorAll('.q-item').forEach(d=>d.open=true);await measure('all-open')}}
 state.area='review';render();await measure('empty-review');state.content.storage.status='pending';state.content.storage.submission=cp(state.content.storage.live);render();await measure('review');
 }
 return {issues,inventory};
});
(async()=>{const b=await launch(),stats={sha256:hash(),engine:b.version(),cases:[],issues:0};try{for(const [w,h,mode='default']of cases.slice(0,process.env.LIMIT||cases.length)){
 const p=await open(b,w,h),errors=[];p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('data:')&&!r.url().startsWith('file:'))errors.push(r.url())});
 if(mode!=='default')await p.addStyleTag({content:mode==='scale'?'html{font-size:200%!important}':'*:not(svg *){line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}'});
 await p.evaluate(()=>document.fonts.ready);assert(await p.evaluate(()=>document.fonts.check('600 16px Geist')&&[...document.fonts].some(f=>f.family==='Geist'&&f.status==='loaded')));
 const data=await sample(p);stats.cases.push({w,h,mode,...data,errors});stats.issues+=data.issues.length+errors.length;let coords={};for(const [key,y]of data.inventory)if(y)(coords[y]??=[]).push(key);
 console.log(w,h,mode,data.inventory.length,data.issues.length,JSON.stringify(data.issues.slice(0,3)),JSON.stringify(Object.fromEntries(Object.entries(coords).map(([y,keys])=>[y,keys.length>5?keys.length:keys]))).slice(0,220));
 await p.context().close();fs.writeFileSync(process.argv[3]||'measure.json',JSON.stringify(stats,null,1));
 }assert.equal(stats.sha256,hash());assert.equal(stats.issues,0)}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
