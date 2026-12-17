// 运行时将此文件置于可解析 @oai/artifact-tool 的目录中，或用配套的复现命令。
import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook,SpreadsheetFile } from '@oai/artifact-tool';
const dir=process.env.FCDI_CACHE;
const inp=JSON.parse(await fs.readFile(path.join(dir,'book.json'),'utf8'));
const wb=Workbook.create({defaultFont:'Helvetica Neue'});
function address(i){return String.fromCharCode(65+i)}
const styleFont=(size=10,bold=false,color='#18232B')=>({name:'Helvetica Neue',size,bold,color});
const widths=(v)=>Array.from(String(v??'')).reduce((n,s)=>n+(/[\u2e80-\u9fff\uf900-\uffff]/.test(s)?2.08:1.02),0);
for (const [q,s] of inp.entries()) {
 const sh=wb.worksheets.add(s.name);
 sh.showGridLines=false;
 const nr=s.rows.length, nc=s.fields.length;
 const tableRange=sh.getRangeByIndexes(4,1,nr+1,nc);
 tableRange.values=[s.fields,...s.rows];
 const table=sh.tables.add(tableRange,true,'Evidence'+String(q+1));
 table.style='TableStyleLight1';table.showFilterButton=true;table.showBandedRows=false;
 const body=sh.getRangeByIndexes(5,1,nr,nc);
 body.format.font=styleFont(10,false,'#18232B');
 body.format.verticalAlignment='center';
 body.format.wrapText=true;
 body.format.rowHeight=25;
 const hdr=sh.getRangeByIndexes(4,1,1,nc);
 hdr.format.fill='#F2F2F2';hdr.format.font=styleFont(10,true,'#20262A');
 hdr.format.horizontalAlignment='center';hdr.format.verticalAlignment='center';
 hdr.format.wrapText=true;hdr.format.rowHeight=31;
 for (let i=0;i<nc;i++){
   const col=sh.getRangeByIndexes(5,i+1,nr,1);
   col.format.columnWidth=s.widths[i];
   if(s.nums.includes(i)) {
      col.format.horizontalAlignment=s.fields[i]==='年份'?'center':'right';
      col.setNumberFormat(s.fields[i]==='年份'?'0':'General');
   }else if(['编号','实验组','图号','旧记录','原文位置','取值方式','正负值','时间','单位','水平单位','卷','期'].includes(s.fields[i])&&s.widths[i]<23)col.format.horizontalAlignment='center';
 }
 for(let r=0;r<nr;r++){
   const lines=Math.max(1,...s.rows[r].map((v,i)=>Math.ceil(widths(v)/(s.widths[i]*.9-1.5))));
   let h=Math.max(lines*15+9,q===0?53:25);
   if(h!==25)sh.getRangeByIndexes(r+5,1,1,nc).format.rowHeight=h;
 }
 const title=sh.getRangeByIndexes(1,1,1,nc);
 title.format.rowHeight=29;title.format.font=styleFont(14,true,'#132832');
 title.format.horizontalAlignment='left';title.format.verticalAlignment='center';
 title.format.borders={bottom:{style:'thin',color:'#B3C3C9'}};
 sh.getRange('B2').values=[[s.title]];
 sh.getRange('B3').values=[[s.name]];
 sh.getRange('B3').format.font=styleFont(10,false,'#525F66');
 sh.getRange('B3').format.rowHeight=20;
 sh.getRange('B4').format.rowHeight=10;
 sh.getRange('A2').values=[['x']];sh.getRange('A5').values=[['x']];
 sh.getRange('A2:A5').format.font=styleFont(10,false,'#D4DADD');
 sh.getRange('A1:A5').format.columnWidth=2.83203125;
 sh.freezePanes.freezeRows(5);sh.freezePanes.freezeColumns(s.freeze);
}
wb.recalculate();
console.log((await wb.inspect({kind:'table',maxChars:450,tableMaxRows:1,tableMaxCols:3})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:4},maxChars:240})).ndjson);
const book=await SpreadsheetFile.exportXlsx(wb);
await book.save(path.join(dir,'work.xlsx'));
for (const [j,s] of inp.entries()){
 const img=await wb.render({sheetName:s.name,range:'A1:'+address(Math.min(s.fields.length,8))+'10',scale:1,format:'png'});
 await fs.writeFile(path.join(dir,'sheet'+j+'.png'),new Uint8Array(await img.arrayBuffer()));
}
console.log('表格及工作表预览已写出');

