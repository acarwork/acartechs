(()=>{'use strict';
const input=document.querySelector('[data-search]'),cards=[...document.querySelectorAll('.content-layout [data-post]')],buttons=[...document.querySelectorAll('[data-filter]')];let category='all',feedPromise,timer,searchVersion=0,matches=[],shown=0;
const dateLabel=value=>/^\d{4}-\d{2}-\d{2}$/.test(value)?new Intl.DateTimeFormat('tr-TR',{day:'numeric',month:'long',year:'numeric'}).format(new Date(value+'T12:00:00')):value;
const normal=s=>s.toLocaleLowerCase('tr-TR').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replaceAll('ı','i');
buttons.forEach(button=>button.addEventListener('click',()=>{category=button.dataset.filter;buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===button)));let count=0;cards.forEach(card=>{card.hidden=category!=='all'&&card.dataset.category!==category;if(!card.hidden)count++;});const status=document.querySelector('[data-search-status]');if(status){status.textContent=category==='all'?'':`${count} içerik gösteriliyor.`;if(category!=='all'){const link=document.createElement('a');link.href='/'+category+'/';link.textContent=button.textContent.trim()+' bölümündeki tüm içerikler →';link.className='filter-category-link';status.append(' ',link);}}}));
if(!input)return;
input.placeholder='Sitede ara…';input.setAttribute('aria-label','Haber, rehber ve araçlarda ara');input.setAttribute('aria-controls','site-search-results');input.setAttribute('aria-expanded','false');
const panel=document.createElement('section');panel.className='wrap site-search-results';panel.id='site-search-results';panel.hidden=true;panel.setAttribute('aria-label','Arama sonuçları');const status=document.createElement('p');status.setAttribute('role','status');const list=document.createElement('div');list.className='search-list';const close=document.createElement('button');close.type='button';close.textContent='Aramayı kapat';close.onclick=()=>{searchVersion++;clearTimeout(timer);input.value='';panel.hidden=true;visibility(false);input.setAttribute('aria-expanded','false');input.focus();};const more=document.createElement('button');more.type='button';more.className='search-more';more.textContent='Daha fazla sonuç göster';more.hidden=true;more.addEventListener('click',()=>{const first=shown;renderBatch();list.children[first]?.querySelector('a')?.focus();});panel.append(close,status,list,more);document.querySelector('main')?.prepend(panel);const content=[...document.querySelector('main').children].filter(x=>x!==panel).map(x=>[x,x.hidden]);function visibility(active){content.forEach(([x,wasHidden])=>x.hidden=active||wasHidden);}
function renderBatch(){const batch=matches.slice(shown,shown+20);for(const item of batch){const article=document.createElement('article'),a=document.createElement('a'),p=document.createElement('p'),meta=document.createElement('small');a.href=item.url;a.textContent=item.title;p.textContent=item.excerpt;meta.textContent=item.categoryLabel+(item.date?' · '+dateLabel(item.date):' · Tarayıcı aracı');article.append(meta,a,p);list.append(article);}shown+=batch.length;more.hidden=shown>=matches.length;status.textContent=matches.length?`${matches.length} sonuç bulundu. ${shown} sonuç gösteriliyor.`:'Sonuç bulunamadı. Başka sözcüklerle arayın.';}
async function search(){const version=++searchVersion;const query=input.value.trim();more.hidden=true;if(!query){panel.hidden=true;visibility(false);input.setAttribute('aria-expanded','false');return;}panel.hidden=false;visibility(true);input.setAttribute('aria-expanded','true');status.textContent='Aranıyor…';list.replaceChildren();try{feedPromise??=fetch('/data/live-feed.json').then(r=>{if(!r.ok)throw Error();return r.json();}).catch(e=>{feedPromise=null;throw e;});const feed=await feedPromise;if(version!==searchVersion||input.value.trim()!==query)return;const terms=normal(query).split(/\s+/);matches=[...feed.items,...(feed.tools||[])].filter(item=>/^\/[a-z0-9-]+\/$/.test(item.url)&&terms.every(t=>normal(item.title+' '+item.excerpt+' '+item.categoryLabel).includes(t)));shown=0;renderBatch();}catch{if(version!==searchVersion)return;status.textContent='Arama dizini yüklenemedi. Bağlantınızı kontrol edip yeniden deneyin.';}}
input.addEventListener('input',()=>{searchVersion++;more.hidden=true;clearTimeout(timer);timer=setTimeout(search,180);});input.addEventListener('keydown',e=>{if(e.key==='Enter'){clearTimeout(timer);search();}if(e.key==='Escape')close.click();});
})();

