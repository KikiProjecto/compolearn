from read_fig import *
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations
import math,re
from PIL import Image,ImageFont,ImageChops
source=Path(sys.argv[1]) if len(sys.argv)>1 else P/'CL15-verified.figcraft'
x,z=read(source);n,c,w,t,r=nav(z);flow=json.load(open('flow.json'));digest=sha(source)
fontfile=Path.home()/'.local/share/fonts/Geist-DiffSight.ttf';other=wd/'assets/fonts/Geist.ttf';characters=set(ord(ch) for a in z.values()for ch in a.get('characters','') if ch.isprintable());used={};weights={'Regular':400,'Medium':500,'SemiBold':600,'Bold':700}
for path in (fontfile,other):
 ranges=subprocess.check_output(['fc-query','--index','0','--format','%{charset}',str(path)],text=True);nums=set()
 for pair in ranges.split():
  values=[int(v,16)for v in pair.split('-')];nums.update(range(values[0],values[-1]+1))
 face=ImageFont.truetype(str(path),32);used[path.name]=dict(sha256=sha(path),missing=[chr(u)for u in sorted(characters-nums)],axes=str(face.get_variation_axes()));print(used[path.name])
@lru_cache(None)
def face(size,weight):
 f=ImageFont.truetype(str(fontfile),size*8);f.set_variation_by_axes([weight]);return f
@lru_cache(None)
def length(s,size,weight,spacing):return face(size,weight).getlength(s)/8+max(len(s)-1,0)*spacing
@lru_cache(None)
def metrics(s,size,weight,spacing,width):
 lines=[];wid=lambda q:length(q,size,weight,spacing)
 for text in s.splitlines():
  line=''
  for word in text.split(' '):
   line2=(line+' '+word) if line else word
   if line and wid(line2)>width+.99:lines.append(line);line=word
   else:line=line2
  lines.append(line)
 return lines,round(max([wid(l) for l in lines]+[0]),2)
def col(a):
 q=next((f['color']for f in a.get('fills',[])if f.get('visible',True)and f.get('type')=='solid'and f.get('opacity',1)>.9),None);return tuple(round(255*q[v])for v in 'rgb')if q else None
def luminance(color):
 v=[a/255 for a in color];return sum(w*(p/12.92 if p<=.04045 else ((p+.055)/1.055)**2.4)for p,w in zip(v,[.2126,.7152,.0722]))
def contrast(a,b):return round((max(luminance(a),luminance(b))+.05)/(min(luminance(a),luminance(b))+.05),2)
def sep(a,b):
 return max(b[0]-a[2],a[0]-b[2],b[1]-a[3],a[1]-b[3])
def box(a):
 xx,yy,width,height=r(a)
 for b in t(a):
  if b.get('parent')in (1,4952):break
  u,v=r(b)[:2];xx+=u;yy+=v
 return xx,yy,xx+width,yy+height
errors=defaultdict(list);counters=Counter();alignment=defaultdict(set);pairs=Counter();history={};spacings=Counter();touched=set();vectorbleed=Counter();edge=defaultdict(list)
for page in [1,4952]:
 for a,b in combinations(c(n(page)),2):
  def canvas(node):
   xx,yy,width,height=r(node);return xx,yy,xx+width,yy+height
  if sep(canvas(a),canvas(b))<0:errors['canvas'].append([a['id'],b['id']])
for a in z.values():
 if a['type']=='page':continue
 typ=a['type'];p=n(a['parent']);xx,yy,ww,hh=r(a);assert a.get('transform',[1,0,0,1])[:4]==[1,0,0,1];assert ww>=0 and hh>=0
 if p['type']!='page':
  exceed=max(-xx,-yy,xx+ww-p['width'],yy+hh-p['height']);counters['parentRects']+=1
  if exceed>.51:errors['parent'].append([a['id'],p['id'],exceed])
 if a.get('layout'):spacings[a['layout']['gap']]+=1
 if typ=='vector':
  vs=a['network']['vertices'];sw=a.get('stroke',{}).get('weight',0)/2 if a.get('strokes')else 0;bb=max(sw-xx,sw-yy,xx+ww+sw-p['width'],yy+hh+sw-p['height']);counters['paths']+=1
  if bb>.5:vectorbleed[(p['name'],round(bb,1))]+=1
  if any(v['x']<-.1 or v['y']<-.1 or v['x']>ww+.1 or v['y']>hh+.1 for v in vs):errors['pathBox'].append([a['id'],a['name']]);
 if typ!='text':continue
 style=a['style'];assert style['font_family']=='Geist';s=a['characters'];size=int(style['font_size']);spacing=style['letter_spacing']['value'];weight=weights[style['font_style']];line=style['line_height']['value'];fg=col(a);bg=next(col(v)for v in t(a)if col(v));cr=contrast(fg,bg);pairs[(fg,bg,cr)]+=1
 if cr<4.5:errors['contrast'].append([a['id'],s,cr])
 lines,width=metrics(s,size,weight,spacing,ww);counters['measured']+=1
 if width>ww+1 or len(lines)*line>hh+1:errors['metrics'].append([a['id'],s,ww,hh,width,len(lines),line,a.get('auto_resize')]);
 if any(ch in (s+' '+a['name']).lower().split() for ch in ('penyimpanan','soket','memori','prosesor','konektor')):errors['terms'].append([a['id'],s]);
