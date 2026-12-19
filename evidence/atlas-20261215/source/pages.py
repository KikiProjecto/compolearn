from anatomy import *
import time

def load(f,name='library'):
 a=json.load(open('comps.json' if name=='library' else 'system.json'));known.update(a['styles']);C.update(a['C']);SIZES.update(a['sizes']);f.open(P/f'CL15-{name}.figcraft');f.call('inspect_document',depth=1,outline=True);return a['lib']
def idkey(en,m,k):return ('en' if en else 'id')+('.m.' if m else '.d.')+k

def family(f):
 b=Batch(f,'Specimens • active navigation, segmented controls, hardware tiles');p=boardroot(b,3913,'04    Navigation   /   Selections',1536,1152,1440,944);b.text(p,'Wayfinding','Display');b.text(p,'Top-level destinations keep the same order on compact screens.','Lead','Muted');co={}
 for en in (0,1):
  v=b.row(p,'Active and resting controls',gap=12)
  for mob in (0,1):
   for i in range(4):
    active=i>0;x=b.frame(v,'Nav / '+NAV[en][i]+(' / Compact'if mob else '')+(' / Selected' if active else ' / Idle'),84 if mob else None,56 if mob else 44,d='vertical'if mob else 'horizontal',gap=4 if mob else 8,pad=0 if mob else [0,16,0,16],cross='center',main='center',r=24,fill='Surface raised' if active and not mob else None,comp=True);glyph(b,x,NAVIC[i],'Accent'if active else 'Muted',22 if mob else 20);b.text(x,NAV[en][i],'Meta'if mob else 'Label','Accent' if active else 'Muted');co[f'alt{en}{mob}{i}']=x
 r=b.row(p,'Language & account',gap=24)
 for en in (0,1):
  n=b.row(r,'Language / '+['ID','EN'][en],gap=8,r=32,fill='Surface',comp=True);co['lang'+str(en)]=n
  for j in (0,1):
   v=b.row(n,'Language '+['ID','EN'][j],44,44,r=22,fill='Ink'if j==en else None,main='center');b.text(v,['ID','EN'][j],'Label','Carbon'if j==en else 'Muted')
 v=b.row(r,'Account / Guest',44,44,fill='Surface raised',r=22,main='center',comp=True);glyph(b,v,'person','Ink',22);co['profile']=v
 b.rect(p,'Rule','f',1,'Line');b.text(p,'Picture and caption','Title');r=b.row(p,'Lesson thumbnails',gap=24)
 for i,k in enumerate(keys):
  c=b.row(r,'Preview / '+k,112,88,fill=tiles[i],r=16,main='center',comp=True);graphic(b,c,k,104);co['thumb'+k]=c
  v=b.row(r,'Row / '+k,64,56,fill=tiles[i],r=12,main='center',comp=True);graphic(b,v,k,60);co['mini'+k]=v
 b.text(p,'Selected answer','Title');row=b.row(p,'Radio states',gap=16)
 for j in range(4):
  g=b.row(row,'Answer / '+chr(65+j),44,44,r=22,main='center',fill='Surface raised',comp=True,border='Control');b.text(g,chr(65+j),'Action');co['radio'+str(j)]=g
 v=b.row(row,'Answer / Selected',44,44,r=22,main='center',fill='Accent',comp=True);glyph(b,v,'check','Carbon',24);co['radiocheck']=v
 b.send();C.update({k:b.ref(v) for k,v in co.items()});
 for en in (0,1):
  b=Batch(f,'Atlas / lesson tile masters '+str(en));p=boardroot(b,[4887,3973][en],('05' if not en else '06')+'   Atlas   /   '+['ID','EN'][en],3072,en*1060,1440,960);b.text(p,ui(en,'Koleksi komponen','Component collection'),'Display');co={}
  for m in (0,1):
   r=b.row(p,'Compact' if m else 'Desktop','f',gap=12 if m else 16)
   for j,k in enumerate(keys):
    n=('Compact' if m else 'Desktop')+' / '+NAMES[en][j]+' / '+['ID','EN'][en];t=b.frame(r,n,173 if m else 288,176 if m else 296,pad=12 if m else 16,main='spaceBetween',cross='center',fill=tiles[j],r=20 if m else 24,comp=True);co['card'+str(en)+str(m)+k]=t;h=b.row(t,'Index','f',main='spaceBetween');b.text(h,'0'+str(j+1),'Label','Tile note');
    if m:glyph(b,h,'up','Tile ink',18)
    else:
     badge=b.row(h,'Open',32,32,fill='Tile ink',r=16,main='center');glyph(b,badge,'up',tiles[j],18)
    graphic(b,t,k,138 if m else 224);g=b.frame(t,'Title','f',gap=4);b.text(g,NAMES[en][j],'Subtitle' if m else 'Title','Tile ink');
    if not m:b.text(g,BLURBS[en][j],'Small','Tile note')
  b.rect(p,'Rule','f',1,'Line');b.text(p,ui(en,'Panduan materi','Reading guide'),'Title');b.text(p,ui(en,'Ilustrasi menunjukkan fungsi komponen. Foto di setiap materi memperlihatkan model tertentu.','Illustrations explain the role of each part. Lesson photos show specific hardware models.'),'Body','Muted');b.send();C.update({k:b.ref(v)for k,v in co.items()});
 b=Batch(f,'Source photography • six embedded editorial images');p=boardroot(b,1991,'07    Photography   /   Models & credits',4608,0,1440,1120);b.text(p,'Photo index','Display');b.text(p,'Wikimedia Commons   /   WebP derivatives   /   Separate examples, including an Intel CPU and an AMD motherboard.','Body','Muted');co={}
 for j in (0,1):
  row=b.row(p,'Media plates',gap=24)
  for l in range(3):
   idx=j*3+l;d=b.frame(row,TITLES[idx],432,gap=8);co['pic'+str(idx)]=b.frame(d,'Photo / '+PHOTOS[idx],432,308,fill='Paper',main='center',cross='center',r=16,comp=True);b.add('image.place',parent=co['pic'+str(idx)],name=PHOTOS[idx],width=400,height=276,mode='fit',data=base64.b64encode((root/'assets/optimized'/(PHOTOS[idx]+'.webp')).read_bytes()).decode());SIZES['pic'+str(idx)]=432;b.text(d,TITLES[idx],'Action');b.text(d,BY[idx]+('  ·  CC BY 4.0' if idx==4 else '  ·  CC BY-SA 4.0'),'Small','Muted')
 b.send();C.update({k:b.ref(v)for k,v in co.items()});
 b=Batch(f,'Interactive states • anatomy notes and type system');p=boardroot(b,4050,'08    Reading   /   Anatomy & type',4608,1216,1440,1120);b.text(p,'Anatomy','Display');r=b.row(p,'Localised callouts',gap=48);
 for j in (0,1):C['hero'+str(j)]=artNotes(b,r,j,568,True)
 b.rect(p,'Rule','f',1,'Line');r=b.row(p,'Type roles',gap=32,cross='min');g=b.frame(r,'Primary',672,gap=12);b.text(g,'Pelajari perangkat.','Feature');b.text(g,'Komponen komputer','Display');b.text(g,'Bagian utama','Headline');b.text(g,'CPU dan RAM','Title');b.text(g,'Kuis selesai','Subtitle');b.text(g,'Lihat cara kerja komponen.','Lead','Muted');q=b.frame(r,'Secondary',576,gap=16);b.text(q,'Geist   /   OFL   /   400, 500, 600, 700','Action');b.text(q,'80 / 100','Digit','Accent');b.text(q,'The CPU runs instructions. RAM keeps active data nearby.','Body');b.text(q,'Read the lesson','Action');b.text(q,'Hardware example • DDR4 DIMM','Small','Muted');b.text(q,'Quiz history','Label');b.text(q,'HARDWARE ATLAS','Meta','Accent');b.send();C.update({k:b.ref(v)for k,v in C.items()});
 # Component states as a native set. Keep the detached state samples on the action board for visual inspection.
 b=Batch(f,'Control variants • primary actions');p=b.frame(None,'09    Interaction   /   Primary button',1440,536,gap=32,pad=48,fill='Canvas',pos=(0,2176));b.text(p,'Primary button','Display');b.text(p,'Focus, pointer and loading states share the same label property.','Body','Muted');r=b.row(p,'State shelf','f',152,main='center');vs=[]
 for j,(n,col,fg) in enumerate([('Default','Accent','Carbon'),('Hover','Hover','Carbon'),('Pressed','Press','Carbon'),('Focus','Accent','Carbon'),('Disabled','Surface raised','Muted'),('Loading','Surface','Muted')]):
  v=b.row(r,'State='+n,168,48,fill=col,r=24,comp=True,border='Ink' if n=='Focus'else None,main='center');t=b.text(v,'Loading…' if n=='Loading'else 'Start quiz','Action',fg);vs.append(v)
 b.set(r,gap=24);b.send();vs=[b.ref(v)for v in vs];style=f.cmd('component.combineVariants',ids=vs);print('variant set',style);sid=style['id'];f.cmd('node.set',ids=[sid],props=dict(name='Primary button',stroke='none'));f.cmd('component.addProperty',id=sid,name='Label',type='text',default='Start quiz');
 for vi in vs:
  child=f.call('get_node',id=vi,depth=1)['children'][0];f.cmd('component.bindProperty',layer=child['id'],property='Label',field='characters')
 C['set']=sid
 for i,tr,j in [(0,'mouseEnter',1),(1,'mouseLeave',0),(1,'mouseDown',2),(2,'mouseUp',1),(2,'mouseLeave',0)]:f.cmd('proto.interaction.add',id=vs[i],trigger={'type':tr},action={'type':'changeTo','dest':vs[j]},transition={'type':'dissolve'},durationMs=120,easing='easeOut')
 b=Batch(f,'State instance • pressed, hover and release');r=b.row(b.ref(p) if False else f.call('get_node',id=sid,depth=0)['id'],'dummy') if False else None
 return sid

