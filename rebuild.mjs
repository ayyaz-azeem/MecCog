// node rebuild.mjs updates.json METHOD_COMMIT output_directory
// Input is keyed by hypothesis number. Column E contains the original IDs.
// Full article text and unpublished workbooks are deliberately kept local.
import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';

const [manifest, pin, out] = process.argv.slice(2);
if (!out || !/^[a-f0-9]{40}$/.test(pin)) throw Error('Provide a manifest, method commit and output directory');
const revisions = JSON.parse(await fs.readFile(manifest, 'utf8'));
const audit = path.join(path.dirname(manifest), 'release-checks', pin);
await fs.mkdir(out, {recursive:true});
await fs.mkdir(audit, {recursive:true});
const open = async name => SpreadsheetFile.importXlsx(await FileBlob.load(name));
for (const [h, plan] of Object.entries(revisions)) {
  const file = path.join(out, path.basename(plan.target));
  if (path.resolve(file) === path.resolve(plan.source)) throw Error('Refusing to replace source');
  const book = await open(plan.source);
  const sheet = book.worksheets.getItem('Submission');
  const method = book.worksheets.getItem('Method');
  await book.inspect({kind:'sheet,table',maxChars:1000,tableMaxRows:3,tableMaxCols:4});
  const initial = sheet.getUsedRange().values.slice(2).filter(r => r[4]);
  const groups = new Map(), byId = new Map();
  for (const values of initial) {
    const row = values.slice(0,19);
    const id = row[4], group = id.split('.')[0];
    if (byId.has(id)) throw Error('Duplicate ID '+id);
    byId.set(id, row);
    if (id===group) groups.set(id, []);
    groups.get(group).push(row);
  }
  for (const [id, [,quote]] of Object.entries(plan.quotes)) {
    if (!id.includes('.') || !quote.trim()) throw Error(id);
    byId.get(id)[6] = quote;
  }
  for (const [id,loc] of Object.entries(plan.locations||{})) byId.get(id)[10] = loc;
  // Apply only documented corrections to previously reviewed finding fields.
  for (const [id,fields] of Object.entries(plan.corrections||{})) {
    const row=byId.get(id);
    if (!row || !id.includes('.')) throw Error('Unknown finding '+id);
    for (const [col,[before,after]] of Object.entries(fields)) {
      const i=col.charCodeAt(0)-65;
      if (!/^[FHJL-S]$/.test(col) || row[i]!==before || after==null || after==='')
        throw Error('Check original value '+id+' '+col);
      row[i]=after;
    }
  }
  // Additional panels from an existing article follow its original findings.
  for (const [id, extra] of Object.entries(plan.append||{})) {
    const block = groups.get(id);
    if (!block || block[0][1].toLowerCase()!==extra.doi.toLowerCase()) throw Error('Paper mismatch '+id);
    for (const f of extra.findings) {
      if (f.length!==14 || f.some(x=>x==null || x==='')) throw Error('Incomplete panel '+id);
      block.push([null,null,null,null,id+'.F'+block.length,...f]);
    }
  }
  for (const p of plan.papers) {
    if (groups.has(p.id) || !p.findings.length) throw Error(p.id);
    const rows = [[null,p.doi,p.source,p.pmid,p.id,...Array(14).fill(null)]];
    for (const f of p.findings) {
      if (f.length!==14 || f.some(x=>x==null || x==='')) throw Error('Incomplete finding '+p.id);
      rows.push([null,null,null,null,p.id+'.F'+rows.length,...f]);
    }
    groups.set(p.id, rows);
  }
  if (groups.size!==plan.order.length || new Set(plan.order).size!==groups.size) throw Error('Check paper order');
  const data = [], doi = new Set();
  let sample = 4;
  for (const [i,key] of plan.order.entries()) {
    const block = groups.get(key);
    const paper = block[0][1].toLowerCase();
    if (doi.has(paper)) throw Error('Repeated DOI '+paper);
    doi.add(paper);
    if (key===plan.papers[0]?.id) sample = 4+data.length;
    for (const [j,r] of block.entries()) {
      r[4] = 'P'+(i+1)+(j?'.F'+j:'');
      data.push(r);
    }
  }
  const end = data.length+2;
  for (const [i,row] of data.entries()) {
    const n = i+3;
    const range = sheet.getRange('A'+n+':S'+n);
    if (n>4) range.copyFrom(sheet.getRange(row[5]?'A4:S4':'A3:S3'),'all');
    range.format.rowHeight = row[5]?186:24;
    range.format.verticalAlignment = 'top';
    if (row[5]) range.format.wrapText = true;
  }
  sheet.getRange('A3:S'+end).values = data;
  method.getRange('B5').values = [[pin]];
  const models = method.getRange('B7');
  models.values = [[models.values[0][0]+'\n'+plan.model]];
  models.format.wrapText = true;
  method.getRange('A7:C7').format.rowHeight = 314;
  book.recalculate();
  await (await SpreadsheetFile.exportXlsx(book)).save(file);
  const saved = await open(file);
  const rows = saved.worksheets.getItem('Submission').getRange('A3:S'+end).values;
  if (JSON.stringify(rows)!==JSON.stringify(data)) throw Error('Row mismatch '+h);
  const info = await saved.inspect({kind:'table',range:'Submission!E3:S'+end,include:'values,formulas',tableMaxRows:data.length,tableMaxCols:15,maxChars:220000});
  await fs.writeFile(path.join(audit,plan.target+'.ndjson'),info.ndjson);
  for (const [sheetName,range] of [['Submission','F'+sample+':K'+(sample+1)],['Method','A7:C7']]) {
    const image = await saved.render({sheetName,range,scale:0.62,format:'png'});
    await fs.writeFile(path.join(audit,plan.target+'-'+sheetName+'.png'),new Uint8Array(await image.arrayBuffer()));
  }
  console.log('Verified',file,doi.size,'papers',data.length-doi.size,'findings');
}
