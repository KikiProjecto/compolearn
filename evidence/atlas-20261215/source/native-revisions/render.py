from engine import *
from PIL import Image,ImageDraw,ImageChops
import zipfile,collections
out=wd/'native';out.mkdir(exist_ok=True);a=wd/'assets';a.mkdir(exist_ok=True)
flows=json.load(open('flow.json'));ids=json.load(open('art-ids.json'))
def sheet(paths,nx,size,dest):
 w,h=size;image=Image.new('RGB',((w+6)*nx,((len(paths)+nx-1)//nx)*(h+22)),'#3D4149');d=ImageDraw.Draw(image)
 for i,path in enumerate(paths):
  x=i%nx*(w+6)+3;y=i//nx*(h+22)+2;g=Image.open(path).convert('RGB');g.thumbnail(size,Image.Resampling.LANCZOS);image.paste(g,(x,y));d.text((x,y+h+1),path.stem,fill='white')
 image.save(wd/dest,quality=88)
if __name__=='__main__':
 path=P/'CL15-verified.figcraft';f=Engine();d=f.open(path);assert not d.get('repairReport');ts=time.time();outline=f.call('inspect_document',depth=1,allPages=True,outline=True);dump('outline',outline);pages=f.cmd('page.list');print(pages);dump('fresh',dict(sha=hashlib.sha256(path.read_bytes()).hexdigest(),components=f.cmd('component.list'),assets=f.cmd('file.fontReport'),missingFonts=f.cmd('text.missingFonts'),variables=f.cmd('variable.list'),styles=f.cmd('style.list'),versions=f.cmd('version.list'),pages=pages));
 for i,(key,v) in enumerate(flows.items()):
  f.snap(v['t'],out/(key+'.png'));im=Image.open(out/(key+'.png'));assert im.size==(v['w'],v['h']),(key,im.size)
  if i%30==0:print('render',i,round(time.time()-ts,1),flush=True)
 for tag in ['id.d','id.m','en.d','en.m']:
  desk=tag[-1]=='d';paths=[out/(key+'.png') for key in flows if key.startswith(tag)];sheet(paths,5 if desk else 9,(305,204) if desk else (163,354),'sheet-'+tag+'.jpg')
 f.cmd('page.select',id=4952);boards=sorted(outline['pages'][1]['children'],key=lambda b:b['name']);print([(i['id'],i['name'])for i in boards]);bo=[]
 for b in boards:
  dest=out/('library-'+b['name'][:2]+'.png');f.snap(b['id'],dest);bo.append(dest)
 sheet(bo,3,(424,348),'sheet-library.jpg');
 for name,slug in [('app','app-icon'),('logo','core'),('mono','core-mono'),('brand0','wordmark-dark-bg'),('brand1','wordmark-compact-dark-bg'),('anatomy','cpu-exploded'),*[(k,k)for k in ('cpu','ram','board','storage')],*[('pins'+k,k+'-annotated')for k in ('cpu','ram','board','storage')]]:
  svg=f.call('export',ids=[ids[name]],format='svg',includeBoundingBox=True,svgOutlineText=True);assert '<svg' in svg; (a/(slug+'.svg')).write_text(svg);width={'app':1024,'logo':512,'mono':528,'brand0':760,'brand1':632}.get(name)
  if width:(a/(slug+'.png')).write_bytes(f.call('export',ids=[ids[name]],format='png',size=str(width)+'w',includeBoundingBox=True))
  else:f.snap(ids[name],a/(slug+'.png'),2)
 f.cmd('page.select',id=1);starts=[2,1133,2061,3192];dump('presenter',dict(backend=f.call('inspect_ui')['backend'],starts=[f.cmd('proto.present',start=i)for i in starts],scope='Headless launch only. Presenter pointer playback is not exposed.'))
 f.batch('Quiz inspection • test state, unsaved',[dict(command='variable.set',params=dict(variable=n,value=v))for n,v in [('answer','B'),('Ready',True),('Empty',False),('Choice1',True),('Score',4),('Miss3',True),('Review0','B'),('Review1','D'),('Review2','A'),('Review3','A'),('Review4','B')]])
 print(f.cmd('proto.evaluate',expression='answer == "B"'));print(f.cmd('proto.evaluate',expression='Score + 1'))
 for key in ('id.d.quiz-cpu-1','id.m.quiz-cpu-1','id.m.result-cpu','en.d.result-cpu'):f.snap(flows[key]['t'],out/('state-'+key+'.png'))
 # Inspect actual rendered selected state of every question and mixed answer key.
 for key,d in flows.items():
  if d['k'].startswith('quiz-'):f.snap(d['t'],out/('state-'+key+'.png'))
 from pages import order
 for part in ('cpu','ram','board','storage'):
  ans=['ABCD'[order(part,j).index(0)]for j in range(5)];ans[3]='ABCD'[('ABCD'.index(ans[3])+1)%4]; f.batch('Sample mixed verdicts, not saved',[dict(command='variable.set',params=dict(variable='Review'+str(i),value=v))for i,v in enumerate(ans)])
  for tag in ('id.m','id.d','en.m','en.d'):
   key=tag+'.result-'+part;f.snap(flows[key]['t'],out/('state-'+key+'.png'))
 print('seconds',time.time()-ts)
