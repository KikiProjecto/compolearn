from pages import *
f=Engine();lib=load(f);v=family(f);print(f.cmd('component.properties',id=v));f.snap(3913,'shelf.png');f.snap(1991,'photos.png');f.snap(4887,'libID.png');f.snap(4050,'calls.png');print(f.save(P/'CL15-system.figcraft'));dump('system',dict(C=C,lib=lib,sizes=SIZES,styles=list(known)));data=names();skeleton(f,data);print(len(data));
for k in ('id.d.home','id.m.home','en.d.home','en.m.home'):
 t=one(f,data,k);print(k,t);f.snap(t,k+'.png');dump(k,f.call('get_node',id=t,depth=9));
