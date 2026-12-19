"""Canonical labels for the 4 lessons, keyed to original lesson and field identity."""
from pathlib import Path
import json,re,copy
wd=Path(__file__).resolve().parent
prior=json.loads((wd/'precheck/content.json').read_text()); data=copy.deepcopy(prior);id=data['id'];en=data['en']
labels={'Penyimpanan':'Storage','PENYIMPANAN':'STORAGE','Penyebar panas':'Heat spreader','Chip silikon':'Silicon die','Substrat':'Substrate','Chip DRAM':'DRAM chip','Takik':'Key notch','Kontak emas':'Gold contacts','Soket CPU':'CPU socket','Slot DIMM':'DIMM slots','Slot PCIe':'PCIe slot','Casing SSD':'SSD enclosure','Konektor daya':'Power connector','Konektor data':'Data connector','SSD SATA 2,5 inci':'2.5-inch SATA SSD','Inti':'Core','Soket':'Socket','Kanal':'Channel','Volatil':'Volatile','Prosesor dan memori':'CPU dan RAM','Intel Core i7-12700KF  ·  kontak':'Intel Core i7-12700KF  ·  contacts','Intel Core i7-12700KF  ·  atas':'Intel Core i7-12700KF  ·  top','Menyalurkan panas dari chip ke pendingin.':'Menyalurkan panas dari chip ke CPU cooler.','Menghubungkan chip dengan kontak di bawah CPU.':'Menghubungkan chip ke pin di bawah CPU.','Menentukan arah modul saat dipasang ke slot.':'Membantu memasang RAM dengan arah yang benar.','Menghubungkan modul ke jalur data dan daya.':'Menghubungkan RAM ke jalur data dan daya.','Tempat memasang prosesor yang sesuai.':'Tempat memasang CPU yang kompatibel.','Menghubungkan modul RAM ke sistem.':'Menghubungkan RAM ke sistem.','Menghubungkan kartu tambahan, seperti kartu grafis.':'Tempat memasang expansion card, seperti GPU.','Melindungi papan sirkuit dan chip memori.':'Melindungi PCB dan NAND flash chip.','Menerima daya dari catu daya komputer.':'Menerima daya dari power supply.','Mengirim dan menerima data melalui kabel SATA.':'Mengirim dan menerima data melalui SATA cable.','HASIL KUIS   /   PENYIMPANAN':'HASIL KUIS   /   STORAGE'}
def edit(k,**kw):id[k].update(kw)
def q(k,i,question=None,options=None,why=None):
 a=id[k]['qs'][i-1]
 if question:a['q']=question
 if options:
  for j,v in enumerate(options):
   if v:a['options'][j]=v
 if why:a['why']=why
