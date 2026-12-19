"""Original orthographic hardware drawings. All artwork is represented by editable vector paths."""
from math import *
import re,html
from collections import OrderedDict
from pathlib import Path
from xml.sax.saxutils import escape
from engine import *
T={'Canvas':'#101113','Surface':'#1D1F23','Surface raised':'#292C31','Ink':'#F7F7F9','Muted':'#B4B6BF','Accent':'#FF874F','CPU tile':'#FFB390','RAM tile':'#98DFC5','Board tile':'#C3B5F0','Storage tile':'#A5D3F7','Line':'#34373F','Control':'#7E838F','Graphite':'#171719','Selected':'#39261F','Positive':'#85DEC1','Negative':'#FFA29B','Paper':'#FFFFFF','Carbon':'#101113','Steel':'#4C5260','Frost':'#EFF2F7','Hover':'#FF9F73','Press':'#EA7646','Quiet':'#9397A2','Tile ink':'#19191E','Tile note':'#35313A','Backdrop':'#24272C'}
keys=['cpu','ram','board','storage']; tiles=['CPU tile','RAM tile','Board tile','Storage tile'];
def paint(k):return {'$var':k} if k in T else k
def num(x):return str(round(x,3)).rstrip('0').rstrip('.') if isinstance(x,float) else str(x)
def xy(x):return ' '.join(map(num,x))
def add(a,b):return tuple(u+v for u,v in zip(a,b))
def delta(a,b):return tuple(v-u for u,v in zip(a,b))
def mix(a,b,t):return tuple((1-t)*u+t*v for u,v in zip(a,b))
def poly(ps,r=0):
 if not r:return 'M'+'L'.join(map(xy,ps))+'Z'
 cmds=[]
 for i,c in enumerate(ps):
  prev=ps[i-1];nex=ps[(i+1)%len(ps)];start=mix(c,prev,min(.5,r/max(.0001,dist(c,prev))));end=mix(c,nex,min(.5,r/max(.0001,dist(c,nex))));cmds.append(('L' if i else 'M')+xy(start)+'Q'+xy(c)+' '+xy(end))
 return ''.join(cmds)+'Z'
def ellipse(x,y,w,h):
 a=w*.55228475;b=h*.55228475
 return f'M{xy((x+w,y))}C{xy((x+w,y+b,x+a,y+h,x,y+h))}C{xy((x-a,y+h,x-w,y+b,x-w,y))}C{xy((x-w,y-b,x-a,y-h,x,y-h))}C{xy((x+a,y-h,x+w,y-b,x+w,y))}Z'
