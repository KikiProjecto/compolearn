from pages import *
def start(f):
 lib=load(f,'system');f.cmd('proto.interaction.clear',ids=[1961,1964,1967,4020,4023,4026]);f.cmd('variable.delete',variable='VariableID:39');f.cmd('variable.set',variable='answer',value='—');studies(f,lib);data=names();skeleton(f,data);return data
if __name__=='__main__':
 f=Engine();data=start(f);ts=time.time();short='-s'in sys.argv
 cases=['id.m.anatomy-cpu','id.m.anatomy-board','id.d.anatomy-ram','id.d.anatomy-storage','id.m.read-board','en.m.read-ram','id.m.cpu','id.d.cpu'];allkeys=cases if short else list(data)
 for i,key in enumerate(allkeys):
  t=one(f,data,key)
  if key in cases and short:f.snap(t,key+'.png');dump(key,f.call('get_node',id=t,depth=10))
  if i%10==0 or short:print(i,key,round(time.time()-ts,1),flush=True)
 dump('sample' if short else 'flow',data);f.cmd('select.none');f.cmd('view.set',zoom=.76,cx=720,cy=480,vw=1280,vh=920);print(f.save(P/('CL15-sample.figcraft' if short else 'CL15-complete.figcraft')),flush=True)
