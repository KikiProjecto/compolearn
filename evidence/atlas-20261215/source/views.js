// Drawings and icon masters live once in the document. The lesson labels stay selectable.
const builtins=['cpu','ram','board','storage'];
const parts=__PARTS__, offsets=__OFFSETS__, answerOrder=__ORDER__, summaries=__BLURBS__;
let activePin=-1, dialogOpener=null;
const liveKeys=()=>Object.keys(state.content).filter(k=>state.content[k].published!==false&&!state.content[k].archived);
const icon=(key,size=20)=>`<svg class="glyph" width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-${key}"/></svg>`;
const tone=k=>builtins.includes(k)?k:'custom';
function drawing(k){
  const code=builtins.includes(k)||k==='cpu-exploded'?k:'book';
  const size=code==='cpu-exploded'?'620 432':code==='book'?'24 24':'300 206.667';
  return `<svg class="hardware art-${code}" viewBox="0 0 ${size}" aria-hidden="true" focusable="false"><use href="#${code==='book'?'i-':'art-'}${code}"/></svg>`;
}
const thumb=k=>`<span class="thumb ${tone(k)}">${drawing(k)}</span>`;
const arrow=()=>icon('next');
const back=(a,label,k='')=>`<button class="back" data-a="${a}"${k?` data-k="${safe(k)}"`:''}>${icon('prev')}<span data-user-text>${safe(label)}</span></button>`;
const startQuiz=k=>`<button class="btn" data-a="quiz" data-k="${safe(k)}">${ui('Mulai kuis','Start quiz')}${arrow()}</button>`;
const partsButton=k=>builtins.includes(k)?`<button class="btn outline" data-a="parts" data-k="${k}">${ui('Lihat bagian','View parts')}</button>`:'';
function topicRows(keys=liveKeys()){
  return keys.map(k=>{
    const t=item(k),j=builtins.indexOf(k),sub=j<0?t.sub:summaries[lang==='en'?1:0][j];
    return `<button class="atlas-tile ${tone(k)}" data-a="topic" data-k="${safe(k)}">
      <span class="tile-meta"><span>${safe(t.n)}</span><span class="open-arrow">${icon('up',18)}</span></span>
      ${drawing(k)}<span class="tile-caption"><strong data-user-text>${safe(t.name)}</strong><small data-user-text>${safe(sub)}</small></span>
    </button>`;
  }).join('');
}
function home(){
  const keys=liveKeys(),k=keys.includes(state.topic)?state.topic:keys[0],cpu=keys.includes('cpu');
  const cta=`<div class="actions home-actions">${k?`<button class="btn" data-a="topic" data-k="${safe(k)}">${ui('Mulai belajar','Start learning')}${arrow()}</button>`:''}
    <button class="link" data-a="catalog">${icon('list')}<span class="wide">${ui('Lihat indeks','View index')}</span><span class="compact">${ui('Indeks','Index')}</span></button></div>`;
  const tags=parts.cpu.map((p,i)=>`<span class="call label-${i}">${p[lang==='id'?2:3]}</span>`).join('');
  return `<div class="home">
    <section class="hero"><div class="hero-copy"><p class="eyebrow">${icon('chip')}${ui('Atlas komponen','Component atlas')}</p>
      <h1>${ui('Kenali isi','Inside your')}<br class="wide"> ${ui('komputer.','computer.')}</h1>
      <p class="lead wide">${keys.length===4?ui('Pelajari cara kerja empat komponen utama, lalu uji pemahamanmu lewat kuis singkat.','See how four essential parts work together, then test your knowledge with a short quiz.'):ui('Pelajari fungsi komponen komputer, lalu coba kuis singkat.','Learn how computer parts work and try a short quiz.')}</p>
      <p class="lead compact">${ui('Pilih komponen, lalu coba kuisnya.','Pick a part, then try a quiz.')}</p>${cta}</div>
      ${cpu?`<button class="hero-plate" data-a="parts" data-k="cpu" aria-label="${ui('Lihat bagian CPU','Explore CPU parts')}">${drawing('cpu-exploded')}${tags}</button>`:k?`<button data-a="topic" data-k="${safe(k)}" class="hero-plate alternate ${tone(k)}" aria-label="${safe(item(k).name)}">${drawing(k)}</button>`:''}
    </section>
    <section class="library"><div class="section-head"><h2>${ui('Pilih komponen','Choose a component')}</h2><span>${ui('5 soal per materi','5 questions per lesson')}</span></div>
    ${keys.length?`<div class="atlas-grid">${topicRows(keys)}</div>`:`<div class="empty"><h2>${ui('Belum ada materi tayang','No published lessons')}</h2><button data-a="area" data-area="manage" class="btn">${ui('Kelola materi','Manage lessons')}</button></div>`}</section>
    <p class="privacy">${icon('lock',16)}<span class="wide">${ui('Hasil kuis hanya tersimpan di perangkat ini saat kamu menggunakan profil lokal.','Quiz results stay on this device when you use a local profile.')}</span><span class="compact">${ui('Profil lokal menyimpan hasil kuis di perangkat ini.','A local profile saves quiz scores on this device.')}</span></p>
  </div>`;
}
function catalog(){
  const live=liveKeys();if(!live.includes(filter))filter='all';const rows=live.filter(k=>filter==='all'||k===filter);
  return `<div class="stack"><div class="crumb">${back('home',ui('Jelajah','Explore'))}<span>${live.length} ${ui('materi','lessons')}</span></div>
    <h1>${ui('Indeks komponen','Component index')}</h1>
    <div class="filters" role="group" aria-label="${ui('Saring topik','Filter topics')}">${['all',...live].map(k=>`<button class="filter" data-a="filter" data-f="${safe(k)}" aria-pressed="${filter===k}" data-user-text>${k==='all'?ui('Semua','All'):safe(item(k).name)}</button>`).join('')}</div>
    <div class="rows">${rows.map(k=>{const t=item(k);return `<button class="catalog-item" data-a="topic" data-k="${safe(k)}">${thumb(k)}<span class="item-description"><strong data-user-text>${safe(t.name)}</strong><span data-user-text>${safe(t.sub)}</span></span><small>${ui('5 soal','5 questions')}</small>${icon('chevron')}</button>`}).join('')||`<section class="empty"><h2>${ui('Belum ada materi tayang','No published lessons')}</h2><button class="btn" data-a="area" data-area="manage">${ui('Kelola materi','Manage lessons')}</button></section>`}</div></div>`;
}
function gal(k,t){
  const g=t.gallery||[];gIndex=Math.max(0,Math.min(gIndex,g.length-1));const key=g[gIndex],x=photo[key];
  if(!x)return `<div class="gallery empty"><h2>${ui('Galeri kosong','Gallery is empty')}</h2><p>${ui('Belum ada foto pada versi materi ini.','This version does not contain photos.')}</p></div>`;
  const cred=ui('Salinan WebP dari Wikimedia Commons. Ukuran dan format diubah tanpa memotong foto.','WebP copy from Wikimedia Commons. Resized and re-encoded without cropping.');
  return `<figure class="gallery"><button class="photo" data-a="zoom" aria-label="${safe(ui('Perbesar foto ','Enlarge photo ')+photoTitle(x))}"><img src="${media[key]}" width="${x.w}" height="${x.h}" alt="${safe(photoTitle(x))}"><span>${icon('plus')}</span></button>
    <figcaption><strong data-user-text>${safe(photoTitle(x))}</strong><span>${safe(x.who)} · <a href="${safe(x.license)}" rel="noreferrer" target="_blank">${safe(x.lic)}</a> · <a href="${safe(x.url)}" rel="noreferrer" target="_blank" title="${cred}">Wikimedia Commons</a></span></figcaption>
    ${g.length>1?`<div class="gallery-tools"><span aria-live="polite">${gIndex+1} / ${g.length}</span><div>${gIndex?`<button class="link" data-a="gprev">${ui('Foto sebelumnya','Previous photo')}</button>`:''}${gIndex<g.length-1?`<button class="link" data-a="gnext">${ui('Foto berikutnya','Next photo')}</button>`:''}</div></div>`:''}
    ${k==='board'&&key==='board'?`<aside class="compat">${ui('Motherboard AMD AM4 ini tidak mendukung CPU Intel di materi CPU.','This AMD AM4 board is incompatible with the Intel processor in the CPU lesson.')}</aside>`:''}</figure>`;
}
function detail(){
  const k=state.topic,t=item(k),keys=liveKeys();
  return `<div class="stack"><div class="crumb">${back('catalog',ui('Indeks','Index'))}<span>${ui('Materi','Lesson')} ${keys.indexOf(k)+1} / ${keys.length}</span></div>
  <section class="detail"><div class="plate-heading">${thumb(k)}<div><h1 data-user-text>${safe(t.name)}</h1><p data-user-text>${safe(t.full)}</p></div></div>
  <p class="lead intro" data-user-text>${safe(t.intro)}</p>
  <div class="photo-box ${t.gallery.length===1?'single-photo':''}">${gal(k,t)}</div>
  <article id="reading" class="lesson" tabindex="-1"><h2 class="compact">${ui('Cara kerja','How it works')}</h2><p data-user-text>${safe(t.body)}</p><hr><h2>${ui('Yang perlu diingat','Key points')}</h2><ol>${t.points.map(s=>`<li data-user-text>${safe(s)}</li>`).join('')}</ol><div class="actions">${startQuiz(k)}${partsButton(k)}<small>${ui('5 soal','5 questions')}</small></div></article>
  <div class="terms"><h3>${ui('Istilah','Terminology')}</h3>${t.terms.map(([a,b])=>`<div class="term"><b>${safe(a)}</b><span>${safe(b)}</span></div>`).join('')}</div>
  <div class="compact actions lesson-nav">${partsButton(k)}<button class="btn" data-a="read">${ui('Baca materi','Read lesson')}</button></div></section></div>`;
}
function anatomy(){
  const k=state.topic,t=item(k),data=parts[k],isCpu=k==='cpu',w=isCpu?620:360,h=isCpu?432:248;
  if(!data)return detail();
  const title=k==='storage'?'2.5-inch SATA SSD':t.name;
  const pins=data.map(([x,y,id,en],i)=>{
    const [dx,dy]=offsets[k][i],px=x+dx,py=y+dy;
    return `<button type="button" class="pin" data-a="pin" data-i="${i}" aria-label="${i+1}. ${safe(ui(id,en))}" aria-describedby="part-${i}" aria-pressed="${activePin===i}" style="left:${100*px/w}%;top:${100*py/h}%"><span>${i+1}</span></button>`;
  }).join('');
  const lines=isCpu?'':`<svg class="leaders" aria-hidden="true" viewBox="0 0 ${w} ${h}">${data.map(([x,y],i)=>{const [dx,dy]=offsets[k][i];return `<path d="M${x} ${y}l${dx} ${dy}"/><circle cx="${x}" cy="${y}" r="2.8"/>`}).join('')}</svg>`;
  return `<div class="stack"><div class="crumb">${back('topic',t.name,k)}<span>${ui('Materi','Lesson')} ${liveKeys().indexOf(k)+1} / ${liveKeys().length}</span></div>
    <section class="study ${k}"><div class="diagram">${drawing(isCpu?'cpu-exploded':k)}${lines}${pins}</div>
    <div class="study-head"><div class="eyebrow">${icon('chip')}${ui('Bagian utama','Key parts')}</div><h1 data-user-text><span class="wide">${safe(title)}</span><span class="compact">${k==='storage'?safe(title):ui('Bagian utama','Key parts')}</span></h1></div>
    <div class="legend">${data.map(([x,y,id,en,ides,endes],i)=>`<button class="definition" data-a="pin" data-i="${i}" aria-pressed="${activePin===i}"><span>${i+1}</span><span><strong>${ui(id,en)}</strong><span id="part-${i}">${ui(ides,endes)}</span></span></button>`).join('')}</div>
    <div class="actions"><button data-a="topic" data-k="${k}" class="btn outline">${ui('Baca materi','Read lesson')}</button>${startQuiz(k)}</div>
    </section></div>`;
}
// Store the original choice index so profiles and historical quizzes remain compatible.
function sequence(k,i){return answerOrder[k]?.[i]||[0,1,2,3]}
const letter=(k,i,j)=>'ABCD'[sequence(k,i).indexOf(j)]||'—';
// The reference is attached to the stock prompt, independent of the gallery's current slide.
const quizPhotos={'board-4':['board'],'storage-2':['ssd1'],'storage-4':['ssd2','ssd1']};
function quiz(){
  const k=quizTopic||state.topic,t=quizSnapshot||item(k),q=t.qs[qIndex],selected=answers[qIndex];
  const stock=builtins.includes(k)&&localized(topics[k]).qs[qIndex].q===q.q;
  const neutral=stock&&k==='cpu'&&qIndex===0,refs=stock&&quizPhotos[`${k}-${qIndex}`];
  const backLabel=ui('Kembali ke materi','Back to lesson');
  const collage=`<div class="quiz-mosaic" aria-hidden="true">${['ram','storage','cpu','board'].map(id=>`<span class="${id}">${drawing(id)}</span>`).join('')}</div>`;
  const reference=refs?`<div class="quiz-photos ${refs.length===2?'pair':''}">${refs.map(id=>{
    const p=photo[id],model={board:'ASRock A320M-DVS R4.0',ssd1:'Samsung 870 QVO',ssd2:'Patriot P210'}[id];
    return `<figure><button class="photo" data-a="zoom" data-photo="${id}" aria-label="${ui('Perbesar foto ','Enlarge photo ')+model}"><img src="${media[id]}" alt="${model}" width="${p.w}" height="${p.h}"></button><figcaption><strong>${model}</strong><span>${p.who}</span></figcaption></figure>`;
  }).join('')}</div>`:'';
  return `<section class="quiz${refs?' with-reference':''}"><aside>${back('topic',backLabel,k)}${refs?reference:neutral?collage:`<div class="quiz-art ${tone(k)}">${drawing(k)}</div>`}<h2 data-user-text>${neutral?ui('Kenali komponen','Identify the part'):safe(t.name)}</h2><p>${ui('Pilih satu jawaban untuk setiap soal. Skor muncul setelah soal terakhir.','Choose one answer per question. See your score after the last one.')}</p></aside>
  <div class="stack"><div class="quiz-top"><strong class="wide">${ui('Uji pemahaman','Quick quiz')}</strong><div class="compact">${back('topic',neutral?backLabel:t.name,k)}</div><span>${ui('Soal','Question')} ${qIndex+1} / 5</span></div>
  <div class="progress" role="progressbar" aria-label="${ui('Kemajuan kuis','Quiz progress')}" aria-valuemin="0" aria-valuemax="5" aria-valuenow="${qIndex+1}"><span style="width:${20*(qIndex+1)}%"></span></div>
  <h1 tabindex="-1" data-user-text>${safe(q.q)}</h1>
  <div class="answers" role="group" aria-label="${ui('Pilih satu jawaban','Choose one answer')}">${sequence(k,qIndex).map((j,pos)=>`<button class="answer" data-a="answer" data-j="${j}" aria-pressed="${selected===j}"><span class="letter"><span>${'ABCD'[pos]}</span>${icon('check',24)}</span><span data-user-text>${safe(q.options[j])}</span></button>`).join('')}</div>
  <div class="quiz-actions"><span>${ui('Pilihan','Choice')} &nbsp;<b id="choice" aria-live="polite">${letter(k,qIndex,selected)}</b></span><button class="btn" data-a="next" ${Number.isInteger(selected)?'':'disabled'}>${qIndex===4?ui('Lihat hasil','See results'):ui('Berikutnya','Next question')}</button></div><span id="quizError" role="alert"></span></div></section>`;
}
// Preserve the original score, even when an author used different answer keys across languages.
function resultCopy(r){
  const t=r.snapshot;
  if(!t)return item(r.topic);
  const alt=t.translations?.[lang];
  if(!alt||!Array.isArray(alt.qs)||!t.qs.every((q,i)=>alt.qs[i]?.answer===q.answer))return t;
  const copy={...t,name:alt.name,qs:alt.qs};
  return validLesson(copy,r.topic)?copy:t;
}
function resultView(){
  if(!result)return home();const k=result.topic,t=resultCopy(result),available=liveKeys().includes(k);
  return `<div class="report"><section class="summary stack"><p class="eyebrow">${icon('chip')}${ui('Hasil kuis','Quiz results')} / <span data-user-text>${safe(t.name)}</span></p>
    <div class="score"><h1>${result.score} <small>/ 5</small></h1>${thumb(k)}</div>
    <p>${result.unsaved?ui('Hasil belum tersimpan. Periksa ruang dan izin peramban.','Result not saved. Check browser space and permissions.'):state.profile?ui('Hasil tersimpan di profil lokal.','Saved to your local profile.'):ui('Hasil kuis tamu tidak tersimpan.','Guest results are temporary.')}</p>
    <div class="actions">${available?`<button class="btn" data-a="retry" data-k="${safe(k)}">${ui('Coba lagi','Try again')}</button><button class="btn outline" data-a="topic" data-k="${safe(k)}">${ui('Baca materi','Read lesson')}</button>`:`<button class="btn" data-a="catalog">${ui('Buka indeks','View index')}</button>`}</div></section>
    <section class="answers-review"><h2>${ui('Tinjau jawaban','Answer review')}</h2>${result.snapshot?`<div class="review-list">${t.qs.map((q,i)=>{
      const choice=result.answers[i],ok=choice===q.answer;
      return `<details ${ok?'':'open'}><summary><b>${String(i+1).padStart(2,'0')}</b><span>${safe(q.q)}</span><span class="verdict ${ok?'':'wrong'}">${icon(ok?'check':'close')} ${result.orderVersion===2?letter(k,i,choice):'ABCD'[choice]}<span class="sr">${ok?ui('Tepat','Correct'):ui('Salah','Incorrect')}</span></span>${icon('down',18)}</summary><div class="explanation"><p><b>${ui('Jawaban Anda:','Your answer:')}</b> ${safe(q.options[choice])}</p><p><b>${ui('Jawaban tepat:','Correct answer:')}</b> ${safe(q.options[q.answer])}</p><p>${safe(q.why)}</p></div></details>`;
    }).join('')}</div>`:`<p>${ui('Salinan soal tidak tersedia untuk sesi lama ini.','The questions for this older session were not saved.')}</p>`}</section></div>`;
}
function historyView(){
  const rows=ownHistory();if(!state.profile)return `<section class="empty guest"><span class="state-icon">${icon('history',32)}</span><p class="eyebrow">${ui('Profil lokal','On this device')}</p><h1>${ui('Riwayat kuis','Quiz history')}</h1><p class="lead">${ui('Hasil kuis tamu tidak tersimpan. Gunakan profil lokal untuk menyimpan hasil di peramban ini.','Guest quizzes are temporary. A local profile keeps results in this browser.')}</p><div class="actions"><button data-a="account" class="btn">${ui('Lihat profil','View profile')}</button><button class="btn outline" data-a="home">${ui('Kembali','Go back')}</button></div></section>`;
  return `<section class="stack"><div class="workspace-head"><div><p class="eyebrow" data-user-text>${safe(state.profile.name)}</p><h1>${ui('Riwayat kuis','Quiz history')}</h1><p>${ui('Hasil tersimpan di peramban ini.','Results are stored in this browser.')}</p></div>${rows.length?`<button class="btn outline" data-a="clear-history">${ui('Bersihkan riwayat','Clear history')}</button>`:''}</div>
  ${rows.length?`<div class="rows">${rows.map(r=>`<button class="history-item" data-a="history-result" data-id="${safe(r.id)}">${thumb(r.topic)}<span class="item-description"><strong data-user-text>${safe(resultCopy(r).name)}</strong><time>${safe(new Intl.DateTimeFormat(lang==='id'?'id-ID':'en-US',{dateStyle:'medium'}).format(new Date(r.at)))}</time></span><b>${r.score} / 5</b>${icon('chevron')}</button>`).join('')}</div>`:`<div class="empty"><h2>${ui('Belum ada kuis tersimpan','No saved quizzes yet')}</h2><button class="btn" data-a="catalog">${ui('Buka indeks','View index')}</button></div>`}</section>`;
}
