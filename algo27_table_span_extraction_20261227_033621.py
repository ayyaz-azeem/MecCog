"""Extract short, source-locked spans for the MecCog evidence audit.

Usage: python algo27_table_span_extraction_20261227_033621.py
Save the original files in .mec-work, with the poster and the Kaji article in
.mec-work/review27. See the method README for source locations. Output text
contains a bibliographic header followed by the quoted source material.
Workbook numbers are read as stored, without reformatting or interpolation.
No data are uploaded. Uses PyMuPDF, openpyxl and the Python standard library.
"""
import hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from openpyxl import load_workbook
import pymupdf
from algo19_quotation_alignment_20261224_132932 import clean

ROOT = Path('.mec-work')
OUT = ROOT/'review27'

def original(path,digest):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Recheck file identity and coordinates: '+path.name)
    return path

def span(wb_path,sheet,row,cols):
    """Resolve sheet identity by name, and preserve the literal numeric tokens."""
    book=load_workbook(wb_path,read_only=True,data_only=True)
    try:
        ws=book[sheet]
        expected=next(ws.iter_rows(min_row=row,max_row=row,values_only=True))
        sheetno=book.sheetnames.index(sheet)+1
        with ZipFile(wb_path) as z, z.open(f'xl/worksheets/sheet{sheetno}.xml') as stream:
            for _,element in ET.iterparse(stream,events=('end',)):
                if not element.tag.endswith('}row'):continue
                if int(element.get('r'))!=row:
                    element.clear()
                    continue
                cells={c.get('r'):c for c in element.findall('{*}c')}
                values=[]
                for col in cols:
                    cell=cells[col+str(row)]
                    v=expected[ord(col)-65]
                    if cell.find('{*}f') is not None or v is None:
                        raise ValueError('Formula or empty cell at '+col+str(row))
                    if isinstance(v,str):
                        values.append(v)
                    elif isinstance(v,bool):
                        values.append(str(v).upper())
                    else:
                        token=cell.findtext('{*}v')
                        if float(token)!=float(v):raise ValueError('Cell disagreement')
                        values.append(token)
                return '\t'.join(values)
        raise KeyError(row)
    finally:
        book.close()

def main():
    OUT.mkdir(exist_ok=True)
    mc=original(ROOT/'h2v6-new-2026-S2.xlsx','3470d8d33ddee6bf12ccdd21e5d23089cd450f1a259542d52cf5710598ad8b21')
    kg=original(ROOT/'krogsaeter-KAUP_A_2576613_SM9712.xlsx','576598ebe177bbb084a62b1abb4c9668fa817b46252774cf1ccfd3ce208bd818')
    for name,gene,row in [('nhe6','SLC9A6',8718),('arf6','ARF6',4854)]:
        s=span(mc,'All_Quantifiable',row,'ABCDEFGHIJKLMNOPQRST')
        if s.split('\t')[1]!=gene or s.split('\t')[6]!='APOE4 / APOE3':
            raise ValueError('Protein or genotype mismatch')
        (OUT/f'{name}.txt').write_text(f'10.1038/s41467-026-80275-4 All_Quantifiable {row}\n'+s,encoding='utf8')
        print(name,s)
    s=span(kg,'E',1242,'ABC')
    if not s.startswith('APOE\t') or 'HsAPOE4:HsAPOE3' not in span(kg,'E',4,'BC'):
        raise ValueError('Protein or genotype mismatch')
    (OUT/'whole.txt').write_text('10.1080/15548627.2025.2576613 Table S1E 1242\n'+s,encoding='utf8')
    print('whole',s)
    p=original(OUT/'wheeler.pdf','1615240622b1416fd135c38994009d15616b10ed372b32b1be2ccab7e0a2e495')
    with pymupdf.open(p) as doc:
        poster=clean(doc[0].get_text('text',sort=True))
    if 'Christina Wheeler' not in poster or 'Protein-associated Chemical Switches' not in poster:
        raise ValueError('Unexpected poster')
    (OUT/'poster.txt').write_text('10.1002/alz.057793 AAIC poster\n'+poster,encoding='utf8')
    with pymupdf.open(OUT/'dzne.pdf') as doc:
        if '10.1016/j.immuni.2024.09.014' not in clean(doc[0].get_text()):
            raise ValueError('Unexpected article')
        text=clean(doc[7].get_text('text',sort=False))
    (OUT/'kaji-p8.txt').write_text('10.1016/j.immuni.2024.09.014 page 8\n'+text,encoding='utf8')

if __name__=='__main__':
    main()
