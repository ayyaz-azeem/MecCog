"""Find candidate passages and check curated excerpts against a primary paper.

Use python algo19_quotation_alignment_20261224_132932.py paper.txt "endpoint|receptor" to inspect matching
sentences, or python algo19_quotation_alignment_20261224_132932.py paper.txt --check "verbatim excerpt".
For a journal article use the PMC plain text (see algo18_pmc_full_text_fetch_20261224_132932.py) or saved HTML.
For PDF-only sources save the text of the published PDF as UTF-8. Never infer
a number or significance from a match. Verify panel, direction and condition.
"""
import re, html, sys
from pathlib import Path

def clean(s):
    return " ".join(s.split())

def load(path):
    raw=Path(path).read_text(encoding="utf-8-sig")
    if str(path).endswith('.html'):
        raw=re.sub(r'<(?:style|script)\b[^>]*>.*?</(?:style|script)>',' ',raw,flags=re.S|re.I)
        raw=re.sub(r'</?(?:p|div|section|tr|td|th|li|br|h[1-6]|article|figcaption)\b[^>]*>',' ',raw,flags=re.I)
        raw=html.unescape(re.sub('<[^>]+>','',raw))
    return clean(raw)
def find(text,pattern,before=55,after=90):
    for m in re.finditer(pattern,text,re.I):
        yield m.start(),text[max(0,m.start()-before):m.end()+after]
def check(text,excerpt):
    phrase=clean(excerpt)
    if not phrase or phrase=='N/A':raise ValueError('No quotation')
    if phrase not in text:raise ValueError('Unmatched excerpt: '+phrase)
    return {'offset':text.index(phrase),'occurrences':text.count(phrase)}
if __name__=='__main__':
    source=load(sys.argv[1])
    if sys.argv[2]=='--check':
        for q in sys.argv[3:]:print(check(source,q))
    else:
        for pos,span in find(source,sys.argv[2]):print(pos,span)
