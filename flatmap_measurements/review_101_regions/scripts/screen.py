"""Run from review/scripts, with flatmap_measurements as first argument and output folder as second."""
import numpy as np, cv2, csv, sys, zipfile, io, json
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
root=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True)
cv2.setNumThreads(1)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',12)
def masks(p):
 j=json.loads((p/'rois.json').read_text())
 labels=[r['label'] for r in j['rois']]
 if (p/'Masks.tif.zip').exists():
  with zipfile.ZipFile(p/'Masks.tif.zip') as z:
   f=Image.open(io.BytesIO(z.read(z.namelist()[0])))
   n=f.n_frames
   assert n-len(labels) in (0,1),(p,n,len(labels))
   if n>len(labels):labels.insert(0,'[outline]')
   for i,l in enumerate(labels):
    f.seek(i)
    yield l, np.array(f.convert('L'))
 else: assert not labels,(p,labels)
def longest(b):
 if b.all():return 0,len(b)
 e=np.diff(np.r_[False,b,b,False].astype(int)); a=np.where(e==1)[0]; z=np.where(e==-1)[0]
 if len(a)==0:return 0,0
 i=np.argmax(z-a)
 return a[i],z[i]-a[i]
def run():
 files=sorted(f for f in root.glob('*[0-9]/figures/*/rois.json') if (f.parents[2]/'data/measurements.csv').exists())
 results=[]; overlaps=[]; cards=[]; views=[]
 for i,f in enumerate(files):
  p=f.parent; paper=f.parents[2].name; view=p.name
  img=np.array(Image.open(p/'source.tif').convert('RGB')); h,w=img.shape[:2]
  blur=cv2.GaussianBlur(img,(3,3),.6)
  e=cv2.morphologyEx(blur,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).max(axis=2)
  dt=cv2.distanceTransform((e<28).astype(np.uint8),cv2.DIST_L2,5)
  mm=[]; x0=w;y0=h;x1=y1=0; count=0; paths=[]
  for label,m in masks(p):
   assert m.shape==(h,w)
   x,y,a,b=cv2.boundingRect(m)
   if label!='[outline]':
    x0=min(x0,x);x1=max(x1,x+a);y0=min(y0,y);y1=max(y1,y+b); count+=1
    for l,k,xx,yy,aa,bb in mm:
     left=max(x,xx);right=min(x+a,xx+aa);top=max(y,yy);bottom=min(y+b,yy+bb)
     if right<=left or bottom<=top:continue
     roi=np.s_[top:bottom,left:right]
     ov=cv2.bitwise_and(m[roi],k[roi]); mass=cv2.countNonZero(ov)
     if mass:
      frac=round(mass/min(cv2.countNonZero(m),cv2.countNonZero(k))*100,3)
      ins=cv2.countNonZero(cv2.erode(ov,np.ones((5,5),np.uint8),borderType=cv2.BORDER_CONSTANT,borderValue=0))
      overlaps.append([i,paper,view,l,label,mass,frac,ins])
    mm.append((label,m,x,y,a,b))
   cs=cv2.findContours(m,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]
   paths.append((label,cs))
   ds=[];maxlen=-1
   for c in cs:
    pt=c[:,0,:]; d=dt[pt[:,1],pt[:,0]];ds.extend(d)
    start,n=longest(d>5)
    dist=np.linalg.norm(np.diff(np.take(pt,range(start,start+n),axis=0,mode='wrap'),axis=0),axis=1).sum()
    if dist>maxlen:
     maxlen=dist; mid=pt[(start+n//2)%len(pt)] if n else pt[d.argmax()]
   if ds:results.append([i,paper,view,label,cv2.countNonZero(m),len(cs),len(ds),round(np.mean(np.array(ds)>5)*100,2),round(max(ds),2),round(maxlen,1),*mid])
  views.append([i,paper,view,count,len(paths)-count,json.loads(f.read_text())['pdf_page']])
  if count==0:x0=y0=0;x1=w;y1=h
  pad=max(20,int(max(x1-x0,y1-y0)*.10)); x0=max(x0-pad,0);y0=max(y0-pad,0);x1=min(x1+pad,w);y1=min(y1+pad,h)
  c=img[y0:y1,x0:x1]; r=min(267/c.shape[1],211/c.shape[0])
  card=cv2.resize(c,None,fx=r,fy=r,interpolation=cv2.INTER_AREA)
  pal=[(252,0,62),(0,157,219),(187,0,223),(13,173,95),(255,99,0)]
  for z,(l,cs) in enumerate(paths):
   lines=[np.round((cc-[x0,y0])*r*16).astype('int32') for cc in cs]
   cv2.polylines(card,lines,True,pal[z%5] if l!='[outline]' else (70,90,163),1,cv2.LINE_AA,4)
  cards.append(Image.fromarray(card))
  if (i+1)%35==0 or i==len(files)-1:
   sheet=Image.new('RGB',(1350,7*232),'#e9eef3'); draw=ImageDraw.Draw(sheet)
   for idx,card in enumerate(cards):
    v=views[-len(cards)+idx]; xx=idx%5*270;yy=idx//5*232
    sheet.paste(card,(xx+(270-card.width)//2,yy+18))
    draw.text((xx+1,yy+1),str(v[0])+' '+v[1].replace('_etal','')[:14]+' '+v[2][:19]+' ('+str(v[3])+')',font=font,fill='#122032')
   sheet.save(out/f'v{i//35}.jpg',quality=94); cards=[]
   print(i,paper,len(results),flush=True)
 for name,header,rows in [('lines','id paper view label native_px contours samples pct_gt5 max_gap longest_run_gt5 center_x center_y',results),('overlap','id paper view first second overlap_px percent_smaller eroded_px',overlaps),('views','id paper view regions outlines pdf_page',views)]:
  with (out/(name+'.csv')).open('w') as f:
   wr=csv.writer(f);wr.writerow(header.split());wr.writerows(rows)
if __name__=='__main__':run()
