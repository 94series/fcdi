// 使用 docx-js 排版，参考文献按源稿出现顺序编号。
const fs=require("fs"),path=require("path");
const {Document,Paragraph,TextRun,ImageRun,Header,AlignmentType:A,TabStopType,PageNumber,BorderStyle:B,Table,TableRow,TableCell,WidthType:W,TableLayoutType:TL,VerticalAlign,PageOrientation,HeadingLevel,LineRuleType:L,Packer,Bookmark,InternalHyperlink,ExternalHyperlink}=require('docx');
const dir=process.env.FCDI_CACHE;
const src=JSON.parse(fs.readFileSync(path.join(dir,'draft.json'),'utf8'));
const T='Times New Roman',song='宋体',hei='黑体';
const F=(east=song)=>({ascii:T,hAnsi:T,eastAsia:east,cs:T});
const K='000000',size=24,margin=1701,textW=8504;
const no={style:B.NONE,size:0,color:'FFFFFF'},rule=(pt)=>({style:B.SINGLE,size:pt,color:'000000',space:0});
const supermap={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'−','⁺':'+'};
const submap={'ₐ':'a','₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','₆':'6','₇':'7','₈':'8','₉':'9'};
const sp=(b=0,a=0,line=400,exact=true)=>({before:b,after:a,line,lineRule:exact?L.EXACT:L.AUTO});
const text=(s,z=24,e=song,b=false,o={})=>new TextRun({text:s,font:F(e),size:z,color:K,bold:b,...o});
// 递归读入单个数学原子或花括号组，保留外层正体及上下标。
function mathRuns(source,z,e,b){
 const out=[];
 let i=0;
 const symbols={Delta:'Δ',tau:'τ',nu:'ν',cdot:'·',alpha:'α'};
 function atom(roman=false,level=''){
  while(source[i]===' ')i++;
  let c=source[i++];
  if(!c)throw Error(source);
  if(c==='{'){
   while(source[i]!=='}')atom(roman,level);
   i++;return;
  }
  if(c==='_'||c==='^'){
   if(level)return atom(true,level+(c==='_'?'d':'u'));
   return atom(roman,c==='_'?'d':'u');
  }
  if(c==='\\'){
   const cmd=source.slice(i).match(/^[a-zA-Z]+/)[0];
   i+=cmd.length;
   if(cmd==='mathrm')return atom(true,level);
   c=symbols[cmd];
   if(!c)throw Error(source);
  }
  if(c==='-')c='−';
  if(level.length>1){
   const map=level.endsWith('d')?submap:supermap;
   c=Object.keys(map).find(k=>map[k]===c)||c;
  }
  out.push(text(c,z,e,b,{italics:!roman&&/[A-Za-zντ]/.test(c),subScript:level.startsWith('d'),superScript:level.startsWith('u')}));
 }
 while(i<source.length){
  if(source[i]===' '){out.push(text(' ',z,e,b));i++;}
  else atom();
 }
 return out;
}
function parts(s,z=24,e=song,b=false,links=true){
 const chunks=s.split(/(\*\*[^*]+\*\*|\x60[^\x60]+\x60|\$[^$]+\$)/g);
 return chunks.flatMap((q,i)=>{
  if(!(i%2))return plainRuns(q,z,e,b,links);
  if(q.startsWith('$'))return mathRuns(q.slice(1,-1),z,e,b);
  if(q.startsWith('**'))return parts(q.slice(2,-2),z,e,true,links);
  return plainRuns(q.slice(1,-1),z,e,b,links);
 });
}
function plainRuns(s,z=24,e=song,b=false,links=true){
 const buf=[];
 if(!s)return [];
 if(links)s=s.replace(/(\d) (?=(?:mg|g|mL|μS|μm|kWh|mmol|F|mV|cm|m²|V|℃|A|h|d|min)(?:\b|\/|·|²|³|⁻|℃))/g,'$1\u00a0').replace(/mg N\/L/g,'mg\u00a0N/L').replace(/kg N/g,'kg\u00a0N');
 // 英文与数值采用西文字体，化学式通过 Word 上、下标属性实现。
 for(const q of s.split(/(⟦[^⟧]+⟧|\[待补[^\]]+\]|\[[0-9,\-]+\]|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+|[ₐ₀₁₂₃₄₅₆₇₈₉]+)/g).filter(Boolean)){
  if(q.startsWith('[待补'))buf.push(text(q,z,e,b,{shading:{fill:'FFF4DC'}}));
  else if(q.startsWith('⟦')){
   const [base,sub]=q.slice(1,-1).split(';');
   buf.push(text(base,z,e,b,{italics:base!=='SEC'}));
   if(sub)buf.push(text(sub,z,e,b,{subScript:true,italics:sub==='i'}));
  }else if(links&&/^\[\d+(?:,\d+)*\]$/.test(q)){
   const ids=q.match(/\d+/g);
   ids.forEach((n,i)=>{
    const part=(i===0?'[':',')+n+(i+1===ids.length?']':'');
    buf.push(new InternalHyperlink({anchor:'Ref'+n,children:[text(part,z,e,false,{superScript:true,underline:{type:"none"}})]}));
   });
  }else if(supermap[q[0]])buf.push(text([...q].map(k=>supermap[k]).join(''),z,e,b,{superScript:true}));
  else if(submap[q[0]])buf.push(text([...q].map(k=>submap[k]).join(''),z,e,b,{subScript:true}));
  else buf.push(text(q,z,e,b));
 }
 return buf;
}
const para=(children,opts={})=>new Paragraph({children,...opts});
const pstyle=(id,name,z,e,b,props={})=>({id,name,basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:F(e),size:z,bold:b,color:K},paragraph:props});
const plain={spacing:sp(),alignment:A.JUSTIFIED,widowControl:true};
const head=(j)=>({keepNext:true,keepLines:true,outlineLevel:j-1,alignment:j===3?A.LEFT:A.CENTER,spacing:sp(j===1?720:320,j===1?720:320,240,false)});
const heading=(s,j,breakp=false)=>para(parts(s,[0,32,28,24][j],hei,j!==3),{heading:[null,HeadingLevel.HEADING_1,HeadingLevel.HEADING_2,HeadingLevel.HEADING_3][j],...head(j),pageBreakBefore:breakp});
function header(isEven){
 const pg=new TextRun({children:[PageNumber.CURRENT],font:F(),size:21,color:K});
 const content=isEven?[pg,text('\t程思博：'+src.title,21)]:[text('\t中国地质大学硕士学位论文初稿（第1至5章）\t',21),pg];
 return new Header({children:[para(content,{alignment:A.LEFT,spacing:sp(0,0,225),tabStops:[{type:TabStopType.CENTER,position:textW/2},{type:TabStopType.RIGHT,position:textW}],border:{bottom:{...rule(4),space:1}}})]});
}
const style={default:{document:{run:{font:F(),size:24,color:K},paragraph:plain},heading1:{run:{font:F(hei),size:32,bold:true,color:K},paragraph:head(1)},heading2:{run:{font:F(hei),size:28,bold:true,color:K},paragraph:head(2)},heading3:{run:{font:F(hei),size:24,bold:false,color:K},paragraph:head(3)}},
 paragraphStyles:[
 pstyle('MainCN','论文正文',24,song,false,{...plain,indent:{firstLine:480}}),
 pstyle('CUGCaption','图表题名',21,song,false,{alignment:A.CENTER,keepLines:true,spacing:sp(0,0,240,false)}),
 pstyle('CUGNote','图表注',19,song,false,{alignment:A.JUSTIFIED,keepLines:true,spacing:sp(50,90,290)}),
 pstyle('CUGCell','三线表文字',21,song,false,{alignment:A.CENTER,spacing:sp(0,0,294)}),
 pstyle('CUGReference','参考文献条目',24,song,false,{...plain,indent:{left:480,hanging:480},keepLines:true}),
 ]};