def home(b,p,m,en):
 if m:
  g=b.frame(p,'Lead','f',gap=8);b.text(g,ui(en,'Kenali isi komputer.','Inside your computer.'),'Headline');b.text(g,ui(en,'Pilih komponen, lalu coba kuisnya.','Pick a part, then try a quiz.'),'Body','Muted');
  g=b.frame(p,'Collection','f',gap=12)
  for i in (0,2):
   r=b.row(g,'Lessons','f',gap=12)
   for j in (i,i+1):b.link(b.inst(r,C['card'+str(en)+'1'+keys[j]]),keys[j])
  h=b.row(p,'Learning actions','f',gap=12);btn(b,h,ui(en,'Mulai belajar','Start learning'),'start','cpu',en,True);btn(b,h,ui(en,'Indeks','Index'),'index','catalog',en)
  b.text(p,ui(en,'Profil lokal menyimpan hasil kuis di perangkat ini.','A local profile saves quiz scores on this device.'),'Small','Muted',w='f')
 else:
  r=b.row(p,'Introduction','f',404,main='spaceBetween');g=b.frame(r,'Start learning',568,gap=24);kicker(b,g,ui(en,'ATLAS KOMPONEN','COMPONENT ATLAS'));b.text(g,ui(en,'Kenali isi\nkomputer.','Inside your\ncomputer.'),'Feature');b.text(g,ui(en,'Pelajari cara kerja empat komponen utama, lalu uji pemahamanmu lewat kuis singkat.','See how four essential parts work together, then test your knowledge with a short quiz.'),'Lead','Muted',w=488);u=b.row(g,'Learning actions',gap=24);btn(b,u,ui(en,'Mulai belajar','Start learning'),'start','cpu',en);btn(b,u,ui(en,'Lihat indeks','View index'),'index','catalog',en);b.link(b.inst(r,C['hero'+str(en)]),'anatomy-cpu');
  grid=b.frame(p,'Lesson library','f',gap=16);head=b.row(grid,'Section','f',main='spaceBetween');b.text(head,ui(en,'Pilih komponen','Choose a component'),'Title');b.text(head,ui(en,'5 soal per materi','5 questions per lesson'),'Small','Muted');row=b.row(grid,'Cards','f',gap=16)
  for k in keys:b.link(b.inst(row,C['card'+str(en)+'0'+k]),k)
  r=b.row(p,'Local history','f',gap=8);glyph(b,r,'lock','Muted',16);b.text(r,ui(en,'Hasil kuis hanya tersimpan di perangkat ini saat kamu menggunakan profil lokal.','Quiz results stay on this device when you use a local profile.'),'Small','Muted')

