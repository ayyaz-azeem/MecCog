"""Estimate the two wild-type endpoints in Nemergut et al., Supplementary Fig. 6.

Use Python 3.14 and Pillow 11.3.0. Download the original DOCX from
https://pmc-oa-opendata.s3.amazonaws.com/PMC10245438.1/13024_2023_620_MOESM2_ESM.docx
then run python algo20_endpoint_digitization_20261224_132932.py 13024_2023_620_MOESM2_ESM.docx.
This is a figure reading, not an estimate of variance between experiments.
"""
from zipfile import ZipFile
from io import BytesIO
from statistics import median
from PIL import Image
import sys

with ZipFile(sys.argv[1]) as doc:
    image=Image.open(BytesIO(doc.read('word/media/image7.png'))).convert('RGB')
# Calibration from the plotted y ticks at 0, 500, 1000 and 1500.
ticks=[851,615,378,142]
scale=median((ticks[i]-ticks[j])/((j-i)*500) for i in range(4) for j in range(i+1,4))
zero=median(y+500*i*scale for i,y in enumerate(ticks))
def read_column(x,threshold):
    traces=[[],[]]
    for y in range(250,810):
        r,g,b=image.getpixel((x,y))
        if max(r,g,b)-min(r,g,b)<8 and 75<r<threshold:
            traces[0].append(y)
        if r>235 and g>175 and b<threshold-35:
            traces[1].append(y)
    if not all(traces):raise ValueError("Missing trace. Check file dimensions or plot alignment.")
    return [(zero-median(ys))/scale for ys in traces]
def report(label,points):
    e3,e4=map(median,zip(*points))
    print(label,round(e3,1),round(e4,1),round(e4/e3,3))
report("single column", [read_column(1511,175)])
for threshold in (150,175,200):
    report(f"median over 9 end columns, threshold {threshold}",
           [read_column(x,threshold) for x in range(1507,1516)])
