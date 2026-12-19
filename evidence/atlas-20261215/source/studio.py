from kit import *
DATA=json.load(open('content.json'))
for k,v in DATA['en'].items():v['qs']=[dict(zip(['q','options','answer','why'],q))for q in v['qs']]
NAMES=[['CPU','RAM','Motherboard','Storage'],['CPU','RAM','Motherboard','Storage']]
BLURBS=[['Menjalankan instruksi','Menampung data aktif','Menghubungkan komponen','Menyimpan berkas'],['Executes instructions','Holds active data','Connects components','Stores files']]
NAV=[['Jelajah','Riwayat','Kelola','Tinjau'],['Explore','History','Manage','Review']];NAVKEYS=['home','history','editor','review'];NAVIC=['book','history','manage','review'];
ART=exploded();SIZES={'logo':64,'mono':64,'anatomy':620,**{k:360 for k in keys}}
PHOTOS=['cpu','cpu-back','ram','motherboard','ssd-2p5','ssd-open']; TITLES=['Intel Core i7-12700KF','Intel Core i7-12700KF','DDR4 DIMM','ASRock A320M-DVS R4.0','Samsung 870 QVO','Patriot P210'];BY=['Jacek Halicki','Jacek Halicki','ElooKoN','Jacek Halicki','PantheraLeo1359531','Jacek Halicki'];C={};
def ui(en,a,b):return b if en else a
def graphic(b,p,key,w):
 t=b.inst(p,C[key]);
 if SIZES[key]!=w:b.add('transform.scale',ids=[t],factor=w/SIZES[key])
 return t
def glyph(b,p,key,ink='Ink',w=20):
 c=key+'.'+ink
 if c in C:return graphic(b,p,c,w)
 return b.art(p,key,icon(key,ink),w)
def button(b,p,text,style='primary',dest=None,wide=False):
 t=b.inst(p,C[style],{'Label':text},**({'sizingH':'fill'} if wide else {}))
 if dest:b.link(t,dest)
 return t
def kicker(b,p,s,ink='Accent'):
 g=b.row(p,'Section label',gap=8);glyph(b,g,'chip',ink,20);b.text(g,s,'Meta',ink);return g
def photo(b,p,idx,w,h):
 a=b.frame(p,TITLES[idx],w,h,fill='Paper',r=16,cross='center',main='center');path=root/'assets/optimized'/(PHOTOS[idx]+'.webp');return b.add('image.place',name=TITLES[idx],data=base64.b64encode(path.read_bytes()).decode(),parent=a,width=w-32,height=h-32,mode='fit')
def artNotes(b,p,en,w=556,comp=False):
 a=b.frame(p,'Anatomy / '+('EN' if en else 'ID'),w,w*432/620,comp=comp);graphic(b,a,'anatomy',w)
 for name,x,y in zip(['Heat spreader','Silicon die','Substrate']if en else ['Heat spreader','Silicon die','Substrate'],[8,498,14],[33,139,298]):
  label=b.text(a,name,'Label','Muted');b.set(label,absolute=True,x=x*w/620,y=y*w/620)
 return a

def shell(f):
 # Reuse all 64 original route and library roots and six existing primary/secondary/text masters.
 o=f.open(P/'CL15-input.figcraft');f.call('inspect_document',depth=2,outline=True);f.cmd('file.saveVersion',name='CompoLearn • original 64 frames',description='Source before the identity and layout update.');
 b=Batch(f,'Refresh semantic variables • local content only');known.clear();C.clear();names=[v['name']for v in f.cmd('variable.list')['variables']]
 for n,v in T.items():
  if n in names:b.add('variable.set',variable=n,value=v)
  else:b.add('variable.create',collection='CompoLearn Tokens',name=n,type='color',value=v)
 for i in [4,8,12,16,24,32,48,64,96]:b.add('variable.create',collection='CompoLearn Tokens',name='Space/'+str(i),type='number',value=i)
 for n,typ,v in [('Score','number',0),('Selected','string',''),('Ready','boolean',False),('Empty','boolean',True)]+[('Choice'+str(j),'boolean',False)for j in range(4)]+[('Review'+str(j),'string','—') for j in range(5)]:b.add('variable.create',collection='Prototype State',name=n,type=typ,value=v)
 b.add('page.rename',id=1,name='01   Learning studio     /     ID + EN');b.add('page.setBackground',id=1,color='#3D4149');b.send();
 library=f.cmd('page.add',name='02   Logo, hardware & components')['id'];f.cmd('page.setBackground',id=library,color='#3D4149');
 b=Batch(f,'Preserve route IDs, flow starts, master IDs and media');masters=[1961,1964,1967,4020,4023,4026];systems=[i for n,i in old.items() if n.startswith('system')];b.add('node.reparent',ids=masters,parent=library);b.add('node.reparent',ids=systems,parent=library);b.add('edit.delete',ids=[c for i in masters+list(old.values())for c in before[str(i)]['children']]);b.send();return library