print('structure',counters,spacings,'metric issues',[(k,len(v),v[:2]) for k,v in errors.items()]);print('edge-strokes',vectorbleed.most_common(12));print('pairs',len(pairs),sorted(pairs,key=lambda k:k[2])[:3]);
if '--no-pixel'in sys.argv:
 dump('rough',errors);sys.exit()
boards={key:d['t']for key,d in flow.items()}|{'library-'+i['name'][:2]:i['id']for i in c(n(4952))};refs={'quiz-storage-3':['Photo / ssd-2p5'],'quiz-storage-5':['Photo / ssd-open','Photo / ssd-2p5'],'quiz-board-5':['Photo / motherboard']}
for key,top in boards.items():
 screen=n(top);nodes=list(w(screen));desc=Counter(a['type']for a in nodes);touched.update(a['id']for a in nodes);d=flow.get(key,{});slug=d.get('k','');m=d.get('m');extra=slug.startswith(('quiz-','result-'));names=lambda s:[a for a in nodes if a['name']==s];feature=lambda s:box(names(s)[0]);targets=[a for a in nodes if a.get('interactions')];mingap=10000
 for a,b in combinations(targets,2):
  val=sep(box(a),box(b));mingap=min(mingap,val)
  if val<-.51:errors['targetCollision'].append([key,a['id'],b['id'],round(val,1)])
 if d:
  for v in ('Top bar','Brand / Core','Preferences','Navigation'):
   a=feature(v);alignment[('mobile 'if m else 'desktop ')+v].add(tuple(round(i,1)for i in a))
  if m and (slug in ['cpu','ram','storage','board']or slug.startswith(('photo-','read-','anatomy-'))):alignment['Study actions'].add(feature('Study actions'))
  if slug.startswith('quiz-'):
   alignment['Next mobile'if m else'Next desktop'].add(tuple(round(v)for v in feature('Next action')));photos=[a['name'] for a in nodes if a['name'].startswith('Photo /')];assert photos==refs.get(slug,[]),(key,photos);counters['photoQuestions']+=bool(photos)
   if slug=='quiz-cpu-1':assert not any(i.get('characters')=='CPU'for i in nodes if not any(a['name']=='Answers'for a in t(i)))
  if m and slug.startswith('result-'):
   alignment['Result actions'].add(feature('Review actions'))
 for variant in ['','state-'] if extra else ['']:
  path=wd/'native'/(variant+key+'.png');im=Image.open(path).convert('RGB');assert im.size==tuple(r(screen)[-2:]);assert any(hi-lo>30 for lo,hi in im.getextrema());num=0
  if variant:
   diff=ImageChops.difference(im,Image.open(wd/'native'/(key+'.png')).convert('RGB'));assert diff.getbbox()
   if 'quiz-'in slug:
    assert diff.crop(feature('Next action')).getbbox() and diff.crop(feature('Option B')).getbbox()
   else:assert diff.crop(feature('Review 4')).getbbox()
  def shown(a):
   for u in (a,*t(a)):
    if u.get('bound',{}).get('visible'):
     flag=int(u['bound']['visible'].split(':')[1]);name=next(b['name']for b in x['variables']['variables']if b['id']==u['bound']['visible']);vis=(name=='Empty') if not variant else name in ['Ready','Choice1','Miss3'];
     if not vis:return False
    elif u.get('visible')==False:return False
   return True
  boxes=[]
  for a in nodes:
   if a['type']!='text'or not shown(a):continue
   if a.get('characters') in 'ABCD' and variant and n(a['parent'])['name'].startswith('Answer')and any(u['name']=='Option B'for u in t(a)):continue
   bounds=box(a);bounds=[math.floor(q) if j<2 else math.ceil(q) for j,q in enumerate(bounds)];fg=col(a);crop=im.crop(bounds);num+=1;boxes.append((a,bounds));counters['renderedTextRegions']+=1
   colors=crop.getcolors(1000000);match=sum(count for count,rgb in colors if max(abs(rgb[k]-fg[k])for k in range(3))<=(72 if a["characters"]=="—" else 32))
   if not match:errors['ink'].append([path.stem,a['id'],a['characters'],fg,bounds,n(a['parent'])['name']])
  for (a,ba),(b,bb) in combinations(boxes,2):
   if sep(ba,bb)<-1:errors['textCollision'].append([path.stem,a['id'],b['id'],a['characters'],b['characters']])
  history[path.stem]={'dimensions':im.size,'topLevelId':top,'kind':'preset' if variant else'base','textRegions':num,'frames':desc['frame'],'targets':len(targets),'minTargetSeparation':round(mingap,2)if len(targets)>1 else None,'sha256':sha(path)}
assert touched|{1,4952}==set(int(k)for k in z);assert len(history)==303
print('align',dict(alignment));print('findings',[(k,len(v),v[:3])for k,v in errors.items()]);print('totals',counters)
dump('pixel-audit',dict(sha256=digest,stats=counters,coveredNodes=len(z),typefaces=used,uniqueCharacters=len(characters),gaps={str(k):v for k,v in spacings.items()},contrast=[dict(text=k[0],background=k[1],ratio=k[2],count=v)for k,v in pairs.items()],strokeBoundaryReview=[(*k,v)for k,v in vectorbleed.items()],alignment={k:sorted(v)for k,v in alignment.items()},findings=errors,renders=history))
