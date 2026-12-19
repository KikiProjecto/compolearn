from pages import *
from collections import Counter,defaultdict
import itertools,xml.etree.ElementTree as ET
path=Path(sys.argv[1]) if len(sys.argv)>1 else P/'CL15-verified.figcraft';x=json.loads(zipfile.ZipFile(path).read('document.json'));nodes=x['nodes'];n=lambda i:nodes[str(i)];data=json.load(open('flow.json'));ids={o['t']:key for key,o in data.items()};V={v['id']:v['name']for v in x['variables']['variables']};fresh=json.load(open('fresh.json'));assert fresh['sha']==hashlib.sha256(path.read_bytes()).hexdigest();assert not fresh['assets']['missing'] and not fresh['missingFonts']['families'];assert len(V)==len(set(V.values()))
assert set(old.values())<=set(n(1)['children']+n(4952)['children']);assert set(n(1)['children'])==set(ids);assert len(ids)==196;assert all(n(i)['type']=='component'and not n(i).get('interactions') for i in (1961,1964,1967,4020,4023,4026));
for p in Path('assets').glob('*.svg'):ET.parse(p)
def allnodes(t):
 yield t
 for i in t.get('children',[]):yield from allnodes(n(i))
def actions(v):return [a for inter in v.get('interactions',[])for a in inter['actions']]
def assigned(a):return {V[v['variable']]:v['value'] for v in a if v['type']=='setVariable'}
def intersects(a,b):
 x,y=a.get('transform',[0,0])[-2:];u,v=b.get('transform',[0,0])[-2:];return min(x+a['width'],u+b['width'])-max(x,u)>.6 and min(y+a['height'],v+b['height'])-max(y,v)>.6
count=Counter(o['type'] for o in nodes.values());graph=defaultdict(set);checks=Counter();overlap=[]
for node in nodes.values():
 if node['type']=='instance':assert n(node['component'])['type']=='component'
 if node['type']=='text':assert node.get('styles',{}).get('text'),node['id']
 if node['type']!='page':
  for v in node.get('bound',{}).values():assert v in V,v;checks['variableBindings']+=1
  if node.get('interactions'):assert min(node['width'],node['height'])>=44;checks['targetSize']+=1
  par=n(node['parent']);dx,dy=node.get('transform',[0,0])[-2:]
  if par['type']!='page' and node['type']!='vector':assert max(-dx,-dy,dx+node['width']-par['width'],dy+node['height']-par['height'])<.51,node['id']
 for a,b in itertools.combinations([n(i)for i in node.get('children',[]) if n(i)['type']!='vector'and not n(i).get('child_layout',{}).get('absolute')],2):
  if intersects(a,b):overlap.append([node['name'],node['id'],a['name'],b['name']])
print('overlap',len(overlap),overlap[:5]);assert not overlap
for key,d in data.items():
 v=n(d['t']);assert (v['width'],v['height'])==(d['w'],d['h']);desc=list(allnodes(v));k=d['k'];pfx=key[:5];en=d['en'];
 for source,dst in d['links']:assert actions(n(source))[-1]['dest']==data[dst]['t']
 for sub in desc:
  for a in actions(sub):
   if a['type']=='navigate':
    target=ids[a['dest']];graph[key].add(target);checks['routes']+=1;assert target[:5]==pfx or target==idkey(1-en,d['m'],k)
    if target.endswith('-1') and 'quiz-' in target and target[:5]==pfx:assert assigned(actions(sub))['Score']==0 and all(assigned(actions(sub))['Miss'+str(j)]==False for j in range(5))
 assert idkey(1-en,d['m'],k) in graph[key];checks['languageSwitches']+=1
 if k.startswith('quiz-'):
  _,part,j=k.split('-');j=int(j)-1;opts=[o for o in desc if o['name'] in ['Option '+l for l in 'ABCD']];assert len(opts)==4;ts=DATA['en'if en else'id'][part]['qs'][j];assert ts['q'] in (v.get('characters')for v in desc)
  for l,opt in enumerate(opts):
   vals=assigned(actions(opt));assert vals['answer']=='ABCD'[l]and vals['Ready']and not vals['Empty'];assert [vals['Choice'+str(r)] for r in range(4)]==[l==r for r in range(4)];assert n(opt['children'][1])['characters']==ts['options'][order(part,j)[l]];checks['answers']+=1
  go=next(o for o in desc if o.get('bound',{}).get('visible')=='VariableID:40');a=actions(go);assert V[a[0]['variable']]=='Review'+str(j) and V[a[0]['expr']['value']['value']]=='answer';bl=a[1]['blocks'][0];assert bl['condition']['op']['args'][1]['value']['value']=='ABCD'[order(part,j).index(ts['answer'])];assert assigned(bl['actions'][1:])=={'Miss'+str(j):False} and assigned(a[1]['blocks'][1]['actions'])=={'Miss'+str(j):True};assert V[bl['actions'][0]['variable']]=='Score' and bl['actions'][0]['expr']['op']['op']=='add';assert assigned(a)['Ready']==False;assert ids[a[-1]['dest']]==pfx+('result-'+part if j==4 else 'quiz-'+part+'-'+str(j+2));checks['quizSteps']+=1
 if k.startswith('result-'):
  assert {V[q['bound']['characters']]for q in desc if 'characters'in q.get('bound',{})}=={'Score',*['Review'+str(j)for j in range(5)]};assert {V[o['bound']['visible']]for o in desc if o['name']=='Incorrect'}=={'Miss'+str(j)for j in range(5)};checks['reports']+=1
for flow in n(1)['flows']:
 start=ids[flow['start']];assert start.endswith('.home');seen=set();todo=[start]
 while todo:
  v=todo.pop();seen.add(v);todo.extend(u for u in graph[v] if u[:5]==start[:5] and u not in seen)
 assert seen=={v for v in data if v[:5]==start[:5]},set(v for v in data if v[:5]==start[:5])-seen
 checks['reachable']+=len(seen)
print(count,checks);dump('native-checks',dict(sha256=fresh['sha'],counts=dict(count),checks=dict(checks),flows=n(1)['flows'],overlap=overlap,originalFramesPreserved=len(old),styles=len(x['styles']),variables=len(V),artExports=len(list(Path('assets').glob('*'))),presenter='Headless flow start, unsaved state previews and persisted action graph checks. No pointer playback.'))