def boardroot(b,id,name,x,y,w=1440,h=960):
 b.set(id,name=name,x=x,y=y,width=w,height=h,layout='vertical',sizingH='fixed',sizingV='fixed',gap=32,padding=48,fill=paint('Canvas'),clip=False);return id

def identity(f):
 b=Batch(f,'Identity • Core monogram, type, signature and app icon');p=boardroot(b,1854,'01    Core   /   Identity',0,0);r=b.row(p,'Signature','f',360,pad=48,fill='Surface',r=32,main='spaceBetween');g=b.row(r,'Lockup',gap=16);C['logo']=b.art(g,'Brand / Core',logo(),128,True);SIZES['logo']=128;b.text(g,'CompoLearn','Feature');ap=b.frame(r,'Brand / App icon',208,208,fill='Accent',r=48,cross='center',main='center',comp=True);C['app']=ap;SIZES['app']=208;C['mono']=b.art(ap,'Brand / Knockout',logo(True),132,True);SIZES['mono']=132
 m=b.row(p,'Identity placements','f',gap=24);g=b.frame(m,'Small sizes',416,248,pad=32,gap=24,fill='Surface',r=24);b.text(g,'Optical sizes','Title');u=b.row(g,'Core',gap=24);[graphic(b,u,'logo',x) for x in (24,32,40,56,72)];b.text(g,'24   /   32   /   40   /   56   /   72 px','Small','Muted');r=b.frame(m,'Nav locks','f',248,pad=32,gap=16,fill='Surface',r=24);b.text(r,'Navigation','Title');
 for j in [0,1]:
  s=b.row(r,'Brand / '+('Phone'if j else 'Desktop'),h=48,gap=8,comp=True);C['brand'+str(j)]=s;graphic(b,s,'logo',32 if j else 40);b.text(s,'CompoLearn','Subtitle'if j else 'Wordmark')
 u=b.frame(m,'Single colour',256,248,fill='Ink',r=24,cross='center',main='center');graphic(b,u,'mono',124)
 row=b.row(p,'Core palette','f',gap=16)
 for k in ['Canvas','Surface','Muted','Ink','Accent']:
  q=b.frame(row,k,'f',144,gap=4,pad=24,r=16,fill=k,border='Line' if k=='Canvas'else None,main='max');col='Ink' if k in ('Canvas','Surface')else 'Carbon';b.text(q,k,'Action',col);b.text(q,T[k],'Small',col)
 b.send();C.update({k:b.ref(t)for k,t in C.items()});return p

def drawings(f):
 b=Batch(f,'Artwork • exploded assembly, processor, DIMM, board, SATA');p=boardroot(b,4822,'02    Hardware   /   Exploded view & parts',1536,0,1440,1056);top=b.row(p,'Diagram and caption','f',gap=64,main='center');C['anatomy']=b.art(top,'Anatomy / CPU',ART,620,True);s=b.frame(top,'Breakdown',544,gap=24);kicker(b,s,'COMPONENT ATLAS');b.text(s,'Inside the processor','Display');
 for i,(name,desc) in enumerate([('Heat spreader','Spreads heat across the contact surface.'),('Silicon die','Contains the logic that executes instructions.'),('Substrate','Connects the die to contacts on the package.')]):
  r=b.row(s,name,gap=16);b.text(r,'0'+str(i+1),'Label','Accent');col=b.frame(r,'Layer',gap=4);b.text(col,name,'Action');b.text(col,desc,'Body','Muted')
 b.rect(p,'Divider','f',1,'Line');b.text(p,'Component illustrations','Headline');row=b.row(p,'Illustration masters','f',gap=16)
 for j,k in enumerate(keys):
  t=b.frame(row,NAMES[1][j],324,352,gap=8,main='center',cross='center',fill=tiles[j],r=24);C[k]=b.art(t,'Hardware / '+NAMES[1][j],arts[j],300,True);SIZES[k]=300;b.text(t,NAMES[1][j],'Title','Tile ink');b.text(t,BLURBS[1][j],'Small','Tile note')
 b.send();C.update({k:b.ref(t)for k,t in C.items()});return p