def btn(b,p,s,style,dest,en,wide=False):return button(b,p,s,style+('en' if en else ''),dest,wide)
def nav(b,p,m,en,active):
 n=b.row(p,'Navigation',358 if m else None,64 if m else 48,gap=4 if m else 8,main='center',fill='Surface' if m else None,r=28 if m else 0)
 for j,k in enumerate(NAVKEYS):
  key=('nav' if (active==j)==(j==0)else 'alt')+str(en)+str(m)+str(j);b.link(b.inst(n,C[key]),k)
 return n

def chrome(b,p,m,en,route):
 active=(1 if route in ['history','sessions','profile'] else 2 if route.startswith('edit')or route in ['saved','gate'] else 3 if route in ['review','approved','revision'] else 0)
 h=b.row(p,'Top bar','f',72 if m else 88,pad=[0,16 if m else 120,0,16 if m else 120],main='spaceBetween');b.link(b.inst(h,C['brand'+str(m)]),'home');
 if not m:nav(b,h,m,en,active)
 n=b.row(h,'Preferences',gap=12 if m else 24);seg=b.row(n,'Language switch',96,44);b.inst(seg,C['lang'+str(en)]);toggle=b.row(seg,'English' if not en else 'Bahasa Indonesia',44,44,absolute=True,x=0 if en else 52,y=0,fill='Surface',r=22,main='center');b.text(toggle,'ID' if en else 'EN','Label','Muted');b.link(toggle,'language');b.link(b.inst(n,C['profile']),'profile');
 if not m:b.rect(p,'Divider','f',1,'Line')
 g=b.frame(p,'Content','f','f',pad=([16,16,8,16] if m else [16,120,16,120]) if route=='home' else ([8,16,8,16] if m else [32,120,32,120]),gap=24 if route=='home'else (16 if m else 24));
 if m:
  r=b.row(p,'Tab bar','f',88,main='center');nav(b,r,m,en,active)
 return g
