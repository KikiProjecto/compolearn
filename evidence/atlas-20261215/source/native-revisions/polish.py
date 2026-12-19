from read_fig import *
from kit import Batch,styles,known
from collections import Counter
source=P/'CL15-studio.figcraft';new=P/'CL15-aligned.figcraft';assert sha(source)=='c3e1017a5226d64ff65d0fbbd64913af4dc27dd46836d243d0c963a78d076ead';assert not new.exists();x,z=read(source);n,c,w,parents,r=nav(z);flow=json.load(open('flow.json'));known.update(styles)
f=Engine();res=f.open(source);assert not res.get('repairReport');f.call('inspect_document',depth=1,allPages=True,outline=True);assert not f.cmd('text.missingFonts')['families'];f.cmd('page.select',id=1)
changes={'Memori cepat di dekat core CPU.':'Cache memory berada di dekat CPU core.','Needs power to keep data':'Loses data without power','Keeps data without power':'Retains data offline','Retains the operating system, applications, and files after power is off':'Keeps files and apps when power is off'}
changes['Needs power to keep data']='Data needs power';changes['Keeps data without power']='Data survives power loss';changes['Memori cepat di dekat core CPU.']='Memory cepat di dekat CPU core.'
changes['Retains the operating system, applications, and files after power is off']='Keeps files and apps without power'
counts=Counter();b=Batch(f,'English component names and concise answer notes')
for a in w(n(1)):
 s=a.get('characters','');
 if s.startswith('Retains the operating system,'):assert s in changes,repr(s)
 if s in changes:
  text=changes[s];b.set(a['id'],characters=text,name=text[:55]);counts[s]+=1
print(counts);assert len(counts)==len(changes);b.send()
for group in ['id.d','id.m','en.d','en.m']:
 b=Batch(f,'Stable question, option and footer lines / '+group)
 for key,d in flow.items():
  if not (d['k'].startswith('quiz-') and key.startswith(group)):continue
  m=d['m'];screen=n(d['t']);col=next(i for i in w(screen) if i['name']==('Content' if m else 'Question'));bar,progress,question,*more=c(col);assert question['type']=='text';answers=more[-2];assert answers['name']=='Answers';ref=more[0] if len(more)==3 else None;h=(56 if ref else 92)if m else 80
  # Do not force a smaller text rectangle. Use a centered native stack around the auto-height title.
  holder=b.frame(col['id'],'Question title','f',h,main='center');b.add('node.reparent',ids=[question['id']],parent=holder);b.add('node.reorder',id=holder,index=2);b.set(question['id'],sizingH='fill',minHeight=None)
  if m:
   b.set(answers['id'],gap=8 if ref else 16)
   for row in c(answers):b.set(row['id'],sizingV='fixed',height=66 if ref else 88)
   if ref:
    for box in c(ref):
     credit=c(box)[-1];b.add('style.apply',ids=[credit['id']],style='Small')
 b.send();print(group,len(b.ops),flush=True)
print('refit',str(f.cmd('text.refit'))[:125]);print(f.save(new));print(sha(new));
for key in ['en.m.quiz-storage-1','id.m.quiz-cpu-1','en.m.quiz-storage-5','id.d.quiz-cpu-2','en.m.result-storage','id.d.cpu','id.m.quiz-storage-5']:f.snap(flow[key]['t'],'precheck/polish-'+key+'.png')
text=(wd/'content.json').read_text()
for s,v in changes.items():text=text.replace(s,v)
(wd/'content.json').write_text(text)