edit('cpu',sub='Menjalankan instruksi',intro='CPU menjalankan instruksi program dan mengatur kerja komputer. Kinerjanya dipengaruhi beban kerja, desain, daya, dan suhu.',body='Control unit mengatur urutan instruksi. Arithmetic logic unit (ALU) menjalankan operasi hitung dan logika. Cache menyimpan data yang sering diakses di dekat core.',points=['Pastikan CPU socket dan firmware motherboard mendukung CPU yang dipilih.','Pendinginan membantu menjaga suhu CPU dalam batas aman.','Jumlah core dan thread hanya dua dari banyak faktor yang memengaruhi kinerja.'],terms=[['Core','Bagian CPU yang menjalankan instruksi.'],['Cache','Memori cepat di dekat core CPU.'],['Socket','Penghubung fisik dan listrik antara CPU dan motherboard.']])
q('cpu',1,options=[None,None,None,'SATA connector'],why='CPU membaca dan menjalankan instruksi program.')
q('cpu',2,options=['Menyimpan data yang sering diakses di dekat core'],why='Cache mempercepat akses ke data dan instruksi yang sering digunakan.')
q('cpu',3,'Apa fungsi CPU socket?',['Menghubungkan CPU ke motherboard','Menyediakan SSD bay','Melindungi RAM','Menambah fan'],'CPU socket menghubungkan CPU ke motherboard secara fisik dan elektrik.')
q('cpu',4,options=[None,None,'Mengubah monitor connector'])
q('cpu',5,'Apakah jumlah core saja menentukan kinerja CPU?',[None,None,'Hanya untuk Storage'])
edit('ram',sub='Menampung data aktif',intro='RAM menampung data yang sedang dipakai agar CPU bisa mengaksesnya dengan cepat. Data di RAM hilang saat komputer mati.',body='RAM dipasang di memory slot pada motherboard. Desktop umumnya memakai DIMM. Perangkat yang lebih kecil bisa memakai bentuk lain. Generasi RAM harus sesuai dengan motherboard.',points=['Kapasitas RAM yang cukup membantu beberapa aplikasi berjalan bersamaan.','Berkas di RAM perlu disimpan ke Storage agar tetap ada saat listrik mati.','Cek jenis dan generasi RAM yang didukung motherboard.'],terms=[['Volatile','Data hilang ketika daya terputus.'],['DIMM','Bentuk RAM module yang umum untuk desktop.'],['Channel','Jalur komunikasi antara CPU dan RAM.']])
q('ram',1,options=[None,None,'Menghubungkan power cable','Menjalankan CPU cooler'],why='RAM membuat data yang sedang dipakai cepat diakses oleh CPU.')
q('ram',2,'Apa arti volatile pada RAM?', [None,None,None,'RAM selalu memerlukan fan'])
q('ram',3,'Di mana RAM dipasang?',['Memory slot','CPU socket','SATA connector','Audio port'],'RAM dipasang di memory slot yang sesuai pada motherboard.')
q('ram',4,'Bentuk RAM module apa yang umum untuk desktop?',why='DIMM adalah bentuk RAM module yang umum untuk desktop.')
q('ram',5,options=['Jenis dan generasi RAM yang didukung motherboard','Warna PC case',None,'Ukuran monitor'],why='Periksa jenis, generasi, dan kapasitas RAM yang didukung motherboard.')
edit('board',full='Main circuit board',sub='Menghubungkan komponen',intro='Motherboard menghubungkan CPU, RAM, dan Storage. CPU socket, chipset, dan jenis RAM menentukan komponen yang bisa dipasang.',body='Komponen bertukar data melalui jalur pada motherboard. Power connector menyalurkan daya, sedangkan expansion slot menghubungkan perangkat tambahan.',points=['Periksa apakah CPU socket dan firmware mendukung CPU yang dipilih.','Jumlah slot dan connector berbeda untuk setiap model motherboard.','ASRock pada foto memakai AMD AM4 dan tidak mendukung Intel Core i7-12700KF.'],terms=[['CPU socket','Tempat memasang CPU yang kompatibel.'],['DIMM','Jenis RAM module yang dipasang di DIMM slot.'],['SATA','Antarmuka untuk SATA SSD dan HDD.']])
q('board',1,why='Motherboard menyediakan jalur agar semua komponen bisa saling berkomunikasi.')
q('board',2,'Di bagian mana CPU dipasang?',['CPU socket','SIM card slot','Audio port','Mouse battery'],'CPU dipasang di CPU socket yang kompatibel pada motherboard.')
q('board',3,'Bagaimana cara memastikan CPU cocok dengan motherboard?',['Periksa socket dan dukungan firmware','Periksa warna logo','Ukur keyboard','Periksa jenis printer paper'],'CPU socket dan firmware motherboard harus mendukung CPU yang dipilih.')
q('board',4,'Slot apa yang biasa digunakan untuk RAM desktop?',[None,'CPU socket','Network port','Fan header'],'RAM desktop umumnya dipasang di DIMM slot.')
q('board',5,'Platform apa yang dipakai ASRock A320M-DVS R4.0 pada foto?',[None,None,None,'Tanpa socket'],'Motherboard pada foto memakai AMD AM4. CPU Intel di materi lain tidak cocok untuk model ini.')
edit('storage',name='Storage',full='Long-term data storage',sub='Menyimpan berkas',intro='Storage menyimpan sistem operasi, aplikasi, dan berkas meski komputer mati. Contohnya SATA SSD, NVMe SSD, dan HDD.',body='SSD menyimpan data di flash memory tanpa bagian bergerak. HDD memakai magnetic platter yang berputar. Cek ukuran dan jenis koneksi yang didukung komputer.',points=['Samsung 870 QVO pada foto adalah 2.5-inch SATA SSD berkapasitas 8 TB.','Foto PCB berasal dari model lain, yaitu Patriot P210 1 TB.','Pastikan komputer mendukung bentuk fisik dan antarmuka SSD.'],terms=[['SATA','Antarmuka untuk banyak jenis SSD dan HDD.'],['NVMe','Protokol berbasis PCIe yang sering digunakan pada M.2 SSD.'],['NAND','Jenis flash memory yang digunakan dalam SSD.']])
q('storage',1,'Apa fungsi Storage?',[None,None,'Menyegarkan tampilan monitor','Mengatur fan saja'],'Storage mempertahankan data saat komputer mati.')
q('storage',2,options=['SSD memakai flash memory dan HDD memakai magnetic platter','SSD selalu memakai platter yang berputar'],why='SSD menggunakan flash memory. HDD menyimpan data di magnetic platter yang berputar.')
q('storage',3,'Antarmuka apa yang dipakai Samsung 870 QVO pada foto?',['SATA','M.2 NVMe'],'Samsung 870 QVO pada foto adalah 2.5-inch SATA SSD.')
q('storage',4,options=[None,None,None,'Keyboard key'])
q('storage',5,options=[None,'Satu SSD dengan kapasitas yang sama',None,'RAM module'],why='Foto menampilkan dua SSD berbeda, yaitu Patriot P210 dan Samsung 870 QVO.')
en['storage']['full']='Long-term data storage';en['board']['full']='Main circuit board';en['cpu']['qs'][2][0]='What does a CPU socket do?';en['cpu']['qs'][2][1]=['Connects the CPU to the motherboard','Provides a bay for an SSD','Protects RAM','Adds an extra fan'];en['storage']['qs'][0][3]='Storage keeps data when the computer is switched off.';en['storage']['qs'][2][1][0]='SATA';en['board']['qs'][4][0]='Which platform does the pictured ASRock A320M-DVS R4.0 use?';en['board']['terms'][1][1]='A memory module that fits a DIMM slot.';en['storage']['qs'][4][1][1]='One SSD with the same capacity';en['board']['qs'][2][0]='How do you check CPU and motherboard compatibility?';en['board']['qs'][2][1]=['Check socket and firmware support','Check the logo color','Measure the keyboard','Check the printer paper type']
# Pair field values only at matching source paths. Do not rewrite names, author notes or user-entered text.
def pairs(a,b):
 if a==b:return
 if isinstance(a,dict):
  for k,t in a.items():yield from pairs(t,b[k])
 elif isinstance(a,list):
  assert len(a)==len(b)
  for i,t in enumerate(a):yield from pairs(t,b[i])
 elif isinstance(a,str):yield a,b
 else:raise Exception((a,b))
for old,new in pairs(prior,data):
 if old in labels:assert labels[old]==new,(old,new,labels[old])
 labels[old]=new
for lang,lessons in prior.items():
 for k,t in lessons.items():
  for i,question in enumerate(t['qs']):
   name=question['q']if lang=='id' else question[0]
   if name in labels:labels[f'0{i+1}    '+name]=f'0{i+1}    '+labels[name]
if __name__=='__main__':
 (wd/'content.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
 for file in ('studio.py','kit.py','anatomy.py','pages.py','views.js'):
  s=(wd/'precheck'/file).read_text()
  for old,new in labels.items():s=s.replace("'"+old+"'","'"+new+"'")
  s=s.replace('(50,22)','(72,30)').replace('Papan AMD AM4 ini tidak cocok dengan prosesor Intel di materi CPU.','Motherboard AMD AM4 ini tidak mendukung CPU Intel di materi CPU.').replace("ui(en,'kontak','contacts')","'contacts'").replace("ui(en,'atas','top')","'top'")
  (wd/file).write_text(s)
 print(len(labels),'mapped',len(set(labels).intersection(json.load(open('names-prior.json')))))
