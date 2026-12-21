import csv, re, subprocess, sys, pathlib, collections,json
from PIL import Image, ImageDraw, ImageFont
import pypdfium2 as pdf
from pathlib import Path
root=Path(sys.argv[1]);Path('source').mkdir(exist_ok=True);Path('grids').mkdir(exist_ok=True)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',11)
meta=[]; lst=[]; nums=[];pages=[]
for i,p in enumerate(sorted(p.parent.parent for p in root.glob('*[0-9]/data/measurements.csv'))):
 name=p.name
 f=p/'source/paper.pdf'
 inv=list(csv.DictReader((p/'documentation/figure_inventory.csv').open()))
 txt=subprocess.run(['pdftotext','-layout',str(f),'-'],capture_output=True).stdout.decode(errors='replace')
 (Path('source')/(name+'.txt')).write_text(txt)
 doc=pdf.PdfDocument(f)
 bypage=collections.defaultdict(list); figs=set()
 for r in inv:
  fig=r['figure']; key=re.search(r'^(?:fig(?:ure)?[. ]*)?(\d+)',fig,re.I)
  if key:
   key=int(key[1]);figs.add(key)
  else:key=fig
  val=r.get('pdf_page',r.get('pdf_pages',''))
  for a,b in re.findall(r'(\d+)(?:\s*[-–]\s*(\d+))?',val):
   for page in range(int(a),int(b or a)+1):
    if key not in bypage[page]: bypage[page].append(key)
 views=collections.defaultdict(list)
 for q in sorted(p.glob('figures/*/rois.json')):
  j=json.loads(q.read_text());views[int(j['pdf_page'])].append(q.parent.name)
 others=[];captions=set()
 for n in range(1,len(doc)+1):
  pg=doc[n-1]
  t=txt.split('\f')[n-1] if n<=len(txt.split('\f')) else ''
  refs=sorted(set(int(x) for x in re.findall(r'\bfig(?:ure)?s?\.?\s*(\d{1,3})\b',t,re.I)))
  captions.update(refs)
  extra=sorted(set(refs)-figs)
  if extra:others.append((n,extra))
  pic=pg.render(scale=156/max(pg.get_size())).to_pil().convert('RGB')
  pages.append((i+1,n,pic,bypage[n],views[n]))
  lst.append([name,n,','.join(map(str,bypage[n])),','.join(views[n]),','.join(map(str,refs)),','.join(map(str,extra))])
  pg.close()
 print(i+1,name,len(doc),len(figs),max(figs),sum(bool(v) for v in views.values()),len(captions&figs),others[:6],flush=True)
 nums.append([name,len(doc),len(figs),max(figs),','.join(map(str,sorted(set(range(1,max(figs)+1))-figs))),sum(bool(v) for v in views.values()),len(captions&figs),str(others)])
 doc.close()
for fn,rows,head in [('pdf_pages',lst,'paper page inventory_figures saved_views text_mentions out_of_inventory_mentions'),('papers',nums,'paper pages numbered_figures last_number gaps pages_with_views numbers_in_text extra_mentions')]:
 with open(fn+'.csv','w') as out:
  w=csv.writer(out); w.writerow(head.split());w.writerows(rows)
for k in range(0,len(pages),100):
 im=Image.new('RGB',(1420,1740),'#e8ecf0'); d=ImageDraw.Draw(im)
 for h,(i,n,pic,ff,vv) in enumerate(pages[k:k+100]):
  x=h%10*142;y=h//10*174
  pic.thumbnail((140,155));im.paste(pic,(x+(140-pic.width)//2,y+16))
  d.text((x+1,y+1),f'{i} p{n}   '+','.join(map(str,ff)),fill='#02745b' if vv else '#ac381c' if ff else '#273248',font=font)
 im.save(f'grids/p{k//100}.jpg',quality=90)
