/* All document processing stays in the browser. Libraries load only on demand. */
(()=>{'use strict';
const MB=1024*1024, scripts=new Map();
function load(src){if(!scripts.has(src))scripts.set(src,new Promise((resolve,reject)=>{const s=document.createElement('script');s.src=src;s.onload=resolve;s.onerror=()=>{scripts.delete(src);s.remove();reject(Error('İşlem motoru yüklenemedi. Bağlantınızı kontrol edip tekrar deneyin.'));};document.head.append(s);}));return scripts.get(src);}
function validate(file,max,type){if(!file)throw Error('Önce bir dosya seçin.');if(!file.size)throw Error('Dosya boş.');if(file.size>max*MB)throw Error(`Dosya ${max} MB sınırını aşıyor.`);if(type==='pdf'&&!(/\.pdf$/i.test(file.name)||file.type==='application/pdf'))throw Error('PDF dosyası seçin.');if(type==='image'&&!/^image\//.test(file.type))throw Error('Desteklenen bir görsel seçin.');}
const size=n=>n<MB?(n/1024).toFixed(1)+' KB':(n/MB).toFixed(2)+' MB';
function textNode(tag,text){const e=document.createElement(tag);e.textContent=text;return e;}
function csvCell(s){s=String(s);if(/^[\s]*[=+@-]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"';}
document.querySelectorAll('[data-tool]').forEach(form=>{
 const kind=form.dataset.tool,status=form.querySelector('[data-status]'),result=form.querySelector('[data-result]');
 let files=[],url=null,worker=null;
 const field=n=>form.elements.namedItem(n);
 function say(message,error=false){status.textContent=message;status.dataset.error=String(error);}
 function clearResult(){if(url)URL.revokeObjectURL(url);url=null;result.replaceChildren();}
 function output(blob,name,info){clearResult();url=URL.createObjectURL(blob);if(info)result.append(textNode('p',info));const a=document.createElement('a');a.href=url;a.download=name;a.className='tool-download';a.textContent=`İndir: ${name} (${size(blob.size)})`;result.append(a);}
 window.addEventListener('pagehide',()=>{if(url)URL.revokeObjectURL(url);worker?.terminate();});
 const quality=field('quality');quality?.addEventListener('input',()=>{form.querySelector('[data-quality]').value=quality.value+'%';});
 field('file')?.addEventListener('change',()=>{clearResult();say('');if(kind==='gorselden-metne-ocr')field('text').value='';});
 if(kind==='kelime-karakter-sayici'){
  function count(){const t=field('text').value,trim=t.trim();const segmenter=Intl.Segmenter?new Intl.Segmenter('tr',{granularity:'grapheme'}):null;const chars=s=>segmenter?[...segmenter.segment(s)].length:[...s].length;const values=[['Kelime',trim?trim.split(/\s+/u).length:0],['Karakter',chars(t)],['Boşluksuz',chars(t.replace(/\s/gu,''))],['Cümle',trim?(trim.match(/[^.!?]+(?:[.!?]+|$)/gu)||[]).filter(x=>x.trim()).length:0],['Paragraf',trim?trim.split(/\n\s*\n/u).filter(x=>x.trim()).length:0],['Okuma süresi',trim?Math.max(1,Math.ceil(trim.split(/\s+/u).length/220))+' dk':'0 dk']];const box=form.querySelector('[data-counter]');box.replaceChildren(...values.map(([label,value])=>{const e=document.createElement('div');e.append(textNode('strong',value),textNode('span',label));return e;}));}
  field('text').addEventListener('input',count);form.addEventListener('reset',()=>setTimeout(count));count();
 }
 if(kind==='pdf-birlestirici'){
  const list=form.querySelector('[data-files]');
  function render(){list.replaceChildren(...files.map((f,i)=>{const li=document.createElement('li');li.append(textNode('span',`${f.name} (${size(f.size)}) `));[['Yukarı',-1],['Aşağı',1],['Sil',0]].forEach(([label,delta])=>{const b=textNode('button',label);b.type='button';b.setAttribute('aria-label',`${f.name}: ${label}`);b.disabled=delta!==0&&(i+delta<0||i+delta>=files.length);b.onclick=()=>{if(delta)[files[i],files[i+delta]]=[files[i+delta],files[i]];else files.splice(i,1);clearResult();render();};li.append(b);});return li;}));}
  field('file').required=false;field('file').addEventListener('change',()=>{try{const added=[...field('file').files];added.forEach(f=>validate(f,100,'pdf'));if([...files,...added].reduce((n,f)=>n+f.size,0)>100*MB)throw Error('Toplam boyut 100 MB sınırını aşıyor.');files.push(...added);render();say(`${files.length} PDF listede.`);}catch(e){say(e.message,true);}finally{field('file').value='';}});
  form.querySelector('[data-clear]').onclick=()=>{files=[];render();clearResult();say('Liste temizlendi.');};
 }
 form.querySelector('[data-copy]')?.addEventListener('click',async()=>{try{if(!field('text').value.trim())throw Error('Kopyalanacak metin yok.');await navigator.clipboard.writeText(field('text').value);say('Metin kopyalandı.');}catch(e){say('Kopyalanamadı. Metni seçip elle kopyalayabilirsiniz.',true);}});
 form.querySelector('[data-save]')?.addEventListener('click',()=>{if(!field('text').value.trim()){say('İndirilecek metin yok.',true);return;}output(new Blob([field('text').value],{type:'text/plain;charset=utf-8'}),'acartechs-ocr.txt');});
 form.addEventListener('submit',async event=>{
  event.preventDefault();if(kind==='kelime-karakter-sayici')return;
  const controls=[...form.querySelectorAll('button,input,select')];const disabled=controls.map(c=>c.disabled);
  controls.forEach(c=>c.disabled=true);form.setAttribute('aria-busy','true');clearResult();say('İşleniyor…');
  try{
   if(kind==='pdf-birlestirici'){
    if(files.length<2)throw Error('Birleştirmek için en az iki PDF ekleyin.');
    await load('https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js');const merged=await PDFLib.PDFDocument.create();
    for(let i=0;i<files.length;i++){say(`${i+1}/${files.length} PDF işleniyor…`);const p=await PDFLib.PDFDocument.load(await files[i].arrayBuffer());const pages=await merged.copyPages(p,p.getPageIndices());pages.forEach(p=>merged.addPage(p));}
    output(new Blob([await merged.save()],{type:'application/pdf'}),'acartechs-birlestirilmis.pdf',`${merged.getPageCount()} sayfa birleştirildi.`);say('PDF hazır. İndirme bağlantısını kullanabilirsiniz.');
   }else if(kind==='format-donusturucu'||kind==='gorsel-sikistirici'){
    const file=field('file').files[0];validate(file,25,'image');const bitmap=await createImageBitmap(file);
    try{if(bitmap.width*bitmap.height>40000000)throw Error('Görsel 40 milyon piksel sınırını aşıyor.');const max=Number(field('width').value);if(!Number.isFinite(max)||max<64||max>12000)throw Error('En büyük kenar 64–12000 arasında olmalı.');const scale=Math.min(1,max/Math.max(bitmap.width,bitmap.height));const canvas=document.createElement('canvas');canvas.width=Math.max(1,Math.round(bitmap.width*scale));canvas.height=Math.max(1,Math.round(bitmap.height*scale));const ctx=canvas.getContext('2d');const type=field('format').value;if(type==='image/jpeg'){ctx.fillStyle='#fff';ctx.fillRect(0,0,canvas.width,canvas.height);}ctx.drawImage(bitmap,0,0,canvas.width,canvas.height);const blob=await new Promise(resolve=>canvas.toBlob(resolve,type,Number(quality.value)/100));if(!blob||blob.type!==type)throw Error('Bu tarayıcı seçilen çıktı formatını desteklemiyor. PNG deneyin.');output(blob,'acartechs-gorsel.'+{'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[type],`${canvas.width} × ${canvas.height} piksel. Orijinal: ${size(file.size)}. ${blob.size<file.size?Math.round((1-blob.size/file.size)*100)+'% daha küçük.':'Çıktı orijinalden küçük değil; farklı format veya boyut deneyin.'}`);say('Görsel hazır.');}finally{bitmap.close();}
   }else if(kind==='pdf-word-excel-donusturucu'){
    const file=field('file').files[0];validate(file,25,'pdf');
    await load('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js');pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
    const doc=await pdfjsLib.getDocument({data:await file.arrayBuffer(),isEvalSupported:false}).promise;
    try{if(doc.numPages>300)throw Error('En fazla 300 sayfa işlenebilir.');const pages=[];for(let i=1;i<=doc.numPages;i++){say(`${i}/${doc.numPages} sayfa okunuyor…`);const page=await doc.getPage(i);const data=await page.getTextContent();pages.push(data.items.map(x=>x.str+(x.hasEOL?'\n':' ')).join('').trim());page.cleanup();}if(!pages.some(x=>x.trim()))throw Error('PDF’de metin katmanı bulunamadı. Taranmış sayfaları görsel olarak OCR aracında okuyabilirsiniz.');const format=field('format').value;if(format==='docx'||format==='xlsx'){await load('https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js');await load('/assets/magazine/office-export.js');const blob=await AcartechsOfficeExport.create(pages,format);output(blob,'acartechs-pdf-metin.'+format);}else{const csv=format==='csv';const content=csv?'\uFEFF'+['Sayfa,Metin',...pages.map((p,i)=>`${i+1},${csvCell(p)}`)].join('\r\n'):pages.map((p,i)=>`— Sayfa ${i+1} —\n${p}`).join('\n\n');output(new Blob([content],{type:csv?'text/csv;charset=utf-8':'text/plain;charset=utf-8'}),'acartechs-pdf-metin.'+(csv?'csv':'txt'));}say('Dosya hazır. Metin aktarıldı; PDF sayfa düzeni korunmaz.');}finally{await doc.destroy();}
   }else if(kind==='gorselden-metne-ocr'){
    const file=field('file').files[0];validate(file,15,'image');field('text').value='';
    await load('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js');
    worker=await Tesseract.createWorker('tur+eng',1,{logger:m=>{if(m.status==='recognizing text')say(`Metin okunuyor: %${Math.round(m.progress*100)}`);else say('OCR motoru ve dil dosyaları hazırlanıyor…');}});
    try{const {data}=await worker.recognize(file);field('text').value=data.text.trim();say(field('text').value?'Metin çıkarıldı. Sonucu kontrol edebilirsiniz.':'Okunabilir metin bulunamadı.',!field('text').value);}finally{await worker.terminate();worker=null;}
   }
  }catch(error){let message=error.message||'İşlem tamamlanamadı. Dosyayı ve bağlantınızı kontrol edin.';if(/encrypted|password/i.test(message))message='Şifreli PDF desteklenmiyor. Şifresiz bir kopya seçin.';else if(/invalid pdf|parse pdf|pdf header|no pdf header|bad xref/i.test(message))message='PDF okunamadı. Dosya bozuk olabilir; açılabildiğini kontrol edip tekrar deneyin.';else if(/source image|decode|encoding/i.test(message))message='Görsel okunamadı. PNG, JPEG veya WebP biçiminde başka bir dosya deneyin.';say(message,true);}
  finally{controls.forEach((c,i)=>c.disabled=disabled[i]);form.removeAttribute('aria-busy');}
 });
});})();
