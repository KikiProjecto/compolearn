from pages import *
import re
from copy import deepcopy
source=(wd/'composlearn-interactive.html').read_text();assert hashlib.sha256(source.encode()).hexdigest()=='b1b237bb29297ba6bbc0ea3af112b1bc37b8621a5d2ed1455d6c9b52e305f1ab'
a=['']+source.splitlines();read=lambda name:(wd/name).read_text()
def cut(i,j):return '\n'.join(a[i:j+1])+'\n'
def ico(key):return f'<svg class="glyph" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><use href="#i-{key}"/></svg>'
symbols=[]
for name in ['core','cpu-exploded',*keys]:
 svg=read('assets/'+name+'.svg');box=re.search('viewBox="([^"]+)"',svg)[1];inside=svg.split('>',1)[1].rsplit('</svg>',1)[0];inside=re.sub(r'(id="|url\(#)([\w-]+)',r'\1'+name+r'-\2',inside);symbols.append(f'<symbol id="art-{name}" viewBox="{box}" fill="none">{inside}</symbol>')
for name,path in ICON.items():symbols.append(f'<symbol id="i-{name}" viewBox="0 0 24 24"><path d="{path}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></symbol>')
nav=''.join(f'<button data-a="area" data-area="{key}">{ico(ic)}<span>{txt}</span></button>' for key,ic,txt in zip(['learn','history','manage','review'],NAVIC,NAV[0]))
shell=read('shell.html').replace('@@symbols@@','\n'.join(symbols)).replace('@@nav@@',nav)
for name in ICON:shell=shell.replace('@@'+name+'@@',ico(name))
assert '@@'not in shell
font=a[7].split(':root')[0].replace('font-weight:400','font-weight:100 900');ico_data=base64.b64encode((wd/'assets/app-icon.svg').read_bytes()).decode();head=cut(1,5).replace('#171A25',T['Canvas'])+f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,{ico_data}">\n<style>\n'+font+'\n'+read('style.css').replace('@@profile@@','data:image/svg+xml;base64,'+base64.b64encode(icon('person').svg().encode()).decode())+'\n</style>\n</head>\n'
views=read('views.js')
for name,v in [('PARTS',PARTS),('OFFSETS',OFFSET),('ORDER',{k:[order(k,i)for i in range(5)]for k in keys}),('BLURBS',BLURBS)]:views=views.replace('__'+name+'__',json.dumps(v,ensure_ascii=False))
# Generate the current ID and EN seeds from the exact FigCraft content.
def compact(d):return json.dumps(d,separators=(',',':'),ensure_ascii=False)
def normalize(d):
 out=deepcopy(d['id'])
 for k,ln in out.items():
  en=deepcopy(d['en'][k]); en['qs']=[dict(zip(('q','options','answer','why'),v)) if isinstance(v,list)else v for v in en['qs']];ln['translations']={'en':en}
 return out
def differences(before,now,parts=()):
 if isinstance(before,dict):
  for key,v in before.items():yield from differences(v,now[key],parts+(key,))
 elif isinstance(before,list):
  assert len(before)==len(now)
  for i,v in enumerate(before):yield from differences(v,now[i],parts+(str(i),))
 elif before!=now:
  assert isinstance(before,str) and isinstance(now,str);yield ['.'.join(parts),before]
