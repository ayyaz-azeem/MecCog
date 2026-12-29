"""Re-read endothelial Figure 5F across both public resolutions.

Arguments: original PMC12447338.1.pdf, gr5.jpg, output.json.
Only ratios can be derived from this panel. No conversion to pH is possible.
"""
import hashlib
import io
import json
from pathlib import Path
import sys
from statistics import mean

import fitz
import numpy as np
import PIL
from PIL import Image

HASHES = ['b66ff12df1f761810d8cf42a972613cb554ae1d1083a9ba0766d005cf0e29d3f',
          '0f72ffcca900f67d734a10b6b733e8bba001a284de7b411ac8d4464a827c59f5']
# Manually located x positions. Ticks range from 4 at the top to zero.
# Windows exclude the legend above the graph and the zero line below it.
SETS = {'pdf': ([1304,1392,1540,1629],27,1080,1439,1227,1239,992,1444),
        'jpeg': ([563,600,661,699],11,465,613,531,536,425,615)}


def runs(rows):
    return [a for a in np.split(rows, np.where(np.diff(rows)>1)[0]+1) if len(a)]


def measure(img, kind, weighted):
    centers,radius,top,stop,left,right,high,low = SETS[kind]
    # Max RGB ignores the orange fill. The baseline uses fixed black pixels.
    grey = np.asarray(img.convert('RGB')).max(axis=2)
    ink = 1-grey/255 if weighted else (grey < 95).astype(float)
    def locate(signal, start, end):
        spans = runs(np.where(signal[start:end] >= (0.3 if weighted else 0.65))[0]+start)
        return [float(np.average(rows,weights=signal[rows])) if weighted
                else float((rows[0]+rows[-1])/2) for rows in spans]

    ticks = locate(ink[:,left:right].mean(axis=1),high,low)
    if len(ticks) != 5:
        raise ValueError(('tick count',kind,weighted,ticks))
    slope,intercept = np.polyfit(ticks,[4,3,2,1,0],1)
    # Distinct footprints: full width for quartiles and median, shorter
    # horizontal caps for whiskers. Skip stems, box borders and the axis.
    boxes = []
    for x in centers:
        dx = abs(np.arange(ink.shape[1])-x)/radius
        shoulder = ink[:,(dx>=.23)&(dx<=.43)].mean(axis=1)
        midbox = ink[:,(dx>=.24)&(dx<=.76)].mean(axis=1)
        outside = ink[:,(dx>=.60)&(dx<=.77)].mean(axis=1)
        # A whisker can span more than 30% of the inner channels. Require
        # ink near both shoulders of the box when integrating gray levels.
        quartiles = locate(np.minimum(midbox,outside) if weighted else midbox,top,stop)
        caps = locate(shoulder-outside,top,stop)
        if len(quartiles)!=3:
            raise ValueError((kind,weighted,'check quartiles',x,quartiles))
        upper = [u for u in caps if u<quartiles[0]-radius*.25]
        # A stroke on the zero line cannot be separated reliably from ticks.
        lower = [u for u in caps if quartiles[-1]+radius*.25<u<ticks[-1]-.11*radius]
        y = [upper[0] if len(upper)==1 else None, *quartiles,
             lower[0] if len(lower)==1 else None]
        boxes.append(dict(pixel=y, ratio=[None if p is None else float(slope*p+intercept) for p in y]))
    return dict(ticks=ticks, slope=float(slope), boxes=boxes)


def compare(result):
    a,b = (result[k]['boxes'] for k in ('pdf','jpeg'))
    def error(indices):
        diff = [abs(x['ratio'][i]-y['ratio'][i]) for x,y in zip(a,b) for i in indices
                if x['ratio'][i] is not None and y['ratio'][i] is not None]
        return dict(n=len(diff), mae=mean(diff) if diff else None)
    return dict(q1_q2_q3=error([1,2,3]),caps=error([0,4]))


def main(pdf, jpg, dest):
    if [hashlib.sha256(p.read_bytes()).hexdigest() for p in (pdf,jpg)] != HASHES:
        raise ValueError('Use the original PMC files')
    with fitz.open(pdf) as doc:
        if doc[9].get_images()[0][0] != 221:
            raise ValueError('Unexpected figure')
        data = doc.extract_image(221)['image']
    images = {'pdf':Image.open(io.BytesIO(data)), 'jpeg':Image.open(jpg)}
    results = {}
    for k in ['binary','weighted']:
        pair = {name:measure(im,name,k=='weighted') for name,im in images.items()}
        results[k] = dict(**pair,agreement=compare(pair))
        print(k,compare(pair))
        for name,row in pair.items():
            print(name, [[round(z,3) if z is not None else None for z in b['ratio']] for b in row['boxes']])
    sensitivity = []
    for i in (0,2):
        changes = []
        for key in results:
            for fmt in images:
                row = results[key][fmt]
                delta = abs(row['slope'])
                a,b = [box['ratio'][2] for box in row['boxes'][i:i+2]]
                changes.extend([100*((b-delta)/(a+delta)-1),100*((b+delta)/(a-delta)-1)])
        sensitivity.append([min(changes),max(changes)])
    print('Median change in percent, +/-1 pixel per median, fixed axes', sensitivity)
    output = dict(sha256=HASHES, version=[sys.version.split()[0],fitz.VersionBind,
                  PIL.__version__,np.__version__], order=['P95','Q3','median','Q1','P05'],
                  results=results,median_change_percent_sensitivity=sensitivity)
    dest.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n',encoding='utf8')


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
