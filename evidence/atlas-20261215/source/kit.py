from art import *
import json,zipfile,collections,shutil
class Batch:
 def __init__(self,f,label):self.f=f;self.label=label;self.ops=[];self.results=[];self.links=[]
 def add(self,cmd,**p):
  i=len(self.ops);self.ops.append(dict(command=cmd,params=p));return {'$step':i}
 def ref(self,t):return self.results[t['$step']]['id'] if type(t)==dict else t
 def send(self):
  try:self.results=self.f.batch(self.label,self.ops)
  except Exception as e:
   dump('bad',self.ops);print('Batch',self.label,str(e)[:540]);raise
  assert len(self.results)==len(self.ops);self.warnings=[(i,t['warnings']) for i,t in enumerate(self.results)if type(t)==dict and t.get('warnings')];
  if self.warnings:print('!!',str(self.warnings[:3])[:180]);
  return self
 def set(self,t,**props):return self.add('node.set',ids=[t],props=props)
 def frame(self,p,n,w=None,h=None,d='vertical',gap=0,pad=0,fill=None,r=0,cross='min',main='min',border=None,comp=False,pos=None,**props):
  o=dict(fill=paint(fill) if fill else 'none',gap=gap,padding=pad,layout=d,sizingH='fill' if w=='f' else 'fixed' if w else 'hug',sizingV='fill' if h=='f' else 'fixed' if h else 'hug',mainAlign=main,crossAlign=cross,clip=False,cornerRadius=r)
  if border:o.update(stroke=paint(border),strokeWeight=1,strokeAlign='inside')
  o.update(props);opts={}
  if w and w!='f':opts['width']=w
  if h and h!='f':opts['height']=h
  if pos!=None:
   opts.update(x=pos[0],y=pos[1]);
   if p:o['absolute']=True
  return self.add('node.create',type='component' if comp else 'frame',name=n,**({'parent':p} if p else {}),props=o,select=False,**opts)
 def row(self,p,n,w=None,h=None,gap=0,pad=0,**kw):return self.frame(p,n,w,h,d='horizontal',gap=gap,pad=pad,**{'cross':'center',**kw})
 def rect(self,p,n,w,h,fill,r=0,**kw):return self.add('node.create',type='rectangle',name=n,parent=p,**({'width':w} if w!='f'else {}),height=h,props=dict(fill=paint(fill),cornerRadius=r,sizingH='fill' if w=='f' else 'fixed',**kw),select=False)
 def text(self,p,s,role='Body',ink='Ink',w=None,align='left',name=None,**kw):
  fs,lh,ft,ls=styles[role];opts={'name':name or s.replace('\n',' ')[:55],'text':s,'parent':p,'select':False};pr=dict(fill=paint(ink),fontFamily='Geist',fontStyle=ft,fontSize=fs,lineHeight=lh,letterSpacing=ls,textAlign=align,textAutoResize='height' if w else 'widthAndHeight',sizingH='fill' if w=='f' else 'fixed' if w else 'hug',sizingV='hug',**kw)
  if w and w!='f':opts['width']=w
  t=self.add('node.create',type='text',props=pr,**opts)
  if role not in known:self.add('style.create',name=role,type='text',**{'from':t});known.add(role)
  else:self.add('style.apply',ids=[t],style=role)
  return t
 def inst(self,p,c,props=None,**kw):
  t=self.add('instance.create',component=c,parent=p)
  if props:self.add('instance.setProperties',ids=[t],properties=props)
  if kw:self.set(t,**kw)
  return t
 def link(self,node,dst):self.links.append((node,dst));return node
 def art(self,p,n,a,w,comp=False):
  t=self.frame(p,n,w,round(w*a.h/a.w,4),comp=comp);a.draw(self,t,w);return t
known=set();styles={'Feature':(64,68,'Bold',-2.5),'Display':(40,48,'Bold',-1.3),'Headline':(32,40,'Bold',-1),'Title':(24,32,'SemiBold',-.65),'Subtitle':(20,28,'SemiBold',-.45),'Lead':(20,28,'Regular',-.2),'Body':(16,24,'Regular',0),'Action':(16,24,'SemiBold',-.16),'Small':(14,20,'Regular',0),'Label':(14,20,'SemiBold',0),'Meta':(12,16,'SemiBold',.45),'Digit':(48,56,'SemiBold',-1.6),'Wordmark':(24,32,'Bold',-.86)}
base=json.loads(zipfile.ZipFile(wd/'CompoLearn-final.figcraft').read('document.json'));before=base['nodes']; old={n['name']:n['id'] for n in before.values() if n['type']=='frame'};arts=[cpu(),ram(),board(),storage()]
def init(f):
 global known
 known.clear();re=f.open(P/'CL15-input.figcraft');assert 'repairReport' not in re or not re['repairReport'];init=f.call('inspect_document',depth=2,outline=True);assert len(init['pages'][0]['children'])==64
 b=Batch(f,'Refresh CompoLearn tokens and canvas'); names=[v['name']for v in f.cmd('variable.list')['variables']]
 for n,v in T.items():
  if n in names:b.add('variable.set',variable=n,value=v)
  else:b.add('variable.create',collection='CompoLearn Tokens',name=n,type='color',value=v)
 for i in [4,8,12,16,24,32,48,64,96]:b.add('variable.create',collection='CompoLearn Tokens',name='Space/'+str(i),type='number',value=i)
 b.add('page.rename',id=1,name='01   Learning studio     /     ID + EN');b.add('page.setBackground',id=1,color='#41454D');b.send()
if __name__=='__main__':
 f=Engine();init(f);b=Batch(f,'Inspect • identity and four original hardware components');m=b.frame(None,'Components',1320,728,pad=48,gap=32,fill='Canvas',pos=(-1700,0));u=b.row(m,'Brand',gap=12);b.art(u,'Logo',logo(),128,True);b.art(u,'Logo',logo(),40,True);b.text(u,'CompoLearn','Wordmark');b.art(u,'Logo',logo(),32,True);b.text(u,'Komponen komputer','Headline');reg=b.row(m,'Product family',gap=16);print([len(a.paths)for a in arts]);
 for i,k in enumerate(keys):
  p=b.frame(reg,k,294,344,gap=12,pad=16,fill=tiles[i],r=24,cross='center');b.text(p,'0'+str(i+1),'Label','Tile note');b.art(p,k,arts[i],260,True);b.text(p,['CPU','RAM','Motherboard','Storage'][i],'Title','Tile ink');b.text(p,'Pelajari komponen','Small','Tile note');
 b.text(m,'Silakan isi nama untuk melanjutkan.','Body','Negative');b.send();f.snap(b.ref(m),'look.png');dump('look',f.call('get_node',id=b.ref(m),depth=5));print('ok')
