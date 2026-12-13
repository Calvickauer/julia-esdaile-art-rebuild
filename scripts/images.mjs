import sharp from 'sharp';
import fs from 'node:fs'; import path from 'node:path';
const root='/workspace/julia-esdaile-art';
const products=JSON.parse(fs.readFileSync(root+'/src/data/products.json','utf8'));
const outDir=root+'/public/img'; fs.mkdirSync(outDir,{recursive:true});
const W=[400,800,1200,1600];
const files=[...new Set(products.flatMap(p=>p.images.map(i=>i.src)))];
const meta={};
sharp.concurrency(2);
async function one(src){
  const base=path.basename(src); const name=path.parse(base).name; const f=root+'/content-src/images-orig/'+base;
  if(!fs.existsSync(f)||fs.statSync(f).size<1000){meta[name]={missing:true};return;}
  const img=sharp(f).rotate(); const m=await img.metadata();
  let w0=m.width,h0=m.height; if(m.orientation>=5){[w0,h0]=[h0,w0];}
  const widths=W.filter(w=>w<=w0); if(!widths.length) widths.push(w0);
  for(const w of widths){
    const a=outDir+'/'+name+'-'+w+'.avif', b=outDir+'/'+name+'-'+w+'.webp';
    if(!fs.existsSync(b)) await sharp(f).rotate().resize({width:w}).webp({quality:72}).toFile(b);
    if(!fs.existsSync(a)) await sharp(f).rotate().resize({width:w}).avif({quality:50,effort:2}).toFile(a);
  }
  meta[name]={w:w0,h:h0,widths,origBytes:fs.statSync(f).size};
}
const q=[...files]; await Promise.all(Array.from({length:4},async()=>{while(q.length){const s=q.shift(); try{await one(s)}catch(e){meta[path.parse(path.basename(s)).name]={error:String(e)}}}}));
fs.writeFileSync(root+'/src/data/images.json',JSON.stringify(meta));
console.log('IMGDONE',Object.keys(meta).length,Object.values(meta).filter(m=>m.missing||m.error).length);