def controls(f):
 b=Batch(f,'Reusable navigation, actions, fields and control states');p=boardroot(b,1914,'03    Actions   /   Controls and feedback',0,1056,1440,1024);b.text(p,'Controls','Display');components={};nav=b.row(p,'Navigation and tools',gap=24)
 for ic in ICON:
  k=ic+'.Ink';C[k]=b.art(nav,'Icon / '+ic,icon(ic),24,True);SIZES[k]=24
 for j in (0,1):
  r=b.row(p,'Core actions '+['ID','EN'][j],gap=16);b.text(r,['ID','EN'][j],'Label','Muted',48)
  for k,name,fill,fg,ma in [('primary',ui(j,'Mulai kuis','Start quiz'),'Accent','Carbon',1961),('secondary',ui(j,'Lihat materi','View lesson'),'Surface raised','Ink',1964),('text',ui(j,'Lihat indeks','View index'),None,'Accent',1967),('start',ui(j,'Mulai belajar','Start learning'),'Accent','Carbon',None),('back',ui(j,'Kembali','Go back'),None,'Muted',None),('index',ui(j,'Lihat indeks','View index'),None,'Accent',None)]:
   key=k+('en' if j else '');pr=dict(name='Action / '+k+' / '+['ID','EN'][j],height=48,layout='horizontal',sizingH='hug',sizingV='fixed',gap=8,padding=[0,24,0,24] if fill else [0,4,0,4],mainAlign='center',crossAlign='center',fill=paint(fill)if fill else 'none',clip=False,cornerRadius=24)
   if ma:
    comp=ma+2059*j;b.add('node.reparent',ids=[comp],parent=r);b.set(comp,**pr)
   else:comp=b.add('node.create',type='component',name=pr['name'],parent=r,props=pr,select=False)
   if k=='back':glyph(b,comp,'prev',fg)
   if k=='index':glyph(b,comp,'list',fg)
   t=b.text(comp,name,'Action',fg);b.add('component.addProperty',id=comp,name='Label',type='text',layer=t)
   if k=='start':glyph(b,comp,'next',fg)
   components[key]=comp
 r=b.row(p,'Button states',gap=16);b.text(r,'Press','Label','Muted',48)
 variants=[]
 for n,col,fg in [('Default','Accent','Carbon'),('Hover','Hover','Carbon'),('Pressed','Press','Carbon'),('Focus','Accent','Carbon'),('Disabled','Surface raised','Muted'),('Loading','Surface','Muted')]:
  v=b.row(r,'State='+n,h=48,pad=[0,24,0,24],fill=col,r=24,comp=True,border='Ink' if n=='Focus'else None);b.text(v,'Loading…' if n=='Loading'else 'Start quiz','Action',fg);variants.append(v);components['v'+n]=v
 b.text(p,'Forms and feedback','Title');s=b.row(p,'Controls','f',gap=24,cross='min');
 for n,fg,fill,bd,ic,desc in [('Default','Ink','Surface','Control','person','Nadia Pratama'),('Focus','Ink','Surface','Accent','manage','Random Access Memory'),('Error','Negative','Surface','Negative','info','Enter a profile name.'),('Saved','Positive','Surface',None,'check','Draft saved on this device.')]:
  q=b.frame(s,n,'f',gap=12);b.text(q,n,'Label','Muted');v=b.row(q,'Field / '+n,312,56,12,[0,16,0,16],fill=fill,r=12,comp=True,border=bd);glyph(b,v,ic,fg);t=b.text(v,desc,'Body',fg);b.add('component.addProperty',id=v,name='Value',type='text',layer=t);components['field'+n]=v
 b.text(p,'Navigation states','Title');
 for en in (0,1):
  v=b.row(p,'Tab items','f',gap=12)
  for mob in (0,1):
   for i in range(4):
    active=(i==0);x=b.frame(v,'Nav / '+NAV[en][i]+(' / Compact'if mob else ''),84 if mob else None,56 if mob else 44,d='vertical'if mob else 'horizontal',gap=4 if mob else 8,pad=0 if mob else [0,16,0,16],cross='center',main='center',r=24,fill='Surface raised' if active and not mob else None,comp=True);glyph(b,x,NAVIC[i],'Accent'if active else 'Muted',22 if mob else 20);b.text(x,NAV[en][i],'Meta'if mob else 'Label','Accent' if active else 'Muted');components[f'nav{en}{mob}{i}']=x
 b.send();C.update({k:b.ref(t)for k,t in {**C,**components}.items()});return p
