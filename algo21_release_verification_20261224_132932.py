"""Verify a rebuild against local workbooks and article texts. Never sends data.

python algo21_release_verification_20261224_132932.py updates.json METHOD_COMMIT output_directory
A paper key is a PMC number or a path relative to the manifest directory.
The audit contains IDs, hashes and excerpt offsets, without contact fields.
Use openpyxl 3.1.5 in read-only mode. Run the official validator separately.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

from openpyxl import load_workbook
from algo19_quotation_alignment_20261224_132932 import check, load

def require(test, message):
    if not test:
        raise ValueError(message)

def verify(manifest, pin, out):
    base = manifest.parent
    plan = json.loads(manifest.read_text(encoding='utf-8-sig'))
    results = {}
    papers = set()

    @lru_cache(maxsize=8)
    def article(key):
        f = base / key if isinstance(key, str) else base / 'screen24' / f'PMC{key}.1.txt'
        if not f.exists() and isinstance(key, int):
            f = f.with_name(f'PMC{key}.html')
        return load(f)

    for h, spec in plan.items():
        path = out / spec['target']
        original = load_workbook(spec['source'], read_only=True)
        saved = load_workbook(path, read_only=True)
        require(original.sheetnames == saved.sheetnames, 'Worksheet names')
        old = [list(r[:19]) for r in original['Submission'].values]
        actual = [list(r[:19]) for r in saved['Submission'].values]
        require(old[:2] == actual[:2], 'Header or hypothesis mismatch')
        for i in range(1,8):
            expected = original['Method'][f'B{i}'].value
            if i == 5:
                expected = pin
            if i == 7:
                expected += '\n' + spec['model']
            require(expected == saved['Method'][f'B{i}'].value, f'Method B{i}')
        for name in ('Submission', 'Method'):
            require(not any(c.data_type == 'e' for r in saved[name] for c in r), name+' cell error')

        groups, references, matches = {}, {}, {}
        for r in old[2:]:
            k = r[4]
            if not k:
                continue
            if k in spec['quotes']:
                references[k], r[6] = spec['quotes'][k]
            if k in spec.get('locations', {}):
                r[10] = spec['locations'][k]
            for col, (before, after) in spec.get('corrections', {}).get(k, {}).items():
                require('.' in k and len(col)==1 and col in 'FHJLMNOPQRS', 'Invalid change')
                i = ord(col)-65
                require(r[i]==before and after not in (None,''), 'Original value '+k+' '+col)
                r[i] = after
            groups.setdefault(k.split('.')[0], []).append(r)
        require(set(spec.get('corrections', {})) <= {r[4] for r in old[2:]}, 'Unknown correction')
        for group, extra in spec.get('append', {}).items():
            block = groups[group]
            require(block[0][1].lower()==extra['doi'].lower(), 'Paper mismatch '+group)
            for f in extra['findings']:
                require(len(f)==14 and all(x not in (None,'') for x in f), group)
                item = f'{group}.F{len(block)}'
                block.append([None]*4+[item]+f)
                if f[1] != 'N/A':
                    references[item] = extra['key']
        for p in spec['papers']:
            k = p['id']
            require(k not in groups, k)
            groups[k] = [[None,p['doi'],p['source'],p['pmid'],k]+[None]*14]
            for i, f in enumerate(p['findings'], 1):
                item = f'{k}.F{i}'
                groups[k].append([None]*4+[item]+f)
                if f[1] != 'N/A':
                    references[item] = p['key']
        require(set(groups)==set(spec['order']) and len(groups)==len(spec['order']), 'Order')
        idx, count = 2, 0
        for n,k in enumerate(spec['order'],1):
            head = groups[k][0]
            papers.add(head[1].lower())
            for j, r in enumerate(groups[k]):
                old_id = r[4]
                r[4] = f'P{n}' + (f'.F{j}' if j else '')
                require(r == actual[idx], f'H{h} row {idx+1}')
                idx += 1
                if j and r[6] not in (None, 'N/A', ''):
                    count += 1
                if old_id in references:
                    text = article(references[old_id])
                    require(head[1].lower() in text.lower() or
                            (str(head[3]).isdigit() and str(head[3]) in text), 'Source ID '+old_id)
                    matches[r[4]] = dict(source=references[old_id], **check(text,r[6]))
        require(len(matches)==len(references) and idx==len(actual),'Row count')
        results[h] = dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                          papers=len(groups), findings=idx-2-len(groups), quotes=count,
                          changed_quotes=len(matches), matches=matches)
        print(h, {k:v for k,v in results[h].items() if k not in ('matches','sha256')})
        original.close()
        saved.close()
    report = dict(method=pin, distinct_dois=len(papers), workbooks=results)
    (base/f'audit-{pin}.json').write_text(json.dumps(report,indent=2), encoding='utf-8')
    print('Distinct DOIs', len(papers))

if __name__=='__main__':
    verify(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
