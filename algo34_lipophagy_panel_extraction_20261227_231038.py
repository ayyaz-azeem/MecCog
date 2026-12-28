"""Extract the published S7 chart and captions used for the lipophagy check.

python algo34_lipophagy_panel_extraction_20261227_231038.py SUPPLEMENT.pdf ARTICLE.txt OUT
Use the PMC13582944.1 files listed in README.md. For slow connections,
SUPPLEMENT.pdf may instead be a directory containing cached PDF byte ranges.
This utility does not download or publish the source material.
"""
import hashlib
import json
from pathlib import Path
import sys

import pymupdf as pdf

SIZE = 21912366
DOI = '10.1038/s41467-026-76565-6'
# Inclusive ranges in the linearized PDF. The first and last blocks hold
# its indexes. Small segments supply the page tree. The large segments
# contain the S7 graphics, S7 and S8 captions, and color profile.
SEGMENTS = [
    (0,119999), (7221045,7221172), (7225518,7225645),
    (11759437,11759566), (11763902,11764031), (12391888,12392017),
    (12395547,12395676), (15200808,15200937), (15203109,15203238),
    (15889379,15889508), (15892707,15892836), (16445283,16445412),
    (16448329,16448594),
    *((a,min(a+214999,18160751)) for a in range(16448595,18160752,215000)),
    (18160752,18166209), (18166210,18166339), (21514066,21519613),
    (21519614,21822365), (21822366,21912365)
]


def extract(source, article, out):
    out.mkdir(parents=True,exist_ok=True)
    main = article.read_text(encoding='utf-8')
    if DOI not in main:
        raise ValueError('Unexpected main article')
    buf = bytearray(SIZE) if source.is_dir() else source.read_bytes()
    if len(buf) != SIZE:
        raise ValueError('The byte positions apply only to the cited PDF version')
    digest = hashlib.sha256()
    for start,end in SEGMENTS:
        if source.is_dir():
            block = (source / f'lp-{start}-{end}.bin').read_bytes()
            if len(block) != end-start+1:
                raise ValueError(f'Incomplete PDF range at {start}')
            buf[start:end+1] = block
        digest.update(buf[start:end+1])
    meta = dict(article=hashlib.sha256(article.read_bytes()).hexdigest(),
                selected_bytes_sha256=digest.hexdigest(), pymupdf=pdf.VersionBind)
    with pdf.open(stream=bytes(buf),filetype='pdf') as doc:
        if len(doc)!=17 or doc.page_xref(13)!=43 or doc.page_xref(14)!=47:
            raise ValueError('Unexpected page references')
        captions = []
        for page, tag in [(15,'Figure S7.'),(17,'Figure S8.')]:
            s = ' '.join(doc[page-1].get_text().split())
            if not s.startswith(tag):
                raise ValueError(f'Caption absent on page {page}')
            captions.append(s)
        if b'/Im1 Do' not in doc.xref_stream(44):
            raise ValueError('Missing S7 image reference')
        # S7 is one full-page image. Preserve the original chart geometry.
        pix = pdf.Pixmap(doc,45)
        if (pix.width,pix.height)!=(2550,3300):
            raise ValueError('Unexpected image dimensions')
        if pix.n>3:
            pix=pdf.Pixmap(pdf.csRGB,pix)
        pix.save(str(out/'S7.png'))
        meta['chart_pixels_sha256']=hashlib.sha256(pix.samples).hexdigest()
    (out/'paired.txt').write_text('\n\n'.join([main]+captions),encoding='utf8')
    (out/'source_audit.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
    print(meta)


if __name__=='__main__':
    extract(*(Path(s) for s in sys.argv[1:]))
