import os,json,base64,sys,subprocess,atexit,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parent; P=Path.home()/'Prototypes'; wd=Path(__file__).resolve().parent
class Engine:
 def __init__(self):
  self.proc=subprocess.Popen([str(Path.home()/'.local/bin/figcraft-cli'),'mcp'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(wd/'err.log','ab')); atexit.register(self.close);self.i=0;self.doc=None; self.log=open(wd/'mcp.log','a');r=self.req('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'CompoLearn','version':'1.0'}});print(r['serverInfo'],flush=True);self.req('notifications/initialized',{},True);self.tools={t['name']:t for t in self.req('tools/list',{})['tools']};dump('tools',self.tools)
 def close(self):
  if self.proc.poll() is None:self.proc.stdin.close(); self.proc.wait(timeout=10)
 def req(self,m,a,n=False):
  self.i+=1;b=json.dumps({'jsonrpc':'2.0','method':m,'params':a,**({} if n else {'id':self.i})},ensure_ascii=False).encode();self.proc.stdin.write(b+b'\n');self.proc.stdin.flush()
  if n:return
  while True:
   line=self.proc.stdout.readline()
   if not line:raise RuntimeError('FigCraft stopped, see err.log')
   r=json.loads(line)
   if r.get('id')==self.i:break
  if 'error' in r:raise ValueError(r['error'])
  return r['result']
 def call(self,name,**a):
  if self.doc and 'document' in self.tools[name]['inputSchema']['properties']:a['document']=self.doc
  r=self.req('tools/call',dict(name=name,arguments=a));self.log.write(json.dumps([self.proc.pid,self.i,name,a.get('document'),a.get('label',a.get('command',a.get('path',a.get('ids')))),r.get('isError',False)])+'\n');self.log.flush()
  if r.get('isError'):raise ValueError(str(r)[:1550])
  c=r['content'];
  for v in c:
   if v.get('type')=='image':return base64.b64decode(v['data'])
  s=c[0]['text'] if c else None
  try:return json.loads(s)
  except:return s
 def cmd(self,command,**args):return self.call('run_command',command=command,params=args)
 def snap(self,id,path,scale=1):Path(path).write_bytes(self.call('screenshot',ids=[id],scale=scale,maxSize=3200))
 def batch(self,label,commands):return self.call('batch',label=label,commands=commands,onError='abort')
 def open(self,path):
  self.doc=None;d=self.call('open_file',path=str(path));print(str(d)[:320]);self.doc=d.get('document',d)['id'] if isinstance(d,dict) else None;return d
 def save(self,path):return self.call('save_file',path=str(path))
def dump(key,data): (wd/(key+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1))
if __name__=='__main__':
 f=Engine();f.open(P/'CL15-input.figcraft');print('doc',f.doc)
 if f.doc:
  r=f.call('inspect_document',depth=2,outline=True);dump('before',r);print(str(r)[:950]);dump('vars',f.cmd('variable.list'));dump('fonts',f.cmd('file.fontReport'));dump('commands',f.call('list_commands'));print(str(f.cmd('text.missingFonts'))[:400]);
  f.snap(2,'old.png',0.74); f.snap(1133,'oldm.png')
