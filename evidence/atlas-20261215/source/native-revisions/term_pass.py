from read_fig import *
from language import labels
from pages import Batch,known,styles,artNotes,PARTS,OFFSET,line
import re
assert sha(orig)=='2c41209d245981d31487cf024cb8ae12047fd5c9386956baeaa381ae0a3c05d6'
assert not editpath.exists()
x,z=read(orig);n,c,walk,tree,r=nav(z);flows=json.load(open('flow.json'));known.update(styles)
f=Engine();d=f.open(orig);assert not d.get('repairReport');f.call('inspect_document',depth=1,outline=True,allPages=True);assert not f.cmd('text.missingFonts')['families'];f.cmd('page.select',id=4952)
count=collections.Counter()
for page in [4952,1]:
 if page==1:f.cmd('page.select',id=page)
 b=Batch(f,'Shared hardware names • '+('English part masters' if page==4952 else 'ID and EN learning content'))
 for a in walk(n(page)):
  u=a['id'];name=a['name'];s=a.get('characters');lab=a.get('props',{}).get('Label');p={}
  if a['type']=='instance' and isinstance(lab,str) and lab in labels:
   b.add('instance.setProperties',ids=[u],properties={'Label':labels[lab]});count['overrides']+=1
  if any(i['type']=='instance' for i in tree(a)):continue
  if s in labels:
   p['characters']=labels[s];p['name']=labels[s].replace('\n',' ')[:55];count['text']+=1
  elif name in labels:p['name']=labels[name]
  elif 'Penyimpanan' in name:p['name']=name.replace('Penyimpanan','Storage')
  if p:b.set(u,**p);count['layers']+=1
 if page==4952:
  # Center each library row to its useful size. Balance top/bottom margins on sheets.
  for target,h in [(1854,912),(4822,1024),(1914,864),(3913,816),(4887,840),(3973,840),(1991,1000),(4050,944),(7317,384),(7334,1184),(7645,704)]:b.set(target,height=h)
  for target,y in [(1914,1008),(3913,1120),(3973,936),(4050,1096),(7317,1968),(7334,2032),(7645,1872)]:b.set(target,y=y)
  b.set(7645,width=844);b.set(7139,sizingH='fill',mainAlign='spaceBetween');b.set(7301,sizingH='fill',mainAlign='spaceBetween');b.set(7302,width=656);b.set(7309,width=616)
  # On the library board only, attach a numbered key to each free leader.
  parent=n(5025);ax,ay,aw,ah=r(n(5026));print('exploded',r(n(5026)))
  for i,(px,py) in enumerate([(28,64),(558,170),(31,330)]):
   tag=b.row(5025,'Key '+str(i+1),36,36,main='center',fill='Accent',r=18,pos=(ax+px-18,ay+py-18));b.text(tag,'0'+str(i+1),'Label','Carbon')
  # Match the 3rd SATA badge to the new anchor while keeping physical connector unchanged.
  for panel in (7596,7900):
   w=n(panel)['width'];s=w/360;sz=32 if w==656 else 24;lead=next(i for i in c(n(panel)) if i['name']=='Leader 3');tag=next(i for i in c(n(panel))if i['name']=='Pin 3');ax,ay=PARTS['storage'][2][:2];dx,dy=OFFSET['storage'][2];b.set(lead['id'],path=line([(0,0),(dx*s,dy*s)]),x=ax*s,y=ay*s);b.set(tag['id'],x=(ax+dx)*s-sz/2,y=(ay+dy)*s-sz/2)
  # Add state names below the variants, in a centered row with matching columns.
  b.set(7320,height=104);b.set(7317,height=360);b.set(7317,gap=24);row=b.row(7317,'Variant names','f',gap=24,main='center')
  for t in c(n(7333)):b.text(row,t['name'].split('=')[1],'Label','Muted',168,'center')
 print('ops',page,len(b.ops),flush=True);b.send();print('checked',count,flush=True)
 if page==4952:
  for name,t in [('art',4822),('storage',7645),('variant',7317),('cards',4887)]:f.snap(t,'precheck/after-'+name+'.png')
print('refit',str(f.cmd('text.refit'))[:260],flush=True);f.snap(2,'precheck/terms-home.png');f.snap(8013,'precheck/terms-storage.png');print(f.save(editpath));print(sha(editpath));dump('changes-terms',count)