let list=[
 para([text('中国地质大学',36,hei,true)],{alignment:A.CENTER,spacing:sp(1700,600,650)}),
 para([text('硕士学位论文初稿',48,hei,true)],{alignment:A.CENTER,spacing:sp(0,240,850)}),
 para([text('第1至5章',28)],{alignment:A.CENTER,spacing:sp(0,1200,520)}),
 para([text(src.title,36,hei,true)],{alignment:A.CENTER,spacing:sp(0,1800,700)}),
 para([text('程思博',32)],{alignment:A.CENTER,spacing:sp(0,260,520)}),
 para([text('2026 年 12 月 17 日',26)],{alignment:A.CENTER,spacing:sp()})
];
function caption(r,fig){
 const s=(fig?'图':'表')+r.n+'　'+r.c;
 const opts={style:'CUGCaption',alignment:A.CENTER,keepLines:true};
 list.push(para(parts(s,21),{...opts,keepNext:true,spacing:sp(fig?60:120,30,240,false)}));
 list.push(para(parts((fig?'Fig. ':'Table ')+r.n+'  '+r.e,21),{...opts,keepNext:!fig||!!r.note,spacing:sp(0,fig&&!r.note?120:55,240,false)}));
}
function note(r){
 if(!r.note)return;
 list.push(para(parts('注　'+r.note,19),{style:'CUGNote',spacing:sp(55,100,290),keepLines:true,indent:{left:380,hanging:380}}));
}
function table(r){
 if(!r.front)caption(r,false);
 const ww=r.widths.map(q=>Math.round(textW*q/100));ww[ww.length-1]+=textW-ww.reduce((a,b)=>a+b);
 const rows=r.rows.map((cells,j)=>new TableRow({cantSplit:true,tableHeader:!j,children:cells.map((val,i)=>{
  let total=r.n==='2.1'&&j===r.rows.length-1;
  let align=(j&&r.n==='2.1'&&i===2)?A.LEFT:A.CENTER;
  if(r.front&&j&&(i===1||i===2&&r.widths[0]===13))align=A.LEFT;
  return new TableCell({width:{size:ww[i],type:W.DXA},verticalAlign:VerticalAlign.CENTER,
   borders:{top:j===0?rule(10):(total?rule(4):no),bottom:j===0?rule(5):(j===r.rows.length-1?rule(10):no),left:no,right:no},
   children:[para(parts(val,r.front?20:21,song,j===0),{style:'CUGCell',alignment:align,keepLines:true,keepNext:!r.front&&(j<r.rows.length-1||!!r.note),widowControl:false,spacing:sp(0,0,r.front?282:300)})]});
 })}));
 list.push(new Table({rows,alignment:A.CENTER,layout:TL.FIXED,columnWidths:ww,width:{size:textW,type:W.DXA},margins:{left:70,right:70,top:r.front?16:52,bottom:r.front?16:52},borders:{top:no,bottom:no,left:no,right:no,insideHorizontal:no,insideVertical:no}}));
 note(r);
}
function picture(r){
 const w=r.w*96/25.4;
 const im=new ImageRun({type:'png',data:fs.readFileSync(r.path),transformation:{width:w,height:w*r.ratio},altText:{name:'图'+r.n,title:r.c,description:r.e}});
 list.push(para([im],{alignment:A.CENTER,keepNext:true,keepLines:true,spacing:sp(120,0,240,false),widowControl:false}));
 caption(r,true);note(r);
}
for(const [i,r] of src.front.entries()){
 if(!i)list.push(para(parts('主要符号与缩略语对照表',32,hei,true),{alignment:A.CENTER,keepNext:true,pageBreakBefore:true,spacing:sp(160,100,460)}));
 list.push(para(parts(r.c,26,hei,true),{alignment:A.CENTER,keepNext:true,pageBreakBefore:i>0,spacing:sp(i?180:0,130,400)}));
 table(r);
}
// 两页目录，第二轮由 LibreOffice 首轮 PDF 书签回填物理页码。
const entries=[...src.body.filter(u=>/^h[123]$/.test(u.t)),{t:'h1',s:'参考文献'}];
const pages=JSON.parse(process.env.FCDI_TOC_PAGES||'[]');
for(const [i,u] of entries.entries()){
 if(i===0||i===35)list.push(para([text(i?'目录（续）':'目录',32,hei,true)],{pageBreakBefore:true,alignment:A.CENTER,spacing:sp(80,120,460)}));
 const level=Number(u.t[1]);
 list.push(para([text(u.s,21,level===1?hei:song,level===1),text('\t'+(pages[i]||'00'),21)],{
   indent:{left:300*(level-1)},spacing:sp(0,0,325),tabStops:[{type:TabStopType.RIGHT,position:textW,leader:'dot'}]}));
}
for(const [i,u] of src.body.entries()){
 if(u.t[0]==='h')list.push(heading(u.s,Number(u.t[1]),u.t==='h1'));
 else if(u.t==='slot'||/^（\d）\[待补填/.test(u.s))list.push(para(parts(u.s,21),{keepLines:true,keepNext:!!src.body[i+1]?.s?.includes('[待补填：'),indent:{left:300,right:200},spacing:sp(120,120,350),shading:{fill:'FFF4DC'},border:{left:{style:B.SINGLE,size:16,color:'CE9135',space:7}}}));
 else if(u.t==='p'){
  let en=u.s.startsWith('（')&&u.s[2]==='）';
  list.push(para(parts(u.s),{style:'MainCN',...plain,indent:en?{left:720,hanging:720}:{firstLine:480},keepNext:!!u.keep,pageBreakBefore:!!u.page}));
 }else if(u.t==='fig')picture(u);
 else if(u.t==='eq'){
  const w=u.w*96/25.4;
  const eq=new ImageRun({type:'png',data:fs.readFileSync(u.path),transformation:{width:w,height:w*u.ratio},altText:{name:'式'+u.n,title:'式'+u.n,description:'式'+u.n}});
  list.push(para([text('\t'),eq,text('\t('+u.n+')')],{alignment:A.LEFT,tabStops:[{type:TabStopType.CENTER,position:textW/2},{type:TabStopType.RIGHT,position:textW}],spacing:sp(90,90,240,false),keepLines:true}));
 }
 else if(u.t==='tab')table(u);
}
list.push(heading('参考文献',1,true));
for (const r of src.books){
 const ref=new Bookmark({id:'Ref'+r.i,children:[text('['+r.i+']',24)]});
 const split=r.b.split(' DOI:');let a=parts(split[0],24,song,false,false);
 if(split[1]){
  const doi=split[1].slice(0,-1);
  a.push(text(' DOI:',24),new ExternalHyperlink({link:'https://doi.org/'+doi,children:[text(doi,24,song,false,{underline:{type:'none'}})]}),text('.',24));
 }
 list.push(para([ref,text('\t',24),...a],{style:'CUGReference',indent:{left:480,hanging:480},tabStops:[{type:TabStopType.LEFT,position:480}],spacing:sp(0,65),alignment:A.LEFT,keepLines:true}));
}
const doc=new Document({creator:'程思博',title:src.title+'（第1至5章初稿）',description:'硕士学位论文初稿（第1至5章）',styles:style,evenAndOddHeaderAndFooters:true,
 sections:[{properties:{titlePage:true,page:{size:{width:11906,height:16838,orientation:PageOrientation.PORTRAIT},margin:{left:margin,right:margin,top:margin,bottom:margin,header:1417,footer:1134,gutter:0},pageNumbers:{start:1}}},headers:{default:header(false),even:header(true)},children:list}]});
Packer.toBuffer(doc).then(buf=>fs.writeFileSync(path.join(dir,'body.docx'),buf));

