import asyncio,json,re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1] / '.test-results'
OUT=ROOT/'tool-test-results';OUT.mkdir(parents=True,exist_ok=True)
def pdf(name,text):
    stream=f'BT /F1 24 Tf 72 720 Td ({text}) Tj ET'.encode()
    objs=[b'<< /Type /Catalog /Pages 2 0 R >>',b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream']
    data=b'%PDF-1.4\n';offsets=[0]
    for i,obj in enumerate(objs,1):offsets.append(len(data));data+=f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n'
    xref=len(data);data+=b'xref\n0 6\n0000000000 65535 f \n'+b''.join(f'{o:010} 00000 n \n'.encode() for o in offsets[1:])+f'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF'.encode()
    path=OUT/name;path.write_bytes(data);return path

async def main():
    a=pdf('first.pdf','ACARTECHS FIRST PAGE');b=pdf('second.pdf','SECOND PAGE')
    img=Image.new('RGB',(1000,350),'white');draw=ImageDraw.Draw(img);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',54);draw.text((40,100),'ACARTECHS TEST 123',font=font,fill='black');image=OUT/'sample.png';img.save(image)
    errors=[];checks=[];requests=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch();page=await browser.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.context.on('request',lambda r:requests.append((r.method,r.post_data_buffer)) if r.url.startswith(('http://','https://')) else None)
        async def go(slug):await page.goto('http://127.0.0.1:8789/'+slug+'/');await page.wait_for_load_state('domcontentloaded')
        await go('kelime-karakter-sayici');await page.locator('[name=text]').fill('Merhaba dünya!\n\nİkinci paragraf.');values=await page.locator('[data-counter] strong').all_text_contents();assert values[0]=='4' and values[3]=='2' and values[4]=='2',values;checks.append('Unicode word counter and paragraph count')
        await page.get_by_role('button',name='Temizle',exact=True).click();await page.wait_for_function("document.querySelector('[data-counter] strong').textContent==='0'")
        for slug in ['format-donusturucu','gorsel-sikistirici']:
            await go(slug);await page.locator('[name=file]').set_input_files(image);await page.locator('[name=format]').select_option('image/jpeg');await page.locator('[name=width]').fill('500');await page.locator('button[type=submit]').click();await page.locator('.tool-download').wait_for();assert '500 × 175' in await page.locator('[data-result]').inner_text();async_download=page.expect_download()
            async with async_download as dl:await page.locator('.tool-download').click()
            downloaded=await dl.value;dest=OUT/(slug+'.jpg');await downloaded.save_as(dest);assert Image.open(dest).size==(500,175);checks.append(slug+' actual JPEG output and resize')
        await go('pdf-birlestirici');await page.locator('button[type=submit]').click();assert 'en az iki' in await page.locator('[data-status]').inner_text();await page.locator('[name=file]').set_input_files([a,b]);await page.get_by_role('button',name='second.pdf: Yukarı',exact=True).click();assert 'second.pdf' in await page.locator('[data-files] li').first.inner_text();await page.locator('button[type=submit]').click();await page.locator('.tool-download').wait_for(timeout=90000)
        async with page.expect_download() as dl:await page.locator('.tool-download').click()
        merged=OUT/'merged.pdf';await (await dl.value).save_as(merged);assert merged.read_bytes().startswith(b'%PDF');assert '2 sayfa' in await page.locator('[data-result]').inner_text();checks.append('PDF merge, validation, reorder and actual PDF download')
        await go('pdf-word-excel-donusturucu');await page.locator('[name=file]').set_input_files(merged);await page.locator('[name=format]').select_option('csv');await page.locator('button[type=submit]').click();await page.locator('.tool-download').wait_for(timeout=90000)
        async with page.expect_download() as dl:await page.locator('.tool-download').click()
        csv=OUT/'extracted.csv';await (await dl.value).save_as(csv);s=csv.read_text('utf-8-sig');assert s.index('SECOND PAGE')<s.index('ACARTECHS FIRST PAGE');checks.append('PDF text extraction to valid CSV, merged order preserved')
        await go('gorselden-metne-ocr');await page.locator('[name=file]').set_input_files(image);await page.locator('button[type=submit]').click();await page.wait_for_function("document.querySelector('[name=text]').value.includes('ACARTECHS')",timeout=180000);checks.append('OCR recognises actual image')
        await page.goto('http://127.0.0.1:8789/');await page.locator('[data-search]').fill('Matter');await page.locator('.search-list a').first.wait_for();assert await page.locator('.search-list a').count()>0;await page.locator('[data-search]').fill('zzzzzznonexistent');await page.wait_for_function("document.querySelector('#site-search-results [role=status]').textContent.includes('Sonuç bulunamadı')");await page.locator('[data-search]').press('Escape');assert not await page.locator('#site-search-results').is_visible();checks.append('Global archive search, empty result and Escape')
        for width in [360,390,768,1440]:
            await page.set_viewport_size({'width':width,'height':900})
            for slug in ['', 'yapay-zeka/','mobil/','bilgisayar/','yazilim/','teknoloji/','oyun/','sinema-dizi/','uygulamalar/','pdf-birlestirici/','kelime-karakter-sayici/']:
                await page.goto('http://127.0.0.1:8789/'+slug);overflow=await page.evaluate('document.documentElement.scrollWidth>innerWidth');assert not overflow,(width,slug)
            checks.append(f'{width}px: category and tool layouts without horizontal overflow')
        await page.set_viewport_size({'width':390,'height':844});await go('uygulamalar');await page.screenshot(path=str(OUT/'applications-mobile.png'),full_page=True)
        await browser.close()
    assert not errors,errors
    assert all(method in ('GET','HEAD') and not body for method,body in requests),'Unexpected outgoing request body during local file processing'
    checks.append(f'Local file processing: {len(requests)} HTTP requests observed, no upload request bodies')
    (OUT/'results.json').write_text(json.dumps({'checks':checks,'javascriptErrors':errors},ensure_ascii=False,indent=2),'utf-8')
    print(json.dumps({'checks':checks,'javascriptErrors':errors},ensure_ascii=True,indent=2),flush=True)

asyncio.run(main())
