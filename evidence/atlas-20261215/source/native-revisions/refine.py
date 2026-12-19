from read_fig import *
from read_fig import nav as structure
from pages import *
import re
full='--all'in sys.argv
out=final if full else P/'CL15-pass2.figcraft';assert not out.exists(),out
x,z=read(editpath);n,c,walk,tree,r=structure(z);flow=json.load(open('flow.json'));known.update(styles);C.update(json.load(open('art-ids.json')));SIZES.update({'pic'+str(i):432 for i in range(6)})
ids=lambda a:[v['id']for v in a];child=lambda a,name:next(i for i in c(a) if i['name']==name);find=lambda a,name:next(i for i in walk(a) if i['name']==name)
num=lambda a:a['id']; names=lambda a:[i['name']for i in c(a)]; f=Engine();d=f.open(editpath);assert not d.get('repairReport');f.call('inspect_document',depth=1,outline=True,allPages=True);assert not f.cmd('text.missingFonts')['families'];f.cmd('page.select',id=4952)
b=Batch(f,'Compact navigation • text, active background and alignment');
for a in walk(n(4952)):
 if a['type']=='component' and a['name'].startswith('Nav /') and a['width']==84:
  lab=c(a)[1];b.add('style.apply',ids=[num(lab)],style='Label');
  if lab['bound']['fill']=='VariableID:8':b.set(num(a),fill=paint('Surface raised'),cornerRadius=22)
# Reduce distance between each variant and its label.
b.set(7320,height=88);b.set(7317,gap=16,height=304);b.set(7327,strokeWeight=2);b.set(5009,gap=16)
for j in range(5):b.add('variable.create',collection='Prototype State',name='Miss'+str(j),type='boolean',value=False)
b.send();f.cmd('page.select',id=1)
# Compact answer notes name the concept and explain the correct choice.
notes={
'cpu':[[('CPU','Menjalankan instruksi'),('Cache','Akses data lebih cepat'),('CPU socket','Menghubungkan CPU'),('Pendinginan','Menjaga suhu kerja'),('Kinerja','Dipengaruhi beban kerja')],[('CPU','Runs instructions'),('Cache','Speeds up data access'),('CPU socket','Connects the CPU'),('Cooling','Regulates temperature'),('Performance','Depends on workload')]],
'ram':[[('RAM','Menampung data aktif'),('Volatile','Data hilang tanpa daya'),('Memory slot','Tempat memasang RAM'),('DIMM','Umum pada desktop'),('Kompatibilitas','Cek generasi RAM')],[('RAM','Holds working data'),('Volatile','Needs power to keep data'),('Memory slot','Holds a RAM module'),('DIMM','Common in desktops'),('Compatibility','Check RAM generation')]],
'board':[[('Motherboard','Jalur antar komponen'),('CPU socket','Tempat memasang CPU'),('Kompatibilitas','Cek socket dan BIOS'),('DIMM slot','Tempat memasang RAM'),('ASRock A320M','Memakai AMD AM4')],[('Motherboard','Links components'),('CPU socket','Holds the processor'),('Compatibility','Socket and firmware'),('DIMM slot','Holds a RAM module'),('ASRock A320M','Uses AMD AM4')]],
'storage':[[('Storage','Data tetap tersimpan'),('SSD dan HDD','Flash dan platter'),('Samsung 870 QVO','Menggunakan SATA'),('Memilih SSD','Cek ukuran dan koneksi'),('Patriot / Samsung','Dua model SSD berbeda')],[('Storage','Keeps data without power'),('SSD and HDD','Flash versus platters'),('Samsung 870 QVO','Uses SATA'),('Choosing an SSD','Check size and interface'),('Patriot / Samsung','Two different SSDs')]]}
photos={'quiz-storage-3':[4],'quiz-storage-5':[5,4],'quiz-board-5':[3]}
def change(b,v,s):b.set(num(v),name=s[:55],characters=s)
def group(b,p,items,wrapper,index=0):
 b.add('node.reparent',ids=ids(items),parent=wrapper);b.add('node.reorder',id=wrapper,index=index)
def wide(b,a):
 for i in c(a):b.set(num(i),sizingH='fill')