// Keep the compact news strip in sync with the latest published feed.
(async()=>{
 const ticker=document.querySelector('[data-news-ticker]');
 if(!ticker)return;
 try{
  const response=await fetch('/data/live-feed.json',{cache:'no-cache'});
  if(response.ok){
   const feed=await response.json();
   const items=(feed.items||[]).filter(item=>item&&/^\/[a-z0-9-]+\/$/.test(item.url)&&item.title).slice(0,6);
   if(items.length){
    ticker.replaceChildren(...items.map((item,index)=>{
     const link=document.createElement('a');
     link.href=item.url;
     link.textContent=item.title;
     if(index===0)link.classList.add('is-active');
     return link;
    }));
   }
  }
 }catch{}
 const links=[...ticker.querySelectorAll('a')];
 if(links.length<2)return;
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 if(reduced.matches){links.forEach(link=>link.classList.add('is-active'));return;}
 let index=Math.max(0,links.findIndex(link=>link.classList.contains('is-active')));
 window.setInterval(()=>{
  if(document.hidden)return;
  links[index].classList.remove('is-active');
  index=(index+1)%links.length;
  links[index].classList.add('is-active');
 },5000);
})();

// Keep the current category visible inside the horizontal mobile menu.
{const nav=document.querySelector(".nav"),active=nav?.querySelector("[aria-current=page]");if(active&&nav.scrollWidth>nav.clientWidth){nav.scrollLeft=Math.max(0,active.offsetLeft-nav.offsetLeft-(nav.clientWidth-active.offsetWidth)/2);}}

// Reuse category pictograms in the news filters without changing button labels.
document.querySelectorAll('[data-filter]').forEach(button=>{const slug=button.dataset.filter==='all'?'':button.dataset.filter;const link=document.querySelector('.nav a[href="/'+(slug?slug+'/':'')+'"]');const icon=link?.querySelector('svg');if(icon&&!button.querySelector('svg')){button.prepend(icon.cloneNode(true));button.style.setProperty('--category-color',link.style.getPropertyValue('--category-color'));}});

// Only the large lead story rotates; the two latest-news cards on the right stay in place.
(()=>{
 const carousel=document.querySelector('[data-front-carousel]');
 if(!carousel)return;
 const viewport=carousel.querySelector('[data-carousel-viewport]'),track=carousel.querySelector('[data-carousel-track]');
 const slides=[...carousel.querySelectorAll('[data-carousel-slide]')],controls=carousel.querySelector('[data-carousel-controls]');
 const status=carousel.querySelector('[data-carousel-status]'),dots=[...carousel.querySelectorAll('[data-carousel-to]')];
 if(!viewport||!track||!controls||!status||slides.length<2)return;
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');let index=0,touchX=null,suppressClick=false;
 function update(){
  track.style.transform=`translateX(-${index*viewport.clientWidth}px)`;
  slides.forEach((slide,i)=>{const active=i===index;slide.inert=!active;slide.setAttribute('aria-hidden',String(!active));slide.setAttribute('aria-label',`${i+1} / ${slides.length}`);});
  dots.forEach((dot,i)=>{if(i===index)dot.setAttribute('aria-current','true');else dot.removeAttribute('aria-current');});
  status.textContent=`${index+1} / ${slides.length}`;
 }
 const advance=()=>{index=(index+1)%slides.length;update();};
 dots.forEach((dot,i)=>dot.addEventListener('click',()=>{index=i;update();}));
 carousel.classList.add('is-ready');controls.hidden=false;update();
 window.addEventListener('resize',update,{passive:true});
 window.setInterval(()=>{if(!reduced.matches&&!document.hidden)advance();},6500);
 viewport.addEventListener('touchstart',e=>{touchX=e.changedTouches[0]?.clientX??null;},{passive:true});
 viewport.addEventListener('touchend',e=>{if(touchX===null)return;const dx=(e.changedTouches[0]?.clientX??touchX)-touchX;touchX=null;if(Math.abs(dx)>48){index=(index+(dx<0?1:slides.length-1))%slides.length;update();suppressClick=true;window.setTimeout(()=>{suppressClick=false;},500);}},{passive:true});
 viewport.addEventListener('click',e=>{if(suppressClick){e.preventDefault();e.stopImmediatePropagation();suppressClick=false;}},true);
})();
