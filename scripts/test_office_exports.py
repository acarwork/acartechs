"""Browser download tests with independent DOCX/XLSX readers.

Dependencies: playwright, python-docx, openpyxl. Serve public on localhost:8789.
"""
import asyncio,os
from pathlib import Path
from docx import Document
from openpyxl import load_workbook
from playwright.async_api import async_playwright

OUT=Path(__file__).resolve().parents[1]/'.test-results/office';OUT.mkdir(parents=True,exist_ok=True)
BASE=os.environ.get('ACARTECHS_TEST_BASE_URL','http://127.0.0.1:8789').rstrip('/')

def fixture():
 streams=[f'BT /F1 24 Tf 72 720 Td ({text}) Tj ET'.encode() for text in ['FIRST PAGE','SECOND PAGE']]
 objects=[b'<< /Type /Catalog /Pages 2 0 R >>',b'<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>']
 objects+=[f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 5 0 R >> >> /Contents {i} 0 R >>'.encode() for i in [6,7]]
 objects+=[b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>']
 objects+=[b'<< /Length '+str(len(s)).encode()+b' >>\nstream\n'+s+b'\nendstream' for s in streams]
 data=b'%PDF-1.4\n';offsets=[]
 for i,obj in enumerate(objects,1):offsets.append(len(data));data+=f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n'
 xref=len(data);data+=f'xref\n0 {len(objects)+1}\n0000000000 65535 f \n'.encode()+b''.join(f'{x:010} 00000 n \n'.encode() for x in offsets)+f'trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF'.encode()
 path=OUT/'sample.pdf';path.write_bytes(data);return path

async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch();page=await browser.new_page(accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  await page.goto(BASE+'/pdf-word-excel-donusturucu/');await page.locator('[name=file]').set_input_files(fixture())
  for fmt in ['docx','xlsx','txt','csv']:
   await page.locator('[name=format]').select_option(fmt);await page.locator('button[type=submit]').click();await page.locator('.tool-download').wait_for(timeout=60000)
   async with page.expect_download() as download:await page.locator('.tool-download').click()
   path=OUT/('pdf-export.'+fmt);await (await download.value).save_as(path)
   if fmt=='docx':
    doc=Document(path);text='\n'.join(p.text for p in doc.paragraphs);assert text.index('FIRST PAGE')<text.index('SECOND PAGE');assert any(p.paragraph_format.page_break_before for p in doc.paragraphs)
   elif fmt=='xlsx':
    rows=list(load_workbook(path).active.values);assert rows==[('Sayfa','Metin'),(1,'FIRST PAGE'),(2,'SECOND PAGE')],rows
   else:
    text=path.read_text('utf-8-sig');assert text.index('FIRST PAGE')<text.index('SECOND PAGE')
   print('PASS PDF download:',fmt,flush=True)
  for fmt in ['docx','xlsx']:
   samples=['İstanbul & <metin>\nTürkçe: ğüşiöç','=SUM(1,1)','A'*70000+' 😀']
   data=await page.evaluate("""async ({pages,format})=>{const blob=await AcartechsOfficeExport.create(pages,format);return [...new Uint8Array(await blob.arrayBuffer())];}""",{'pages':samples,'format':fmt})
   path=OUT/('unicode-long-text.'+fmt);path.write_bytes(bytes(data))
   if fmt=='docx':assert 'İstanbul & <metin>' in '\n'.join(p.text for p in Document(path).paragraphs)
   else:
    book=load_workbook(path);rows=list(book.active.values);assert rows[1][1]=='İstanbul & <metin>\nTürkçe: ğüşiöç';assert book.active['B3'].data_type=='s' and rows[2][1]=='=SUM(1,1)';assert ''.join(r[1] for r in rows[3:])=='A'*70000+' 😀';assert all(len(r[1])<=32767 for r in rows[1:])
   print('PASS Unicode, XML escaping, literal formulas and long text:',fmt,flush=True)
  assert not errors,errors;await browser.close()

if __name__=='__main__':asyncio.run(main())
