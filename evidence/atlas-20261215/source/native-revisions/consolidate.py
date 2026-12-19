from read_fig import *
from kit import Batch
from collections import Counter
source=P/'CL15-aligned.figcraft';dst=P/'CL15-verified.figcraft';assert sha(source)=='657f694956e79b661beb80657892fa259a9df088b90865b0765197a4a2e4640a';assert not dst.exists()
x,z=read(source);n,c,w,t,r=nav(z);flow=json.load(open('flow.json'));f=Engine();res=f.open(source);assert not res.get('repairReport');f.call('inspect_document',depth=1,allPages=True,outline=True);f.cmd('page.select',id=1);b=Batch(f,'Single language labels and transparent 44px hotspots');removed=[]
for key,d in flow.items():
 switch=next(i for i in w(n(d['t'])) if i['name']=='Language switch');master,ctrl=c(switch);label=c(ctrl)[0];assert ctrl['interactions'] and master['type']=='instance' and r(ctrl)[2:]==(44,44) and label['characters']in ['ID','EN'];assert any(a.get('characters')==label['characters'] for a in w(master));removed.append(label['id']);b.set(ctrl['id'],fill='none')
assert len(removed)==196;b.add('edit.delete',ids=removed);b.send();b=Batch(f,'Align study and quiz footers to 692 • preserve auto height titles')
for key,d in flow.items():
 if not d['m']:continue
 if d['k'].startswith('quiz-'):
  q=next(a for a in w(n(d['t'])) if a['name']=='Question title');ref=next((a for a in w(n(d['t']))if a['name']=='Question reference'),None)
  if ref:b.set(ref['id'],sizingV='fixed',height=136,crossAlign='center')
  else:b.set(q['id'],height=96)
 for a in w(n(d['t'])):
  if a.get('characters')=='Data needs power':b.set(a['id'],characters='Data lost at power-off',name='Data lost at power-off')
b.send();print('refit',str(f.cmd('text.refit'))[:105]);print(f.save(dst));print(sha(dst));
for key in ['id.m.home','en.d.home','en.m.quiz-storage-5','id.m.quiz-storage-2','en.m.result-ram']:f.snap(flow[key]['t'],'precheck/verified-'+key+'.png')