def update(b,key,d):
 m=d['m'];en=d['en'];k=d['k'];s=n(d['t']);content=child(s,'Content');p=num(content);z=lambda a,b:b if en else a
 if not m:
  prefs=child(child(s,'Top bar'),'Preferences');b.set(num(prefs),sizingH='fixed',width=190,mainAlign='max')
 else:
  # Top and bottom chrome are invariant. Keep a 16px inset ahead of bottom tabs.
  b.set(p,paddingBottom=16)
  for a in c(content):
   if a['name'] in ['Review actions','Publish actions','Decision']:wide(b,a)
  if k in keys or k.startswith('photo-'):
   intro=c(content)[2];ref=child(content,'Reference');img=c(ref)[0];b.set(num(intro),minHeight=96);b.set(num(ref),sizingV='fill',mainAlign='center',gap=8)
   # Use extra room for photos on one-image lessons. All actions share one baseline.
   wp=312 if len(c(ref))==3 else 292;b.add('transform.scale',ids=[num(img)],factor=wp/img['width'])
   if k in ('cpu','photo-cpu'):change(b,c(ref)[1],TITLES[0]+('  ·  top' if k=='cpu'else '  ·  contacts'))
  if k.startswith('anatomy-'):
   b.set(p,gap=16);ls=child(content,'Pin labels');b.set(num(ls),gap=12,sizingV='fill',mainAlign='center')
  if k.startswith('read-'):
   nodes=c(content);row=b.frame(p,'Reading points','f','f',gap=16);group(b,content,nodes[5:-1],row,5)
  if k=='edit-media':
   img=child(content,'Photo / ram');b.add('transform.scale',ids=[num(img)],factor=358/img['width']);b.set(num(c(content)[4]),sizingH='fill',textAlign='center')
  if k in ('editor','edit-media','edit-questions'):b.set(num(c(content)[-1]),sizingH='fill')
  if k in ('editor','edit-media','edit-questions','review'):
   row=child(content,'Editor tabs')if k!='review' else None
   if row:
    for tab in c(row):
     if not tab.get('interactions'):b.set(num(tab),stroke=paint('Control'),strokeWeight=1,strokeAlign='inside')
 if k.startswith('quiz-'):
  _,part,q=k.split('-');j=int(q)-1;ts=DATA['en'if en else'id'][part]['qs'][j];right='ABCD'[order(part,j).index(ts['answer'])];col=content if m else find(content,'Question');bar=child(col,'Progress');foot=child(col,'Next action');label,val,spot=c(foot);wrap=b.row(num(foot),'Selected response',gap=8);group(b,foot,[label,val],wrap);change(b,label,z('Pilihan','Choice'));b.set(num(val),width=24);b.set(num(label),name='Choice label',characters=z('Pilihan','Choice')); b.set(num(bar),height=48,sizingV='fixed');
  if not m:
   b.set(num(c(col)[2]),minHeight=80)
   side=find(content,'Current topic');back,art,head,note=c(side)
   if k in photos or k=='quiz-cpu-1':
    b.add('edit.delete',ids=ids(c(art)));b.set(num(art),name='Reference images',fill='none',layout='horizontal',gap=12)
   if k=='quiz-cpu-1':
    change(b,head,z('Kenali komponen','Identify the part'));b.set(num(head),sizingH='fill');b.set(num(art),layout='vertical')
    for pair in [('ram','storage'),('cpu','board')]:
     rr=b.row(num(art),'Component choices','f',126,gap=12)
     for t in pair:
      box=b.row(rr,t,'f',126,main='center',fill=tiles[keys.index(t)],r=16);b.add('transform.scale',ids=[b.inst(box,C['thumb'+t])],factor=1.35)
  elif k=='quiz-cpu-1':b.add('instance.setProperties',ids=[num(c(bar)[0])],properties={'Label':z('Kembali ke materi','Back to lesson')})
  if k in photos:
   pics=photos[k];row=b.row(num(col),'Question reference','f',gap=12,main='center')if m else num(art)
   if m:b.add('node.reorder',id=row,index=3)
   if not m:b.set(row,height=304 if len(pics)==1 else 176)
   for u in pics:
    w=152 if m else (166 if len(pics)>1 else 344);box=b.frame(row,'Model reference',w,gap=4,cross='center');graphic(b,box,'pic'+str(u),w)
    b.text(box,('Jacek Halicki'if u!=4 else 'PantheraLeo1359531') if m else TITLES[u],'Meta' if m else 'Label','Muted')
    if not m:b.text(box,BY[u],'Meta','Muted')
  # Updated status is recomputed for every answer, including retries and changed choices.
  go=c(spot)[1];acts=[sv('Review'+str(j),expr='answer'),dict(type='conditional',blocks=[dict(expression='answer == "'+right+'"',actions=[sv('Score',expr='Score + 1'),sv('Miss'+str(j),False)]),dict(actions=[sv('Miss'+str(j),True)])])]+clearQ()+[dict(type='navigate',dest=go['interactions'][0]['actions'][-1]['dest'])];b.add('proto.interaction.set',id=num(go),index=0,actions=acts)
 for source,dest in d['links']:
  if dest.endswith('-1') and 'quiz-'in dest and dest[:5]==key[:5]:
   target=flow[dest];b.add('proto.interaction.set',id=source,index=0,actions=resetQuiz(target['k'].split('-')[1])+[sv('Miss'+str(j),False) for j in range(5)]+[dict(type='navigate',dest=target['t'])])
 if k.startswith('result-'):
  owner=content if m else find(content,'Answer key');part=k.split('-')[1];summary=content if m else find(content,'Summary');note=next(i for i in c(summary)if i.get('characters','').startswith(('Open the lesson','Buka materi')));change(b,note,z('Tanda × menunjukkan jawaban yang salah.','A × marks each incorrect answer.'))
  for j,(title,detail) in enumerate(notes[part][en]):
   row=child(owner,'Review '+str(j+1));info,ans,correct=c(row);status=b.row(num(row),'Result marker',20,24,main='center');b.add('node.reorder',id=status,index=1);miss=b.row(status,'Incorrect',20,20,r=10,fill='Negative',main='center');glyph(b,miss,'close','Carbon',14);bind(b,miss,'visible','Miss'+str(j));
   if m:
    b.set(num(info),width=24,sizingH='fixed',fill=paint('Muted'));b.add('style.apply',ids=[num(info)],style='Label');box=b.frame(num(row),'Answer note','f',gap=0);b.add('node.reorder',id=box,index=1);b.text(box,title,'Action');b.text(box,detail,'Small','Muted','f');
   else:
    detailNode=c(owner)[c(owner).index(row)+1];b.set(num(detailNode),width=612);b.set(num(info),name='Question '+str(j+1))
  if m:b.set(p,gap=12);b.set(num(child(content,'Review actions')),paddingTop=8)
 if not m and (k.startswith('edit')or k=='review'):
  tab=next((a for a in walk(content)if a['name']=='Editor tabs'),None)
  if tab:
   for a in c(tab):
    if not a.get('interactions'):b.set(num(a),stroke=paint('Control'),strokeWeight=1,strokeAlign='inside')