oldData=normalize(json.loads(read('precheck/content.json')));current=normalize(DATA)
changes={k:list(differences(oldData[k],t))for k,t in current.items()}
# Keep the previous text in a versioned data payload, away from the UI dictionary.
legacy=base64.b64encode(json.dumps(changes,ensure_ascii=True,separators=(',',':')).encode('ascii')).decode()
dictionary=json.loads(a[310].split('=',1)[1][:-1]);dictionary={key:v for key,v in dictionary.items()if not re.search('penyimpanan|memori kerja|menghubungkan prosesor',key,re.I)}
alert='Storage lokal tidak tersedia. Periksa izin atau ruang kosong di peramban.'
dictionary[alert]='Local storage is unavailable. Check browser permissions or free space.'
seed='const topics='+compact(current)+';\nconst UI_EN='+compact(dictionary)+';\n'
base=cut(279,281)+seed+cut(312,338)+a[339].split('function updateHeader')[0]+'\n'+cut(340,351)+a[352].split('function topicRows')[0]+'\n'
base=base.replace('if(el.closest(\'[data-user-text]\'))continue;',"if(el.closest('[data-user-text]')||el.id==='profile')continue;")
base=base.replace('const UI_ID={}', '''Object.assign(UI_EN,{'Tutup':'Close','Simulasi lokal; tidak meminta kata sandi atau memverifikasi peran.':'Local simulation. No passwords or role verification.','sumber':'source','Gunakan profil lokal':'Use a local profile','Lanjut sebagai tamu':'Continue as guest'});const UI_ID={}''')
base=base.replace('<h2>${lang===\'id\'?\'Buat materi\'', '<h2 id="dialog-title">${lang===\'id\'?\'Buat materi\'')
base=base.replace("return{v:1,profile:","return{v:1,atlasRevision:2,profile:").replace('function validState(x){let s=base();',read('upgrade-content.js').replace('__LEGACY_DELTA__',legacy)+'\nfunction validState(x){let s=base();x=refreshCurriculum(x);')
base=base.replace('Penyimpanan lokal tidak cukup. Kurangi data peramban sebelum mencoba kembali.',alert)
base=base.replace('Modul RAM DDR4 DIMM','DDR4 DIMM').replace('DDR4 DIMM RAM module','DDR4 DIMM').replace('sisi kontak','contacts').replace('sisi atas','top view').replace('contact side','contacts').replace('PCB internal','internal PCB').replace('2,5 inci','2.5-inch').replace('· 8TB','· 8 TB').replace('· 1TB','· 1 TB')
base=base.replace('score:r.score,answers:cp(r.answers)',"score:r.score,orderVersion:r.orderVersion===2?2:1,answers:cp(r.answers)")
head=head.replace('</style>', '/* Embedded Geist typeface\n'+read('Geist-OFL.txt')+'\n*/\n</style>')
# These sizes describe the embedded WebP derivatives, measured after decoding.
webp_dimensions={'cpu1':(1372,1600),'cpu2':(1381,1600),'ram':(1600,613),'board':(1469,1600),'ssd1':(1600,1133),'ssd2':(1600,1157)}
for key,(width,height) in webp_dimensions.items():
 base,n=re.subn(r'(\b'+key+r":\{title:'[^']*'[^}]*?w:)\d+,h:\d+",lambda m:m[1]+str(width)+',h:'+str(height),base)
 assert n==1,key