def line(ps):return 'M'+'L'.join(map(xy,ps))
def scale_path(d,sc):return re.sub(r'-?\d+(?:\.\d+)?(?:e[+-]?\d+)?',lambda x:num(float(x[0])*sc),d)
class Art:
 def __init__(self,w,h):self.w=w;self.h=h;self.paths=[]
 def put(self,name,d,fill='none',st=None,sw=1,op=1):self.paths.append((name,d,fill,st,sw,op))
 def svg(self,ident='art',w=None):
  w=w or self.w; h=w*self.h/self.w;defs=[];inside=[]
  for i,(name,d,c,st,sw,o) in enumerate(self.paths):
   if type(c)==tuple:
    k=ident+'g'+str(i); defs.append(f'<linearGradient id="{k}" x1="0" y1="0" x2=".94" y2="1">'+''.join(f'<stop offset="{j/(len(c)-1)}" stop-color="{v}"/>' for j,v in enumerate(c))+'</linearGradient>');f=f'url(#{k})'
   else:f=T.get(c,c)
   at=(f' stroke="{T.get(st,st)}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if st else '')+(f' opacity="{o}"' if o!=1 else '')
   inside.append(f'<path data-layer="{escape(name)}" d="{d}" fill="{f}"{at}/>')
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{w}" height="{h}" aria-hidden="true"><defs>'+''.join(defs)+'</defs>'+''.join(inside)+'</svg>'
 def draw(self,b,p,w):
  s=w/self.w
  for n,d,c,st,sw,o in self.paths:
   props={'absolute':True,'opacity':o}
   if type(c)==tuple:props['fills']=[{'type':'linearGradient','stops':list(c),'from':[0,0],'to':[.94,1]}]
   else:props['fill']=paint(c)
   if st:props.update(stroke=paint(st),strokeWeight=sw*s,strokeJoin='round',strokeCap='round')
   b.add('node.create',name=n,type='vector',parent=p,path=scale_path(d,s),x=0,y=0,props=props,select=False)
# Rounded open hexagon. The central lozenge is the exposed silicon die.
logoPath='M49.3 14.1 L35.2 6.1 Q32 4.3 28.8 6.1 L10.8 16.4 Q7.6 18.3 7.6 22 L7.6 42 Q7.6 45.7 10.8 47.6 L28.8 57.9 Q32 59.7 35.2 57.9 L49.3 49.9'
def logo(mono=False):
 a=Art(64,64);a.put('Open circuit • C',logoPath,'none','Accent' if not mono else 'Carbon',9.6);a.put('Silicon core',poly([(32,19),(43.6,25.6),(43.6,38.4),(32,45),(20.4,38.4),(20.4,25.6)],2.8),'Ink' if not mono else 'Carbon');a.put('Bus terminal',poly([(48,28),(61.6,28),(61.6,36),(48,36)],2),'Accent' if not mono else 'Carbon');return a
alum=('#FFFFFF','#CECFD6','#F1F3F8','#999EAA'); nickel=('#F8F8FD','#999EAB','#DADAE2','#787E8B'); metal=('#A2A8BE','#F3F4FF','#747A91','#D0D5E1');gold=('#FFF3AF','#FFB647','#FFE095','#C67C2E');orange=('#FFA678','#F1632F','#FF955C','#AB3D19');black=('#444A5B','#202430','#343848','#181C26'); graphite=('#2C303D','#171B23');ink='#111621';soft='#4A5263';silver='#B2B9C5';teal='#559980'
class Iso(Art):
 def __init__(self,w=360,h=248,x=180,y=138,ux=.87,uy=.46,vx=-.87,vy=.46,z=1):
  super().__init__(w,h);self.origin=(x,y);self.u=(ux,uy);self.v=(vx,vy);self.z=z
 def at(self,x,y,z=0):return (self.origin[0]+self.u[0]*x+self.v[0]*y,self.origin[1]+self.u[1]*x+self.v[1]*y-z*self.z)
 def rect(self,x,y,z,w,l,r=0):return poly([self.at(x,y,z),self.at(x+w,y,z),self.at(x+w,y+l,z),self.at(x,y+l,z)],r)
 def disc(self,x,y,z,r):return poly([self.at(x+r*cos(t*pi/18),y+r*sin(t*pi/18),z) for t in range(36)])
 def plot(self,pts):return line([self.at(*p) for p in pts])
 def face(self,pts,r=0):return poly([self.at(*p) for p in pts],r)
 def box(self,n,x,y,z,w,l,h,c,front=soft,side=ink,r=2,edge=None):
  a,b=x+w,y+l;top=z+h;d=self.rect(x,y,z,w,l,r);self.put(n+' • underside',d,side)
  # Solid mitred sidewalls and a bevel following the cap
  self.put(n+' • right',self.face([(a,y,z),(a,b,z),(a,b,top),(a,y,top)],r*.38),side)
  self.put(n+' • front',self.face([(x,b,z),(a,b,z),(a,b,top),(x,b,top)],r*.38),front)
  self.put(n+' • surface',self.rect(x,y,top,w,l,r),c,edge,.85)
 def shadow(self,x,y,z,w,l,alpha=.26,r=7):
  for s,m in [(14,.09),(10,.14),(6,.2),(3,.29),(0,.48)]:self.put('Soft contact',self.rect(x-s,y-s,z,w+2*s,l+2*s,r+s),'#10121B',op=m*alpha)
 def traces(self,x,y,z,num=7,step=3,le=16,c='#9FABB3',sw=.85,flip=1):
  lines='';dots=''
  for i in range(num):
   u=x+i*step; path=[(u,y,z),(u,y+le*.4*flip,z),(u+le*.2,y+le*.6*flip,z),(u+le*.2,y+le*(.72+.12*(i%3))*flip,z)];lines+=self.plot(path);dots+=self.disc(*path[-1],sw*1.65)
  self.put('Signal lanes',lines,'none',c,sw,.8);self.put('Via array',dots,c)
 def screw(self,x,y,z,r):
  self.put('Mount hole • outer ring',self.disc(x,y,z,r),metal);self.put('Mount hole • recess',self.disc(x,y,z,r*.58),ink);self.put('Mount hole • notch',self.plot([(x-.5*r,y,z),(x+.5*r,y,z)]),'none',silver,.66)
 def chip(self,x,y,z,w,h):self.box('Controller',x,y,z,w,h,3,black,ink,'#0C0F17',1,'#606479')
 def seal(self,x,y,z,size,col,core=None):
  def p(a,b):return self.at(x+size*(a-32)/64,y+size*(b-32)/64,z)
  self.put('CompoLearn • signature',line([p(*v) for v in [(49,14),(32,4.8),(7.6,19),(7.6,45),(32,59.2),(49,50)]]),'none',col,7.6*size/64)
  self.put('CompoLearn • die',poly([p(*v) for v in [(32,19),(43.6,25.6),(43.6,38.4),(32,45),(20.4,38.4),(20.4,25.6)]],size*.025),core or col)
  self.put('CompoLearn • port',line([p(50,32),p(59.5,32)]),'none',col,6.8*size/64)

def cpu():
 a=Iso(y=136,uy=.5,vy=.5)
 a.shadow(-76,-76,-9,158,158,.34,9)
 for j in [0,1]:
  dt='';dk=''
  for i in range(20):
   t=-73+i*7.6
   for r in range(2):
    x,y=(t,82-7*r) if j==0 else (82-7*r,t);dt+=a.disc(x,y,-7,2.3);dk+=a.plot([(x,y,-6),(x,y,2)])
  a.put('Gold contact ends',dt,'#9C4B16');a.put('Pin grid',dk,'none',('#FFBD54' if j==0 else '#C96E24'),4)
 a.box('Substrate',-86,-86,2,172,172,7,('#455361','#131D2A','#323C4B'),'#222B3C','#111520',6,'#566171')
 for w in [160,154]:a.put('Copper foil',a.rect(-w/2,-w/2,9,w,w,3),'none','#F5A34F',1)
 for i in (0,1,2,3):
  paths='';cap=''
  for j in range(18):
   q=-68+j*7.8;x,y=[(q,73),(73,q),(q,-77),(-77,q)][i];paths+=a.rect(x,y,10,4,4,.6);cap+=a.rect(x+.6,y+.6,10,2.8,2.8,.35)
  a.put('Contact array',paths,gold);a.put('Ceramic insulators',cap,'#5F462D')
 a.shadow(-63,-64,9,130,130,.75,6);a.box('Thermal pad',-66,-66,10,132,132,9,nickel,'#777D87','#535864',5,'#D7DCE3');a.box('Spreader',-62,-62,19,124,124,14,alum,metal,'#777986',6,'#FAFCFF');a.put('Fine chamfer',a.rect(-59,-59,33,118,118,5),'none','#F8F9FE',1.4);a.put('Registration',a.face([(-52,52,33),(-40,52,33),(-52,40,33)],1),'#CF7333');a.seal(0,0,33,48,'#3A3E49','#F97A3D');return a

def ram():
 a=Iso(x=170,y=169,ux=.957,uy=-.292,vx=-.15,vy=1,z=1)
 a.put('Ambient occlusion',ellipse(181,200,137,15),'#084430',op=.09);a.put('Contact shadow',ellipse(180,198,111,10),'#0B5037',op=.1)
 def pl(x,y,w,h,r=0,z=0):return a.rect(x,y,z,w,h,r)
 a.put('PCB thickness',pl(-146,-108,294,110,6,-4),'#123D34');a.put('Board',pl(-148,-108,294,110,6),('#236355','#458F75','#16584D','#104839'),'#0E5545',1.4)
 a.put('Notch',pl(-146,-16,290,16,1),'#182D28');
 for i in (0,1):
  a.put('Edge connector', ''.join(pl(-141+j*5,-14,3.9,14,.75) for j in (range(26) if not i else range(28,57))),gold)
 a.put('Key',pl(-11,-13,8,17,2),'RAM tile');
 a.put('Bus lines',''.join(a.plot([(i,-15,0),(i,-23,0),(i+5,-28,0),(i+5,-80,0)]) for i in range(-137,136,5)),'none','#98CCA5',.7,.69)
 for x in [-138,-16,120]:
  a.put('Pads', ''.join(pl(x+j*6,-95,4,5,.7) for j in range(3)),gold)
 for i in range(6):
  x=-135+i*45
  a.put('Solder', ''.join(pl(x+2+j*4,-38,2.2,6,.7) + pl(x+2+j*4,-85,2.2,6,.7) for j in range(8)),nickel)
  a.put('DRAM • body',pl(x,-79,36,44,2,-3),ink);a.put('DRAM • die',pl(x,-80,36,44,2),black,'#6A857B',.9)
  a.put('Etched serial',pl(x+7,-52,18,1.35)+pl(x+7,-48,13,1.3),'#828790');a.put('Index',ellipse(*a.at(x+7,-72),1.7,1.8),'#BBC1C5')
 a.put('Alignment details',pl(-140,-103,68,3,1)+pl(72,-103,65,3,1),'#9FDABC');return a

def board():
 a=Iso(y=135,ux=.93,uy=.505,vx=-.89,vy=.52);a.shadow(-70,-87,-7,146,184,.32);a.box('PCB',-74,-91,0,148,182,7,('#574D7D','#34364E','#25263D'),'#252238','#141624',5,'#64568B')
 for x in [-65,65]:
  for y in [-82,82]:a.screw(x,y,7,4)
 a.traces(-34,-5,7,10,3.4,34,'#CBAEF3',1.1);a.traces(-48,62,7,17,3,16,'#B5A4D3',.78);a.traces(28,-37,7,6,4,66,'#8470C7',.85)
 a.box('I/O plate',-74,-72,7,18,84,20,metal,'#787A8A','#575A72',2,'#D6D7E7')
 for y in [-66,-39,-12]:a.put('USB ports',a.rect(-72,y,27,14,18,1),black,'#D1DBE0',1)
 a.box('Socket • frame',-45,-61,7,60,60,6,alum,'#898896','#5C566C',2,'#FBF7FF');a.box('Socket • retainer',-39,-55,13,48,48,1,black,ink,ink,1);a.put('Grid • contacts',a.rect(-35,-51,14,40,40,1),gold);a.put('Socket • well',a.rect(-26,-42,14,22,22,1),ink);a.put('Socket • interior',a.rect(-23,-39,14,16,16,1),'#534972');
 for j in range(4):
  x=23+j*8;a.box('DIMM',x,-76,7,5,85,9,'#D4C5F7' if j%2 else '#767397','#4C4963','#28223D',.9);a.put('DIMM • slot',a.plot([(x+2.5,-71,16),(x+2.5,5,16)]),'none',ink,2);a.put('Latch',a.rect(x,-75,16,5,4)+a.rect(x,4,16,5,4),'#EFEBFF')
 a.box('Power',58,-62,7,10,42,10,black);a.put('Power pins',''.join(a.rect(60,y,17,6,3)for y in range(-60,-21,5)),'#0F111A');a.put('Regulator bank',''.join(a.rect(x,-78,7,6,10,1)for x in range(-43,16,9)),metal)
 for y in [25,49]:
  a.box('PCI Express',-56,y,7,76,8,6,('#E0D8FB','#A28DDE') if y==25 else nickel,'#554D6A','#191829',1);a.put('Keyed lane',a.rect(-52,y+2,13,14,4)+a.rect(-35,y+2,13,52,4),ink)
 a.box('Heatsink',30,24,7,34,36,10,black);a.put('Fins',''.join(a.rect(31+i*4,25,17,2,34,.5)for i in range(8)),'#A197CD');a.put('CMOS battery',a.disc(6,70,8,11),metal,ink,2);a.put('Positive mark',a.plot([(1,70,9),(11,70,9)])+a.plot([(6,65,9),(6,75,9)]),'none',soft,1.5)
 a.put('Headers', ''.join(a.rect(36+j*6,68,7,4,8)for j in range(5))+''.join(a.rect(-56+j*5,80,7,3,5)for j in range(9)),gold);a.chip(-59,61,7,15,14);return a

def storage():
 a=Iso(y=136,ux=.91,uy=.48,vx=-.94,vy=.49);a.shadow(-63,-90,-6,134,192,.33,11);a.box('SATA SSD • enclosure',-66,-96,0,132,192,17,black,'#343C4E','#1D222F',9,'#657283');a.box('SATA SSD • alloy',-66,-96,17,132,192,8,('#F8FBFF','#BAD4E8','#95AFC9','#DEE8F4'),nickel,'#546C86',9,'#F5FCFF')
 for x in [-55,55]:
  for y in [-83,83]:a.screw(x,y,25,3.7)
 a.put('Inset',a.rect(-54,-69,25,108,138,7),'none','#E8F7FF',1.4);a.seal(0,-8,25,58,'#253650','#3184DD');a.put('Etched serial',''.join(a.rect(-30+j*3,44,25,1.6,10 if j%2 else 8)for j in range(20)),'#668198');a.put('Recess',a.face([(-52,96,2),(50,96,2),(50,96,15),(-52,96,15)]),ink)
 a.put('Data and power • 7 + 15', ''.join(a.face([(x,96,4),(x+2.55,96,4),(x+2.55,96,11),(x,96,11)])for x in list(range(-48,10,4))+list(range(18,46,4))),gold)
 for y in [-66,70]:a.put('Side fastener',ellipse(*a.at(66,y,10),3,3),'#93A4B8',ink,1.7)
 return a
def exploded():
 # Parallel projection. Substrate, gate array, silicon and heat spreader are intentionally separated.
 a=Iso(620,432,x=314,y=308,ux=1.07,uy=.416,vx=-1.07,vy=.416);cx,cy=a.origin
 for i in range(1,6):a.put('Drawing grid • '+str(i),a.rect(-84-i*11,-84-i*11,0,168+i*22,168+i*22,10),'none','#42454D',1,.94-.16*i)
 a.put('Signal routing',''.join(a.plot(pts) for pts in [[(96,22,3),(120,22,3),(142,0,3),(206,0,3),(212,-6,3)],[(96,32,3),(132,32,3),(150,14,3),(205,14,3)],[(96,42,3),(143,42,3),(166,19,3),(195,19,3)],[(-92,18,3),(-146,18,3),(-166,38,3),(-200,38,3)],[(-92,28,3),(-140,28,3),(-160,48,3),(-200,48,3)],[(-92,38,3),(-130,38,3),(-153,61,3),(-180,61,3)]]),'none','#414046',1.05)
 a.put('Via terminals',''.join(a.disc(x,y,3,3.5)for x,y in [(212,-6),(205,14),(195,19),(-200,38),(-200,48),(-180,61)]),'#797B83')
 for j in [0,1]:
  u='';v=''
  for i in range(26):
   t=-85+i*6.78
   for l in range(2):
    x,y=(t,90-6*l) if j==0 else (90-6*l,t);u+=a.plot([(x,y,5),(x,y,19)]);v+=a.plot([(x-1,y,6),(x-1,y,17)])
  a.put('Gold thermal contacts',u,'none','#CC7632' if j else '#EEA14E',4.65);a.put('Reflected edge',v,'none','#FFF0AD',1.3)
 a.box('Substrate',-94,-94,19,188,188,12,('#515B72','#1D2230','#2D3649'),'#393F50','#1A1C27',6,'#798097');a.put('Lamination',a.plot([(-92,94,23),(93,94,23),(94,-92,23)]),'none','#C9905B',1.6)
 a.put('PCB rim',a.rect(-88,-88,31,176,176,4),'none','#ADB4C7',1.4);a.put('Ground traces',a.rect(-85,-85,31,170,170,4),'none','#F6AF66',1)
 for i in [0,1,2,3]:
  traces='';contacts='';vias=''
  for j in range(27):
   t=-78+j*6
   def q(s,u):return [(s,u,31),(u,s,31),(s,-u,31),(-u,s,31)][i]
   v=q(t,76);traces+=a.plot([v,q(t,69),q(t*.68,47),q(t*.68,36)]);contacts+=a.face([q(t-1.8,76),q(t+1.8,76),q(t+1.8,82),q(t-1.8,82)],.52);vias+=a.disc(*v,1.02)
  a.put('Copper tracks',traces,'none','#CD9264',.82);a.put('Pads',contacts,gold);a.put('Bond array',vias,'#FFF0CC')
 a.box('Package • recess',-54,-54,31,108,108,5,black,ink,ink,4,'#D9AC7B');a.put('Pad field',''.join(a.rect(i,j,36,3.8,3.8,.5) for i in range(-48,49,7) for j in range(-48,49,7)),gold)
 for x,y in [(-66,66),(66,-66),(66,66),(-66,-66)]:a.put('Assembly guide',a.plot([(x,y,35),(x,y,190)]),'none','#E6C5AC',1,.28)
 a.box('Logic die • bezel',-49,-49,91,98,98,14,('#FFBC81','#FF8848','#F35B24'),'#C54816','#A9300E',4,'#FFDCAC');a.put('Die • edge',a.plot([(-47,49,95),(49,49,95),(49,-46,95)]),'none','#FF9943',2)
 a.put('Die • transistors',a.rect(-45,-45,105,90,90,2),('#682110','#C43E17','#94300F'),'#FFF2C9',.92)
 for i in (-41,22):
  for j in range(-41,40,21):a.put('Execution unit',a.rect(i,j,105,19,18,1),orange,'#FFBD78',.7)
 a.put('Cache banks',''.join(a.rect(-19,j,105,38,5) for j in (-41,-34,-27,22,29,36)),gold);a.put('Controller',a.rect(-19,-19,105,38,38,2),('#FFD268','#FF6D2B','#FA4820'),'#FFF5C2',1.2);a.put('Die • gate details',''.join(a.rect(x,y,105,7.6,7.6,.5) for x in range(-16,16,9) for y in range(-16,16,9)),'#FFE99A',op=.68)
 a.box('Thermal spreader • edge',-75,-75,174,150,150,13,alum,('#747784','#9E9FAB','#494F61'),'#575B6B',8,'#FBFBFF');a.box('Heat spreader • engraved',-70,-70,187,140,140,22,('#FCFDFF','#DFE5EE','#A7ABBA','#E7E8F0','#A2A3AF'),('#555A6E','#CDD1D7','#8B91A3','#F7F6F2'),('#3E434E','#858EA3','#696F81','#454D5A'),8,'#F4F5FE');a.put('Grind',a.rect(-66,-66,209,132,132,6),'none','#EFF4FF',1.25);a.put('Registration',a.face([(-56,56,209),(-43,56,209),(-56,43,209)],1),'#DF6325');a.seal(0,0,209,54,'#323849','#FC773C')
 # Annotator's rings, pointing to the actual layer — labels are native text outside this component
 for n,(x,y),(tx,ty),dx in [('Lid',(223,109),(74,64),64),('Die',(382,208),(515,170),59),('Base',(211,311),(68,330),53)]:
  a.put(n+' • leader',line([(x,y),(x+(tx-x)*.38,y),(tx,ty),(tx+(-dx if tx<x else dx),ty)]),'none','#9195A1',1.15);a.put(n+' • pin',ellipse(x,y,5.5,5.5),'#FF8547','#15171B',2.2)
 return a
ICON={'next':'M5 12H19 M13 6L19 12L13 18','prev':'M19 12H5 M11 6L5 12L11 18','up':'M6 18L18 6 M7 6H18V17','chevron':'M9 5L16 12L9 19','down':'M5 9L12 16L19 9','back':'M15 5L8 12L15 19','close':'M6 6L18 18M18 6L6 18','plus':'M4 12H20M12 4V20','book':'M12 6C8 3 4 4 2 5V19C6 17 9 18 12 20C15 18 18 17 22 19V5C18 3 14 4 12 6V20','history':'M3 5V10H8 M3.4 10C5 2 16 0 20 8C25 19 9 27 4 16M12 7V12L15.5 14','manage':'M13 5H6Q3 5 3 8V18Q3 21 6 21H16Q19 21 19 18V12M8 16L9 12L18 3Q19 2 20 3L21 4Q22 5 21 6L12 15Z','review':'M9 4H6Q4 4 4 7V19Q4 21 6 21H18Q20 21 20 19V7Q20 4 18 4H15M9 2H15V6H9Z M8.5 13L11 15.5L16 10','person':ellipse(12,8,4,4)+'M4 21C4 12 20 12 20 21','check':'M4 12L10 18L20 6','list':'M8 6H21 M8 12H21 M8 18H21 M3 6H3.3 M3 12H3.3 M3 18H3.3','chip':poly([(5,5),(19,5),(19,19),(5,19)],3)+'M9 2V5M15 2V5M9 19V22M15 19V22M2 9H5M2 15H5M19 9H22M19 15H22M9 9H15V15H9Z','lock':'M7 10V8C7 1 17 1 17 8V10 M6 10H18Q20 10 20 12V19Q20 21 18 21H6Q4 21 4 19V12Q4 10 6 10Z M12 14V17','info':ellipse(12,12,9.4,9.4)+'M12 11V16M12 7.6V7.8','quiz':'M5 3H19Q21 3 21 5V19Q21 21 19 21H5Q3 21 3 19V5Q3 3 5 3Z M9 9C9 5 15 5 15 9Q15 11 12 12V13 M12 16V16.3','photo':poly([(2,4),(22,4),(22,20),(2,20)],3)+ellipse(8,9,1.6,1.6)+'M3 18L8 13L11 16L16 11L22 17','grid':''.join(poly([(x,y),(x+7,y),(x+7,y+7),(x,y+7)],1.8)for x in [3,14]for y in [3,14]),'retry':'M4 4V10H10 M4 10A8.6 8.6 0 1 1 5 17'}
ICON['retry']='M4 4V10H10M4 10C7 1 21 2 21 12C21 21 10 24 5 17'
def icon(n,c='Ink'):
 a=Art(24,24);a.put(n,ICON[n],'none',c,1.9);return a
