"""Download public NIH PMC plain text for requested PubMed identifiers.

Run after algo17_europe_pmc_reranking_20261224_132932.py fetch. Example: python algo18_pmc_full_text_fetch_20261224_132932.py 35969759
This looks for the first archived plaintext version, retaining the version
in the local filename. Confirm results against the published article.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from algo17_europe_pmc_reranking_20261224_132932 import OUT, search, read, trim, get, save, ET
IDS=sys.argv[1:]
assert IDS and all(x.isdigit() for x in IDS)
docs={x['id']:x for f in OUT.glob('search-*.json') for x in read(f)['items']}
docs.update({x['id']:x for x in map(read,OUT.glob('meta-*.json'))})
missing=[x for x in IDS if x not in docs]
for i in range(0,len(missing),15):
    chunk=missing[i:i+15]
    for r in search('SRC:MED AND ('+' OR '.join('EXT_ID:'+k for k in chunk)+')',len(chunk)):
        x=trim(r)
        docs[x['id']]=x
        save(OUT/f"meta-{x['id']}.json",x)
def download(pid):
    if pid not in docs:return pid+' no record'
    doc=docs[pid]
    pmc=doc['pmc']
    if not pmc:return pid+' no PMC'
    key=f'{pmc}.1'
    file=OUT/(key+'.txt')
    if file.exists():return pid+' cached'
    try:
        content=get(f'https://pmc-oa-opendata.s3.amazonaws.com/{key}/{key}.txt')
        txt=content.decode('utf-8')
        if len(txt)<800 or '<Error>' in txt:raise ValueError('invalid text')
        file.write_bytes(content)
        return pid+' '+key+' '+str(len(txt))
    except Exception as e:return pid+' '+key+' '+str(e)
with ThreadPoolExecutor(max_workers=4) as pool:
    for result in pool.map(download,IDS):print(result,flush=True)
