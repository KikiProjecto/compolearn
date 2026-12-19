from studio import *
# Anchor points are in the source vectors' coordinates, shared with HTML.
PARTS={
 'cpu':[(223,109,'Heat spreader','Heat spreader','Menyalurkan panas dari chip ke CPU cooler.','Transfers heat from the chip to the cooler.'),(382,208,'Silicon die','Silicon die','Berisi sirkuit yang menjalankan instruksi.','Contains the circuits that execute instructions.'),(211,311,'Substrate','Substrate','Menghubungkan chip ke pin di bawah CPU.','Connects the die to the contacts underneath the CPU.')],
 'ram':[(109,136,'DRAM chip','DRAM chip','Menyimpan data aktif selama ada daya.','Holds working data while power is on.'),(164,166,'Key notch','Key notch','Membantu memasang RAM dengan arah yang benar.','Aligns the memory module with its slot.'),(265,132,'Gold contacts','Gold contacts','Menghubungkan RAM ke jalur data dan daya.','Connect the module to data and power lines.')],
 'board':[(194,97,'CPU socket','CPU socket','Tempat memasang CPU yang kompatibel.','Holds a processor supported by the board.'),(250,122,'DIMM slots','DIMM slots','Menghubungkan RAM ke sistem.','Connect memory modules to the system.'),(115,138,'PCIe slot','PCIe slot','Tempat memasang expansion card, seperti GPU.','Connects an expansion card, such as a graphics card.')],
 'storage':[(220,75,'SSD enclosure','SSD enclosure','Melindungi PCB dan NAND flash chip.','Protects the circuit board and memory chips.'),(70,166,'Power connector','Power connector','Menerima daya dari power supply.','Draws power from the computer’s power supply.'),(121,192,'Data connector','Data connector','Mengirim dan menerima data melalui SATA cable.','Transfers data over the SATA cable.')]
}
# Position callout badges away from small features so students can see both.
OFFSET={'cpu':[(-192,-45),(186,-38),(-180,19)],'ram':[(-42,-72),(4,44),(48,25)],'board':[(-70,-63),(62,-60),(-63,42)],'storage':[(62,-33),(-28,38),(72,30)]}
def view_key(k):return 'anatomy' if k=='cpu' else k
def pinlayer(b,p,k,w,small=False):
 ref=view_key(k);s=w/(620 if k=='cpu' else 360);sz=24 if small else 32;h=w*(432/620 if k=='cpu' else 248/360);panel=b.frame(p,'Diagram / '+k+(' / Phone' if small else ''),w,h,fill='Canvas' if k=='cpu' else tiles[keys.index(k)],r=20 if small else 24,comp=True,main='center',cross='center');graphic(b,panel,ref,w)
 for i,((x,y,*_), (dx,dy)) in enumerate(zip(PARTS[k],OFFSET[k])):
  px=(x+dx)*s;py=(y+dy)*s
  stroke='Quiet' if k=='cpu' else 'Tile ink';a=Art(w,h);a.put('Leader '+str(i+1),line([(x*s,y*s),(px,py)]),'none',stroke,1.65 if small else 2.2);a.put('Anchor '+str(i+1),ellipse(x*s,y*s,3 if small else 5,3 if small else 5),'Accent','Carbon',1.5);
  if k!="cpu":a.draw(b,panel,w)
  tag=b.row(panel,'Pin '+str(i+1),sz,sz,main='center',r=sz/2,fill='Accent' if k=='cpu' else 'Tile ink',pos=(px-sz/2,py-sz/2));b.text(tag,str(i+1),'Label'if small else'Action','Carbon'if k=='cpu'else 'Ink')
 return panel
def studies(f,lib):
 f.cmd('page.select',id=lib);b=Batch(f,'Four study diagrams • labeled pins and linked illustration masters');p=b.frame(None,'10    Anatomy   /   Numbered diagrams',1440,1224,pad=48,gap=32,fill='Canvas',pos=(1536,2208));b.text(p,'Anatomy plates','Display');co={}
 for j in (0,2):
  row=b.row(p,'Annotated components','f',gap=32)
  for k in keys[j:j+2]:
   g=b.frame(row,k,656,gap=8);co['pins'+k]=pinlayer(b,g,k,656);b.text(g,'   /   '.join([r[3]for r in PARTS[k]]),'Action','Muted')
 q=b.frame(None,'11    Anatomy   /   Phone',936,824,pad=48,gap=32,fill='Canvas',pos=(3072,2208));b.text(q,'Phone diagrams','Display')
 for j in (0,2):
  row=b.row(q,'Annotated components','f',gap=32)
  for k in keys[j:j+2]:
   co['mobilePins'+k]=pinlayer(b,row,k,358,True)
 b.send();
 # Explicit components retain native nested instances and editable connector paths.
 for k,u in co.items():
  v=b.ref(u);C[k]=v;SIZES[k]=358 if k.startswith('mobile') else 656
 b=Batch(f,'Export presets • core, app icon, wordmarks, illustrations and diagrams');
 for key in ['logo','mono','app','brand0','brand1','cpu','ram','storage','board','anatomy','hero0','hero1',*co]:
  b.add('export.add',ids=[C[key]],setting=dict(size='1x',format='svg'));b.add('export.add',ids=[C[key]],setting=dict(size='2x',format='png',suffix='@2x'))
 b.set(7317,height=432);b.send();dump('art-ids',C)
