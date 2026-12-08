/* Minimal Office Open XML exports. Input is extracted page text, never HTML. */
(()=>{'use strict';
const declaration='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';
const xml=text=>String(text).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&apos;');
const relationships=items=>declaration+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+items.map(([id,type,target])=>`<Relationship Id="${id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/${type}" Target="${target}"/>`).join('')+'</Relationships>';
function types(items){return declaration+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'+items.map(([part,type])=>`<Override PartName="/${part}" ContentType="application/vnd.openxmlformats-officedocument.${type}+xml"/>`).join('')+'</Types>';}
async function create(pages,format){
 if(!Array.isArray(pages)||!pages.length||!pages.every(p=>typeof p==='string'))throw Error('Dışa aktarılacak sayfa metni bulunamadı.');
 if(!['docx','xlsx'].includes(format))throw Error('Desteklenmeyen Office biçimi.');
 const zip=new JSZip();let mime;
 if(format==='docx'){
  mime='application/vnd.openxmlformats-officedocument.wordprocessingml.document';
  zip.file('[Content_Types].xml',types([['word/document.xml','wordprocessingml.document.main'],['word/styles.xml','wordprocessingml.styles']]));
  zip.file('_rels/.rels',relationships([['rId1','officeDocument','word/document.xml']]));
  zip.file('word/_rels/document.xml.rels',relationships([['rId1','styles','styles.xml']]));
  const paragraphs=pages.map((page,index)=>`<w:p><w:pPr>${index?'<w:pageBreakBefore/>':''}</w:pPr><w:r><w:rPr><w:b/></w:rPr><w:t>Sayfa ${index+1}</w:t></w:r></w:p>`+page.split(/\r?\n/).map(line=>'<w:p><w:r><w:t xml:space="preserve">'+xml(line)+'</w:t></w:r></w:p>').join('')).join('');
  zip.file('word/document.xml',declaration+'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'+paragraphs+'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr></w:body></w:document>');
  zip.file('word/styles.xml',declaration+'<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:lang w:val="tr-TR"/></w:rPr></w:rPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>');
 }else{
  mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';
  zip.file('[Content_Types].xml',types([['xl/workbook.xml','spreadsheetml.sheet.main'],['xl/worksheets/sheet1.xml','spreadsheetml.worksheet'],['xl/styles.xml','spreadsheetml.styles']]));
  zip.file('_rels/.rels',relationships([['rId1','officeDocument','xl/workbook.xml']]));
  zip.file('xl/_rels/workbook.xml.rels',relationships([['rId1','worksheet','worksheets/sheet1.xml'],['rId2','styles','styles.xml']]));
  zip.file('xl/workbook.xml',declaration+'<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="PDF metni" sheetId="1" r:id="rId1"/></sheets></workbook>');
  const rows=[['Sayfa','Metin']];
  // Excel limits one cell to 32,767 characters. Split long pages without losing text.
  pages.forEach((page,index)=>{if(!page)rows.push([index+1,'']);else{let start=0;while(start<page.length){let end=Math.min(start+32000,page.length);if(end<page.length&&/[\uD800-\uDBFF]/.test(page[end-1]))end--;rows.push([index+1,page.slice(start,end)]);start=end;}}});
  const sheet=rows.map((row,i)=>`<row r="${i+1}">`+row.map((value,j)=>{const ref=String.fromCharCode(65+j)+(i+1);return typeof value==='number'?`<c r="${ref}"><v>${value}</v></c>`:`<c r="${ref}" s="1" t="inlineStr"><is><t xml:space="preserve">${xml(value)}</t></is></c>`;}).join('')+'</row>').join('');
  zip.file('xl/worksheets/sheet1.xml',declaration+'<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><dimension ref="A1:B'+rows.length+'"/><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols><col min="1" max="1" width="10" customWidth="1"/><col min="2" max="2" width="100" customWidth="1"/></cols><sheetData>'+sheet+'</sheetData></worksheet>');
  zip.file('xl/styles.xml',declaration+'<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>');
 }
 return zip.generateAsync({type:'blob',mimeType:mime,compression:'DEFLATE'});
}
window.AcartechsOfficeExport=Object.freeze({create});
})();
