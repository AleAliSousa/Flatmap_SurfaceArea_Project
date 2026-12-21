"""Recompute proposed and baseline fractional areas and compare ImageJ masks in this review.
Run with Python 3, NumPy and Pillow. Use --engine 10 with Pillow 10.3 and --engine 13
with Pillow 13 for the closest match to the original per-study rasterizers.
"""
from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np
import csv, sys, json, io, zipfile, math, argparse
folder=Path(__file__).resolve().parents[1]
def coverage(r,w,h,s):
    canvas=Image.new('L',(w*s,h*s),0)
    draw=ImageDraw.Draw(canvas)
    for name,fill in [('polygons',255),('exclude_polygons',0)]:
        for points in r.get(name,[]):
            draw.polygon([(round((x+.5)*s),round((y+.5)*s)) for x,y in points],fill=fill)
    return np.asarray(canvas,dtype=np.float32).reshape(h,s,w,s).mean(axis=(1,3))/255
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine',type=int,choices=[10,13])
    args=parser.parse_args()
    with (folder/'changes.csv').open(encoding='utf-8') as f:
        rows={(r['paper'],r['map_id'],r['label']):r for r in csv.DictReader(f)}
    verified=0
    for p in sorted((folder/'imagej').glob('*/*')):
        j=json.loads((p/'rois.json').read_text())
        s=j['supersample']
        engine=13 if s==3 or j['paper']=='Catania_Remple_2002' else 10
        if args.engine and engine!=args.engine:continue
        w,h=Image.open(p/'source.tif').size
        pitch=j['scale_length_mm']/math.dist(*j['scale_endpoints_px'])
        clip=None
        if (p/'tissue.png').exists():clip=np.asarray(Image.open(p/'tissue.png'))>0
        elif j.get('outline'):clip=coverage(j['outline'],w,h,s)
        with zipfile.ZipFile(p/'Masks.tif.zip') as archive:
            stack=Image.open(io.BytesIO(archive.read(archive.namelist()[0])))
        assert len(j['rois'])==len(j['original_rois'])==stack.n_frames
        for k,(new,old) in enumerate(zip(j['rois'],j['original_rois'])):
            assert new['label']==old['label']
            row=rows[(j['paper'],j['map_id'],new['label'])]
            for key,r in [('current',old),('candidate',new)]:
                f=coverage(r,w,h,s)
                if clip is not None:f=np.minimum(f,clip)
                px=float(f.sum()) if s==3 or (p/"tissue.png").exists() else float(f.sum(dtype=np.float64))
                assert abs(float(row[key+'_px2'])-px)<.01,(row['row_id'],key,'Check Pillow version',px)
                assert abs(float(row[key+'_mm2'])-px*pitch*pitch)<.0001
                assert np.count_nonzero(f>=.5)==int(row[('original' if key=='current' else key)+'_mask_px'])
            stack.seek(k)
            assert np.array_equal(f>=.5,np.asarray(stack.convert('L'))>0),row['row_id']
            verified+=1
    assert verified==sum(args.engine is None or (13 if int(r['supersample'])==3 or r['paper']=='Catania_Remple_2002' else 10)==args.engine for r in rows.values())
    print(verified,'regions verified')
if __name__=='__main__':main()