examples=['id.m.home','en.d.home','id.d.quiz-cpu-1','id.m.quiz-cpu-1','en.m.quiz-storage-5','id.m.quiz-board-5','en.d.quiz-storage-5','id.d.quiz-board-5','en.m.result-ram','id.m.result-cpu','id.d.result-storage','en.d.result-cpu','en.m.read-ram','id.m.anatomy-storage','en.m.storage','id.m.board','id.m.editor','en.m.edit-media','id.m.review','en.m.anatomy-cpu']
choices=list(flow) if full else examples
for start in range(0,len(choices),24):
 b=Batch(f,'Quiz references, verdicts and responsive alignment '+str(start+1));
 for key in choices[start:start+24]:update(b,key,flow[key])
 print(start,len(b.ops),flush=True);b.send()
print('refit',str(f.cmd('text.refit'))[:240]);print(f.save(out));print(sha(out));
if not full:
 for key in examples:f.snap(flow[key]['t'],'precheck/two-'+key+'.png')
 f.batch('Incorrect state inspection, not saved',[dict(command='variable.set',params=dict(variable=var,value=val)) for var,val in [('Miss3',True),('Score',4),('Review0','B'),('Review1','D'),('Review2','A'),('Review3','A'),('Review4','B')]])
 for key in ('id.m.result-cpu','en.d.result-cpu'):f.snap(flow[key]['t'],'precheck/feedback-'+key+'.png')
