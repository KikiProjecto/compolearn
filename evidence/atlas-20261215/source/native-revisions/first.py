from studio import *
f=Engine();lib=shell(f);print('library',lib)
for func in [identity,drawings,controls]:
 p=func(f);f.snap(p,func.__name__+'.png');print(func.__name__,len(C),flush=True)
print('main',str(f.cmd('component.list'))[:250]);dump('comps',dict(C=C,lib=lib,sizes=SIZES,styles=list(known)));print(f.save(P/'CL15-library.figcraft'))
