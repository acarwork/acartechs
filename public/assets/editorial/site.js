(() => {
const cards=[...document.querySelectorAll('[data-guide]')];
const search=document.querySelector('[data-guide-search]');
const filters=[...document.querySelectorAll('[data-filter]')];
let category='all';
const norm=s=>s.toLocaleLowerCase('tr-TR');
function update(){let count=0; const q=norm(search?.value.trim()||''); cards.forEach(card=>{const show=(category==='all'||card.dataset.category===category)&&norm(card.textContent).includes(q);card.hidden=!show;if(show)count++;}); const status=document.querySelector('[data-filter-status]');if(status)status.textContent=count?count+' içerik gösteriliyor.':'Aramana uygun içerik bulunamadı. Başka bir sözcük dene.';}
filters.forEach(b=>b.addEventListener('click',()=>{category=b.dataset.filter;filters.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));update();}));
search?.addEventListener('input',update);
const need=document.getElementById('format-need');
const messages={novel:'Akışkan EPUB ile başla. Yazı boyutunu değiştirip metnin ekrana yeniden yerleştiğini kontrol et.',study:'Sabit sayfa düzenini koruyan PDF ile başla. Genişliğe sığdırmayı dene; tablo ve sayfa numaralarının okunabilir kaldığını kontrol et.',scan:'Önce metin katmanını kontrol et. Metin seçilemiyorsa arama ve sesli okuma için OCR gerekebilir. Dönüştürülmüş bir sayfayı orijinaliyle karşılaştır.'};
need?.addEventListener('change',()=>{document.getElementById('format-result').textContent=messages[need.value];});
})();