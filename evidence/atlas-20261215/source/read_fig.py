from engine import *
import zipfile,orjson,collections
orig=P/'CL15-complete.figcraft';editpath=P/'CL15-terms.figcraft';final=P/'CL15-studio.figcraft';delivered=root/'build/CompoLearn-final.figcraft'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 x=orjson.loads(zipfile.ZipFile(p).read('document.json'));return x,x['nodes']
def nav(nodes):
 n=lambda i:nodes[str(i)]
 def children(t):return [n(i)for i in t.get('children',[])]
 def walk(t):
  yield t
  for v in children(t):yield from walk(v)
 def tree(t):
  while t.get('parent'):
   t=n(t['parent']);yield t
 def rect(t):
  return (*t.get('transform',[0,0])[-2:],t.get('width',0),t.get('height',0))
 return n,children,walk,tree,rect
if __name__=='__main__':
 x,nodes=read(Path(sys.argv[1])if len(sys.argv)>1 else orig);n,children,walk,tree,rect=nav(nodes);T=collections.Counter;print('fonts',T((i['style']['font_size'],i['style']['font_style'],i['style']['line_height']['value'])for i in nodes.values()if i['type']=='text'));print('non-identity',T(tuple(i['transform'][:4])for i in nodes.values()if i.get('transform')).most_common(10));print('gaps',T(i.get('layout',{}).get('gap')for i in nodes.values()if i.get('layout')));print('uncommon sizes',[(i['name'],i['width'],i['height']) for i in children(n(4952))]);print('example instance',str(n(15529))[:1200]);print(n(8481));
 print('props:',str(n(6342))[:625]);print('sample',str(n(2))[:610]);print('CTA',str(next(i for i in nodes.values()if i['name']=='Next action'))[:720]);print('metadata',x.keys());print('styles',[(k,v['name'])for k,v in x['styles'].items()]);print('globals term counts',[(k,str(v).lower().count('penyimpanan'))for k,v in x.items()if k!='nodes' and len(str(v))<500000])