origkeys={t['id']:t['name'] for t in before.values() if t['type']=='frame'}
def names():
 data={};basecodes=['home','cpu','ram','board','storage','quiz-cpu-1','result-cpu','history','editor','review','approved','revision','gate','saved'];other=[v for k in keys for v in [*(f'quiz-{k}-{i}'for i in range(1,6)),'result-'+k]if v not in basecodes];routes=basecodes+['catalog','photo-cpu','photo-storage','profile','sessions','edit-questions','edit-media']+other+['anatomy-'+k for k in keys]
 for en in range(2):
  for m in range(2):
   codes=[n for n in old if n.startswith('m'if m else 'd')and n.endswith('-en')==bool(en)];assert len(codes)==14
   for i,k in enumerate(routes+(['read-'+k for k in keys] if m else [])):
    j=([0,1,2,3,4,5,6,10,7,8,13,12,11,9] if m else list(range(14)))[i] if i<14 else -1
    t=old[codes[j]] if j>=0 else None;w,h=(390,844) if m else (1440,960);xbase=0 if not m else 6240;ybase=0 if not en else 12864;cols=4 if not m else 5
    x=xbase+(i%cols)*(w+96);y=ybase+(i//cols)*(h+96);key=idkey(en,m,k);data[key]=dict(en=en,m=m,k=k,t=t,x=x,y=y,w=w,h=h,name=('EN' if en else 'ID')+'  /  '+('Phone'if m else 'Desktop')+f'  /  {i+1:02}   '+k.replace('-',' ').capitalize().replace('Cpu','CPU').replace('Ram','RAM').replace(' cpu',' CPU').replace(' ram',' RAM'))
 return data

def skeleton(f,data):
 f.cmd('page.select',id=1);b=Batch(f,'Frame grid • mobile and desktop, both languages');
 for k,d in data.items():
  props=dict(layout='vertical',gap=0,padding=0,fill=paint('Canvas'),sizingH='fixed',sizingV='fixed',clip=False)
  if d['t']:b.set(d['t'],x=d['x'],y=d['y'],width=d['w'],height=d['h'],name=d['name'],**props)
  else:d['t']=b.add('node.create',type='frame',name=d['name'],x=d['x'],y=d['y'],width=d['w'],height=d['h'],props=props,select=False)
 b.send();
 for d in data.values():d['t']=b.ref(d['t'])

def one(f,data,key):
 d=data[key];m,en,k,t=d['m'],d['en'],d['k'],d['t'];b=Batch(f,d['name']);p=chrome(b,t,m,en,k)
 if k=='home':home(b,p,m,en)
 else:inner(b,p,m,en,k,data)
 links=[]
 for ctrl,v in b.links:
  a=idkey(1-en,m,k) if v=='language' else idkey(en,m,v);target=data[a]['t'];act=[]
  if v.startswith('quiz-')and v.endswith('-1'):
   act=resetQuiz(v.split('-')[1])
  if target!=t:b.add('proto.interaction.add',id=ctrl,actions=act+[dict(type='navigate',dest=target)],transition={'type':'dissolve'},durationMs=180,easing='easeOut');links.append((ctrl,a))
 b.send();d['links']=[[b.ref(src),dst] for src,dst in links];return t

def sv(v,value=None,expr=None):return {'type':'setVariable','variable':v,**({'expression':expr}if expr else {'value':value})}
def clearQ():return [sv('answer','—'),sv('Ready',False),sv('Empty',True)]+[sv('Choice'+str(j),False)for j in range(4)]
def resetQuiz(k):return [sv('Score',0),sv('quizTopic',k)]+clearQ()+[sv('Review'+str(i),'—') for i in range(5)]
def bind(b,t,field,var):b.add('variable.bind',ids=[t],field=field,variable=var)
def order(k,i):
 pos=([1,3,0,2,1],[2,1,3,0,2],[3,2,1,3,0],[1,0,2,1,3])[keys.index(k)][i];return [(j-pos)%4 for j in range(4)]
def caption(b,p,m,en,s,back='home',label=None):
 r=b.row(p,'Breadcrumb','f',48,main='spaceBetween');btn(b,r,label or ui(en,'Jelajah','Explore'),'back',back,en);b.text(r,s,'Label','Muted');return r
def nameplate(b,p,m,en,k):
 g=b.row(p,'Selected lesson','f',gap=16);b.inst(g,C['mini'+k] if m else C['thumb'+k]);u=b.frame(g,'Identity','f',gap=4);b.text(u,NAMES[en][keys.index(k)],'Title' if m else 'Display');b.text(u,DATA['en' if en else 'id'][k]['full'],'Small' if m else 'Body','Muted',w='f')
def lesson(b,p,m,en,k):
 alt=k.startswith('photo-');k=k.split('-')[-1];j=keys.index(k);i=[0,2,3,4][j]+int(alt);t=DATA['en'if en else'id'][k];caption(b,p,m,en,ui(en,'Materi ','Lesson ')+str(j+1)+' / 4','catalog',ui(en,'Indeks','Index'))
 if m:
  nameplate(b,p,m,en,k);b.text(p,t['intro'],'Body','Muted',w=358);side=b.frame(p,'Reference','f',gap=8,cross='center');graphic(b,side,'pic'+str(i),274);b.text(side,TITLES[i],'Label');b.text(side,BY[i]+('  ·  CC BY 4.0' if i==4 else '  ·  CC BY-SA 4.0'),'Small','Muted');
  if k in ['cpu','storage']:btn(b,side,ui(en,'Foto sebelumnya'if alt else 'Foto berikutnya','Previous photo'if alt else 'Next photo'),'text',k if alt else 'photo-'+k,en)
  actions=b.row(p,'Study actions','f',gap=8);btn(b,actions,ui(en,'Lihat bagian','View parts'),'secondary','anatomy-'+k,en,True);btn(b,actions,ui(en,'Baca materi','Read lesson'),'primary','read-'+k,en,True);return
 r=b.row(p,'Reading spread','f',gap=64,cross='min');g=b.frame(r,'Lesson',656,gap=24);nameplate(b,g,m,en,k);b.text(g,t['intro'],'Lead',w=648);b.text(g,t['body'],'Body','Muted',w=648);b.rect(g,'Divider',656,1,'Line');b.text(g,ui(en,'Yang perlu diingat','Key points'),'Title')
 for a,v in enumerate(t['points']):
  s=b.row(g,'Point '+str(a+1),656,gap=16,cross='min');b.text(s,'0'+str(a+1),'Action','Accent');b.text(s,v,'Body',w='f')
 act=b.row(g,'Lesson actions',gap=16);btn(b,act,ui(en,'Mulai kuis','Start quiz'),'start','quiz-'+k+'-1',en);btn(b,act,ui(en,'Lihat bagian','View parts'),'secondary','anatomy-'+k,en);b.text(act,ui(en,'5 soal','5 questions'),'Small','Muted');aside=b.frame(r,'Photographic reference',480,gap=16,fill='Surface',r=24,pad=24);graphic(b,aside,'pic'+str(i),432);note=b.frame(aside,'Credit',432,gap=4);b.text(note,TITLES[i]+(['  ·  '+'top','  ·  '+'contacts'][i] if i<2 else ''),'Subtitle');b.text(note,BY[i]+('  ·  CC BY 4.0' if i==4 else '  ·  CC BY-SA 4.0')+'  ·  Wikimedia Commons','Small','Muted');
 if k in ['cpu','storage']:
  ar=b.row(aside,'Photo controls',432,main='spaceBetween');b.text(ar,'2 / 2' if alt else '1 / 2','Label','Muted');btn(b,ar,ui(en,'Foto sebelumnya'if alt else 'Foto berikutnya','Previous photo'if alt else 'Next photo'),'text',k if alt else 'photo-'+k,en)
 b.rect(aside,'Divider',432,1,'Line');b.text(aside,ui(en,'Istilah penting','Key terms'),'Subtitle')
 for name,explain in t['terms']:
  rr=b.row(aside,name,432,gap=8,cross='min');b.text(rr,name,'Label','Ink',112);b.text(rr,explain,'Small','Muted',312)

def quiz(b,p,m,en,k,data):
 _,part,qn=k.split('-');i=int(qn)-1;ts=DATA['en' if en else'id'][part];q=ts['qs'][i];seq=order(part,i);right=chr(65+seq.index(q['answer']));title=NAMES[en][keys.index(part)];z=lambda a,c:ui(en,a,c)
 if m:col=p
 else:
  shell=b.row(p,'Quiz workspace','f',gap=64,cross='min',pad=[24,0,0,0]);s=b.frame(shell,'Current topic',344,gap=24);btn(b,s,z('Kembali ke materi','Back to lesson'),'back',part,en);art=b.frame(s,title,344,264,fill=tiles[keys.index(part)],main='center',cross='center',r=24);graphic(b,art,part,304);b.text(s,title,'Headline');b.text(s,z('Pilih satu jawaban untuk setiap soal. Skor muncul setelah soal terakhir.','Choose one answer per question. See your score after the last one.'),'Body','Muted',344);col=b.frame(shell,'Question',792,gap=24)
 g=b.row(col,'Progress','f',main='spaceBetween');
 if m:btn(b,g,title,'back',part,en)
 else:b.text(g,z('Uji pemahaman','Quick quiz'),'Subtitle')
 b.text(g,z('Soal ','Question ')+qn+' / 5','Action','Accent');u=b.row(col,'Progress bar','f',4,fill='Line',r=2);b.rect(u,'Progress',int((358 if m else 792)*(i+1)/5),4,'Accent',2);b.text(col,q['q'],'Subtitle' if m else 'Headline',w='f');v=b.frame(col,'Answers','f',gap=8 if m else 12)
 for j,opt in enumerate(seq):
  row=b.row(v,'Option '+chr(65+j),'f',gap=12 if m else 16,pad=[8,12,8,12] if m else [16,24,16,24],fill='Surface',r=16,border='Control');h=b.row(row,'Choice',44,44);b.inst(h,C['radio'+str(j)]);check=b.inst(h,C['radiocheck'],absolute=True,x=0,y=0);bind(b,check,'visible','Choice'+str(j));b.text(row,q['options'][opt],'Body' if m else 'Action',w='f');actions=[sv('answer',chr(65+j)),sv('Empty',False),sv('Ready',True)]+[sv('Choice'+str(x),x==j)for x in range(4)];b.add('proto.interaction.add',id=row,actions=actions,transition={'type':'instant'})
 u=b.row(col,'Next action','f',48,main='spaceBetween');b.text(u,z('Pilihan','Choice')+'  /','Label','Muted');sel=b.text(u,'—','Action','Accent',48);bind(b,sel,'characters','answer');
 spot=b.row(u,'Select before continuing',192 if m else 216,48);lab=z('Lihat hasil','See results')if i==4 else z('Berikutnya','Next question');off=b.row(spot,'No selection',192 if m else 216,48,main='center',fill='Surface raised',r=24);b.text(off,lab,'Action','Muted');bind(b,off,'visible','Empty');on=btn(b,spot,lab,'primary',None,en);b.set(on,absolute=True,x=0,y=0,width=192 if m else 216,sizingH='fixed');bind(b,on,'visible','Ready');dest=data[idkey(en,m,('result-'+part if i==4 else 'quiz-'+part+'-'+str(i+2)))]['t'];commit=[sv('Review'+str(i),expr='answer'),dict(type='conditional',blocks=[dict(expression='answer == "'+right+'"',actions=[sv('Score',expr='Score + 1')])])]+clearQ()+[dict(type='navigate',dest=dest)];b.add('proto.interaction.add',id=on,actions=commit,transition={'type':'dissolve'},durationMs=180,easing='easeOut')

def resultpage(b,p,m,en,k):
 part=k.split('-')[1];z=lambda a,c:ui(en,a,c);t=DATA['en' if en else 'id'][part];
 if m:g=p;r=p
 else:
  spread=b.row(p,'Report','f',gap=64,pad=[24,0,0,0],cross='min');g=b.frame(spread,'Summary',352,gap=24);r=b.frame(spread,'Answer key',784,gap=16)
 kicker(b,g,z('HASIL KUIS','QUIZ RESULTS')+'   /   '+t['name'].upper());s=b.row(g,'Score','f',gap=16,main='spaceBetween');sc=b.row(s,'Correct',gap=8,cross='baseline');val=b.text(sc,'0','Digit' if m else 'Feature');bind(b,val,'characters','Score');b.text(sc,'/ 5','Title','Muted');b.inst(s,C['mini'+part]if m else C['thumb'+part]);b.text(g,z('Buka materi untuk memeriksa jawabanmu.','Open the lesson to review your answers.'),'Body','Muted',w='f');
 def actions():
  u=b.row(g,'Review actions','f',gap=12);btn(b,u,z('Coba lagi','Try again'),'primary','quiz-'+part+'-1',en);btn(b,u,z('Baca materi','Read lesson'),'secondary',part,en)
 if not m:actions()
 b.text(r,z('Tinjau jawaban','Answer review'),'Subtitle'if m else 'Headline');h=b.row(r,'Headings','f',gap=8);b.text(h,z('Soal','Question'),'Label','Muted','f');b.text(h,z('Pilihan','Choice'),'Label','Muted',64,'center');b.text(h,z('Kunci','Key'),'Label','Muted',52,'center');
 for j,q in enumerate(t['qs']):
  if not m:b.rect(r,'Rule','f',1,'Line')
  a=b.row(r,'Review '+str(j+1),'f',gap=8);b.text(a,('0'+str(j+1)+'    '+q['q']) if not m else '0'+str(j+1),'Body',w='f');chosen=b.text(a,'—','Action','Ink',64,'center');bind(b,chosen,'characters','Review'+str(j));b.text(a,chr(65+order(part,j).index(q['answer'])),'Action','Positive',52,'center');
  if not m:b.text(r,q['why'],'Small','Muted',w=624)
 if m:actions()

def info(b,p,m,en,k):
 z=lambda a,c:ui(en,a,c);history=k in ['profile','sessions','history'];case={
 'history':('history','Riwayat kuis','Quiz history','Hasil kuis tamu tidak tersimpan. Gunakan profil lokal untuk menyimpan hasil di peramban ini.','Guest quizzes are temporary. A local profile keeps results in this browser.','Lihat profil','View profile','profile'),
 'profile':('person','Profil lokal','Local profile','Coba profil contoh Nadia untuk melihat riwayat belajar. Buat profil sendiri di versi HTML.','Preview Nadia’s learning history. Create your own profile in the HTML app.','Lihat contoh','Preview history','sessions'),
 'gate':('lock','Versi ini masih privat','This version is private','Draf RAM belum terbit. Setelah ditinjau dan disetujui, versi baru menggantikan materi lama.','This RAM draft is private. After approval, it replaces the published lesson.','Kembali mengedit','Back to editor','editor'),
 'saved':('check','Draf RAM tersimpan','RAM draft saved','Draf ini terpisah dari materi yang sudah terbit. Kirim versi ini agar bisa ditinjau.','This draft is separate from the published lesson. Send this version for review.','Kirim ke peninjau','Send for review','review'),
 'revision':('manage','RAM perlu perbaikan','RAM needs revision','Catatan peninjau: beri contoh data yang hilang saat listrik mati. Versi tayang tetap tersedia.','Reviewer note: give an example of data lost when power is cut. The published version stays available.','Buka editor','Open editor','editor'),
 'approved':('check','Materi RAM terbit','RAM lesson published','Versi RAM yang disetujui kini tersedia di Jelajah bersama lima soal kuis.','The approved RAM lesson and its five questions are now available in Explore.','Lihat RAM','Read RAM lesson','ram')}
 if k=='sessions':
  caption(b,p,m,en,'Nadia  /  '+z('Contoh','Sample'),'profile',z('Profil','Profile'));b.text(p,z('Riwayat kuis','Quiz history'),'Headline'if m else'Display');b.text(p,z('Contoh riwayat lokal. Pilih materi untuk belajar lagi.','Sample local history. Pick a lesson to study again.'),'Body','Muted','f');u=b.frame(p,'Sessions','f',gap=12)
  for j in [2,0,1]:
   v=b.row(u,'Open '+keys[j],'f',gap=16,pad=16,fill='Surface',r=16);b.inst(v,C['mini'+keys[j]]);g=b.frame(v,'Session','f',gap=4);b.text(g,NAMES[en][j],'Action');b.text(g,['9 Dec 2026','8 Dec 2026','10 Dec 2026'][j],'Small','Muted');b.text(v,str(3+j)+' / 5','Action','Accent');glyph(b,v,'chevron','Muted',20);b.link(v,keys[j])
  return
 ic,ti,te,di,de,ai,ae,dest=case[k];b.set(p,mainAlign='center',crossAlign='center');g=b.frame(p,'Status',358 if m else 608,gap=24,pad=24 if m else 48,fill='Surface',r=24);icn=b.row(g,'State',64,64,fill='Surface raised',r=20,main='center');glyph(b,icn,ic,'Accent',32);b.text(g,z('PROFIL LOKAL','ON THIS DEVICE')if history else z('SIMULASI   /   RAM','SIMULATION   /   RAM'),'Meta','Accent');b.text(g,z(ti,te),'Headline' if m else 'Display',w='f');b.text(g,z(di,de),'Body' if m else 'Lead','Muted',w='f');a=b.frame(g,'Actions','f',gap=12,d='vertical' if m else 'horizontal');btn(b,a,z(ai,ae),'primary',dest,en,bool(m));btn(b,a,z('Kembali','Go back'),'secondary',('editor' if k=='saved' else 'review' if k in ['revision','approved'] else 'home'),en,bool(m))

def workspace(b,p,m,en,k):
 z=lambda a,c:ui(en,a,c);review=k=='review';t=DATA['en'if en else'id']['ram'];g=b.row(p,'Section','f',main='spaceBetween');b.text(g,z('Tinjau materi','Review lesson')if review else z('Kelola materi','Manage lessons'),'Title' if m else 'Display');b.text(g,z('Simulasi','Simulation'),'Label','Muted');
 if m:col=p
 else:
  side=b.row(p,'Workspace','f',gap=48,cross='min');l=b.frame(side,'Library',352,gap=16);col=b.frame(side,'Editing well',800,gap=16);b.text(l,z('Antrean','Queue') if review else z('Materi','Lessons'),'Subtitle')
  for j in ([1]if review else range(4)):
   v=b.row(l,'Document','f',gap=16,pad=16,r=16,fill='Surface raised' if j==1 else None);b.inst(v,C['mini'+keys[j]]);meta=b.frame(v,'Title','f',gap=4);b.text(meta,NAMES[en][j],'Action');b.text(meta,(z('Menunggu tinjauan','Pending review') if review else z('Draf','Draft')) if j==1 else z('Tayang','Published'),'Small','Accent'if j==1 else 'Muted');
   if j!=1:glyph(b,v,'up','Muted',20);b.link(v,keys[j])
  if not review:btn(b,l,z('Mengapa draf privat?','Why is this private?'),'text','gate',en)
  b.text(l,z('Contoh alur RAM. Sunting teks dan media di versi HTML.','Sample RAM workflow. Edit text and media in the HTML app.'),'Small','Muted',w=328)
 nameplate(b,col,1,en,'ram');
 if review:
  b.text(col,z('Versi terkunci','Locked submission'),'Label','Accent');b.text(col,t['intro'],'Body',w='f');b.rect(col,'Rule','f',1,'Line');b.text(col,z('Soal 1 dari 5','Question 1 of 5'),'Label','Muted');b.text(col,t['qs'][0]['q'],'Action',w='f');b.text(col,t['qs'][0]['why'],'Body','Muted',w='f');b.text(col,z('Foto DDR4 DIMM  ·  ElooKoN  ·  CC BY-SA 4.0','DDR4 DIMM photo  ·  ElooKoN  ·  CC BY-SA 4.0'),'Small','Muted',w='f');act=b.row(col,'Decision','f',gap=12);btn(b,act,z('Setujui','Approve'),'primary','approved',en);btn(b,act,z('Minta revisi','Request edits'),'secondary','revision',en);return
 r=b.row(col,'Editor tabs','f',gap=8)
 for dest,lab in zip(('editor','edit-questions','edit-media'),(['Materi','Soal','Media'],['Content','Quiz','Media'])[en]):
  g=b.row(r,lab,'f' if m else 136,44,main='center',fill='Surface raised' if k==dest else None,r=12);b.text(g,lab,'Label','Accent' if dest==k else 'Muted');b.link(g,dest)
 if k=='edit-media':
  graphic(b,col,'pic2',288 if m else 432);b.text(col,'DDR4 DIMM   ·   ElooKoN   ·   CC BY-SA 4.0','Small','Muted')
 else:
  fields=[(z('Judul','Title'),'RAM'),(z('Ringkasan','Summary'),t['sub']),(z('Pengantar','Introduction'),t['intro'])] if k=='editor' else [(z('Pertanyaan 1 / 5','Question 1 / 5'),t['qs'][0]['q']),(z('Jawaban benar','Correct answer'),t['qs'][0]['options'][0]),(z('Penjelasan','Explanation'),t['qs'][0]['why'])]
  for name,val in fields:
   field=b.frame(col,'Field','f',gap=4);b.text(field,name,'Label','Muted');valbox=b.row(field,'Sample value','f',pad=[8,12,8,12] if m else [12,16,12,16],fill='Surface',r=12,border='Control',minHeight=44);b.text(valbox,val,'Body',w='f')
 act=b.row(col,'Publish actions','f',gap=12);btn(b,act,z('Simpan draf','Save draft'),'secondary','saved',en);btn(b,act,z('Kirim draf','Submit draft'),'primary','review',en)
 if m:btn(b,col,z('Mengapa draf privat?','Why is this private?'),'text','gate',en)

def inner(b,p,m,en,k,data):
 if k in keys or k.startswith('photo-'):lesson(b,p,m,en,k)
 elif k.startswith('anatomy-') or k.startswith('read-'):study(b,p,m,en,k)
 elif k.startswith('quiz-'):quiz(b,p,m,en,k,data)
 elif k.startswith('result-'):resultpage(b,p,m,en,k)
 elif k=='catalog':
  caption(b,p,m,en,ui(en,'4 materi','4 lessons'));b.text(p,ui(en,'Indeks komponen','Component index'),'Headline' if m else 'Display');u=b.frame(p,'Lesson index','f',gap=12)
  for j,part in enumerate(keys):
   r=b.row(u,NAMES[en][j],'f',gap=12 if m else 24,pad=12 if m else 24,fill='Surface',r=16);b.inst(r,C[('mini' if m else 'thumb')+part]);s=b.frame(r,'Caption','f',gap=4);b.text(s,NAMES[en][j],'Action' if m else 'Title');b.text(s,BLURBS[en][j],'Small'if m else 'Body','Muted',w='f');
   if not m:b.text(r,ui(en,'5 soal','5 questions'),'Label','Muted')
   glyph(b,r,'chevron','Muted',20);b.link(r,part)
 elif k.startswith('edit')or k=='review':workspace(b,p,m,en,k)
 else:info(b,p,m,en,k)

def study(b,p,m,en,k):
 read=k.startswith('read-');part=k.split('-')[1];ind=keys.index(part);nm=NAMES[en][ind];t=DATA['en' if en else 'id'][part];z=lambda i,e:ui(en,i,e)
 caption(b,p,m,en,z('Materi ','Lesson ')+str(ind+1)+' / 4',part,nm)
 if read:
  b.text(p,z('Cara kerja','How it works'),'Headline');b.text(p,t['body'],'Body','Muted',w='f');b.rect(p,'Divider','f',1,'Line');b.text(p,z('Yang perlu diingat','Key points'),'Subtitle');
  for i,s in enumerate(t['points']):
   v=b.row(p,'Key point','f',gap=12,cross='min');b.text(v,'0'+str(i+1),'Action','Accent');b.text(v,s,'Body',w='f')
  row=b.row(p,'Study actions','f',gap=8);btn(b,row,z('Lihat bagian','View parts'),'secondary','anatomy-'+part,en,True);btn(b,row,z('Mulai kuis','Start quiz'),'start','quiz-'+part+'-1',en,True);return
 if m:g=p;v=p;b.set(p,gap=12);b.text(p,z('2.5-inch SATA SSD','2.5-inch SATA SSD') if part=='storage' else z('Bagian utama','Key parts'),'Title');graphic(b,p,'mobilePins'+part,358)
 else:
  row=b.row(p,'Anatomy spread','f',656,gap=64);graphic(b,row,'pins'+part,656);g=b.frame(row,'Legend',480,gap=32);kicker(b,g,z('BAGIAN UTAMA','KEY PARTS'));b.text(g,z('2.5-inch SATA SSD','2.5-inch SATA SSD')if part=='storage' else nm,'Display')
 v=b.frame(g,'Pin labels','f',gap=8 if m else 24)
 for j,pt in enumerate(PARTS[part]):
  r=b.row(v,'Part '+str(j+1),'f',gap=12 if m else 16,cross='min');tag=b.row(r,'Part number',24 if m else 32,24 if m else 32,main='center',r=16,fill=tiles[ind]);b.text(tag,str(j+1),'Label'if m else 'Action','Tile ink');col=b.frame(r,'Part definition','f',gap=0 if m else 4);b.text(col,pt[2+en],'Action' if m else 'Subtitle');b.text(col,pt[4+en],'Small' if m else 'Body','Muted',w='f')
 act=b.row(g,'Study actions','f',gap=8 if m else 16);btn(b,act,z('Baca materi','Read lesson'),'secondary',('read-'+part if m else part),en,bool(m));btn(b,act,z('Mulai kuis','Start quiz'),'start','quiz-'+part+'-1',en,bool(m))