# Use the same snapshot storage, validation, author workflows and escape boundaries as the source.
edit=cut(361,367).replace("${mark('06',lang==='id'?'Kelola / materi':'Manage / content')}",'').replace("${mark('07',ui('Tinjau / pemeriksaan versi','Review / version inspection'))}",'').replace('Kelola materi.','Kelola materi').replace('Manage content.','Manage lessons').replace('Periksa versi.','Tinjau materi').replace('Inspect a version.','Review lessons').replace('Ruang editorial · Admin lokal','Simulasi · Admin lokal').replace('Editorial workspace · Local Admin','Simulation · Local admin').replace('Ruang pemeriksaan · Expert lokal','Simulasi · Expert lokal').replace('Review workspace · Local Expert','Simulation · Local reviewer').replace('Hanya Expert lokal dapat mengubah status menjadi tayang.','Materi tayang setelah disetujui di Tinjau.').replace('Only a local Expert can change content to published.','Lessons are published after approval in Review.').replace('>Buat materi<','>Buat materi<')
edit=edit.replace('<span><strong>${safe(v.name)}','${thumb(id)}<span><strong>${safe(v.name)}').replace('<span><strong>${safe(title(x))}','${thumb(x)}<span><strong>${safe(title(x))}').replace('<h2>${safe(t.name)}</h2>','<div class="doc-name">${thumb(k)}<h2>${safe(t.name)}</h2></div>').replace('<h2>${safe(snap.name)} <span style="color:var(--orange)">${safe(snap.n)}</span></h2>', '<div class="doc-name">${thumb(k)}<h2>${safe(snap.name)}</h2></div>').replace('data-a="create-material">','data-a="create-material">${icon(\'plus\')}').replace('aria-selected="${editTab===id}"','aria-selected="${editTab===id}" tabindex="${editTab===id?0:-1}" id="section-${id}" aria-controls="edit-panel"').replace('<form id="editorForm"','<div id="edit-panel" role="tabpanel" aria-labelledby="section-${editTab}"><form id="editorForm"').replace('</fieldset></form>','</fieldset></form></div>').replace('style="color:var(--orange)"','class="accent"').replace('sumber</a> · ${safe(p.lic)}', 'sumber</a> · <a href="${safe(p.license)}" target="_blank" rel="noreferrer">${safe(p.lic)}</a>')
edit=edit.replace('class="empty"><h2>${ui(\'Tidak ada versi menunggu.', 'class="empty"><span class="state-icon">${icon(\'review\',32)}</span><h2>${ui(\'Tidak ada versi menunggu.')
run=cut(369,382).replace('behavior:\'smooth\'','behavior:\'instant\'').replace('if(area===\'learn\'&&state.view===\'result\')state.view=\'home\';',"if(area==='learn')state.view='home';if(area==='review'&&!state.content[state.topic]?.submission)state.topic=Object.keys(state.content).find(k=>state.content[k].submission&&!state.content[k].archived)||state.topic;")
run=run.replace('if(a===\'language\')', '''if(a==='parts'){
 if(!builtins.includes(k)||!liveKeys().includes(k)||!leaveEditor())return;
 state.topic=k;state.area='learn';state.view='parts';activePin=-1;render();
}else if(a==='pin'){choosePin(+b.dataset.i)}
else if(a==='read'){const text=$('#reading');text.focus({preventScroll:true});text.scrollIntoView({block:'start'})}
else if(a==='zoom'){photoDialog(b)}
else if(a==='language')''').replace("if(a==='filter'){filter=b.dataset.f;render()}","if(a==='filter'){filter=b.dataset.f;render();$(`[data-f=\"${filter}\"]`)?.focus({preventScroll:true})}")
run=run.replace("state.area='learn';state.view='quiz';", "state.topic=k;state.area='learn';state.view='quiz';")
run=run.replace('const j=Number(b.dataset.j),q=quizSnapshot?.qs[qIndex];if(!q||!Number.isInteger(j)||j<0||j>=q.options.length)return;answers[qIndex]=j;render()', 'pickAnswer(Number(b.dataset.j))').replace("gIndex=Math.max(0,gIndex-1);render()", "gIndex=Math.max(0,gIndex-1);render();$('[data-a=gnext]')?.focus({preventScroll:true})").replace('gIndex=Math.min(item(state.topic).gallery.length-1,gIndex+1);render()',"gIndex=Math.min(item(state.topic).gallery.length-1,gIndex+1);render();$('[data-a=gprev]')?.focus({preventScroll:true})")
run=run.replace("<h2>${lang==='id'?'Profil perangkat ini.","<h2 id=\"dialog-title\">${lang==='id'?'Profil perangkat ini.").replace("$('#dialog').addEventListener('close',()=>$('#profile').focus());", "$('#dialog').addEventListener('close',()=>{$('#dialog').classList.remove('lightbox');(dialogOpener?.isConnected?dialogOpener:$('#profile')).focus({preventScroll:true});dialogOpener=null;$('#dialogBody').innerHTML='' });")
run=run.replace("{showAccount()}","{dialogOpener=b.closest('.profile-menu')?$('#profile'):b;showAccount()}").replace("{showCreate()}","{dialogOpener=b;showCreate()}").replace('editTab=b.dataset.tab;render()',"editTab=b.dataset.tab;render();$('#section-'+editTab)?.focus({preventScroll:true})").replace("state.decisions.push(","notes.delete(k);state.decisions.push(").replace("state.view='result';render()}else if(a==='clear-history')", "state.view='result';render()}else if(a==='clear-history')")
run=run.replace("{goArea(b.dataset.area)}", "{goArea(b.dataset.area)}").replace("dirty=hasDirty(k);save();render()}else if(a==='tab')", "dirty=hasDirty(k);save();render();const target=$('.editor h2');if(target){target.setAttribute('tabindex','-1');target.focus({preventScroll:true});target.scrollIntoView?.({block:'nearest'})}}else if(a==='tab')")
run=run.replace("if(e.target===$('#dialog'))$('#dialog').close()", "if(e.target===$('#dialog')){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close()}")
run=run.replace('let t=draftFromBuffers(k),error=', 'let t=draftFromBuffers(k),error=')
# The stack, list switcher and focus handling use the same scene state as the full editor.
head=head.replace('viewport-fit=cover','viewport-fit=cover,interactive-widget=resizes-content')
edit=edit.replace('<div class="workspace-layout"><aside class="work-list"><h2>', '''<div class="workspace-layout">
<button class="switch-lesson" aria-expanded="false" aria-controls="lesson-list" data-a="lesson-list">${thumb(k)}<span><strong data-user-text>${safe(t.name)}</strong><small>${statusText(c)} · ${ui('Ganti materi','Switch lesson')}</small></span>${icon('down')}</button>
<aside class="work-list" id="lesson-list"><h2>''').replace('<p>${lang===\'id\'?\'Status\':\'Status\'}:', '''<p class="${c.note?'with-note':'status-no-note'}">Status:''')
# Match the order of the answer labels across the quiz, edit form and expert review.
edit=edit.replace('q.options.map((o,j)=>', 'sequence(k,i).map(j=>').replace('${safe(o)}','${safe(q.options[j])}').replace('q.options.map((_,j)=>','sequence(k,i).map(j=>').replace('${String.fromCharCode(65+j)}','${letter(k,i,j)}')
run=run.replace("window.scrollTo({top:0,behavior:'instant'})",'resetScroll()').replace("const target=$('.editor h2');if(target){target.setAttribute('tabindex','-1');target.focus({preventScroll:true});target.scrollIntoView?.({block:'nearest'})}",'focusEditor()').replace("if(a==='parts'){", "if(a==='lesson-list'){showList(b)}else if(a==='parts'){")
# Keep the completion-language snapshot, and both immutable question sets for later review.
run=run.replace('const snapshot=cp(t),score=', """const snapshot=cp(t);
if(lang==='en'&&quizSource){snapshot.translations={...snapshot.translations,id:{name:quizSource.name,qs:cp(quizSource.qs)}}}
const score=""")
run=run.replace('score,answers:answers.slice()', 'score,orderVersion:2,answers:answers.slice()')
run=run.replace('state.history.filter(r=>r.owner===state.profile.id).slice(0,50);save()', 'state.history.filter(r=>r.owner===state.profile.id).slice(0,50);if(!save()){state.history.shift();result.unsaved=true}')
run=run.replace('if(!leaveEditor())return;chooseProfile(null);', 'if(!leaveEditor()||!chooseProfile(null))return;').replace('return;chooseProfile(p);','return;if(!chooseProfile(p))return;')
text=head+shell+base+'\n'+views+edit+'\n'+read('route.js')+'\n'+run+'\nrender();\n</script>\n</body>\n</html>\n'
assert 'penyimpanan' not in text.lower()
assert re.findall(r"(?:url|license):'([^']+)'",a[326])==re.findall(r"(?:url|license):'([^']+)'",base)
(wd/'compolearn-interactive.html').write_text(text)
