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

// Keep the current category visible inside the horizontal mobile menu.
{const nav=document.querySelector(".nav"),active=nav?.querySelector("[aria-current=page]");if(active&&nav.scrollWidth>nav.clientWidth){nav.scrollLeft=Math.max(0,active.offsetLeft-nav.offsetLeft-(nav.clientWidth-active.offsetWidth)/2);}}

// Reuse category pictograms in the news filters without changing button labels.
document.querySelectorAll('[data-filter]').forEach(button=>{const slug=button.dataset.filter==='all'?'':button.dataset.filter;const link=document.querySelector('.nav a[href="/'+(slug?slug+'/':'')+'"]');const icon=link?.querySelector('svg');if(icon&&!button.querySelector('svg')){button.prepend(icon.cloneNode(true));button.style.setProperty('--category-color',link.style.getPropertyValue('--category-color'));}});

// The homepage carousel is manual by design: latest stories remain stable while they are read.
(()=>{
 const carousel=document.querySelector('[data-front-carousel]');
 if(!carousel)return;
 const viewport=carousel.querySelector('[data-carousel-viewport]'),track=carousel.querySelector('[data-carousel-track]');
 const slides=[...carousel.querySelectorAll('[data-carousel-slide]')],controls=carousel.querySelector('[data-carousel-controls]');
 const prev=carousel.querySelector('[data-carousel-prev]'),next=carousel.querySelector('[data-carousel-next]'),status=carousel.querySelector('[data-carousel-status]');
 if(!viewport||!track||!controls||!prev||!next||!status||slides.length<=3)return;
 const mobile=window.matchMedia('(max-width:760px)');let index=0,touchX=null,suppressClick=false;
 const pageSize=()=>mobile.matches?1:3;
 function update(){
  const size=pageSize(),lastStart=Math.floor((slides.length-1)/size)*size;
  index=Math.min(Math.floor(index/size)*size,lastStart);
  const offset=slides[index].offsetLeft-slides[0].offsetLeft;
  track.style.transform=`translateX(-${offset}px)`;
  slides.forEach((slide,i)=>{const visible=i>=index&&i<index+size+(mobile.matches?1:0);slide.inert=!visible;slide.setAttribute('aria-hidden',String(!visible));slide.setAttribute('aria-label',`${i+1} / ${slides.length}`);});
  prev.disabled=index===0;next.disabled=index>=lastStart;
  status.textContent=mobile.matches?`${index+1} / ${slides.length}`:`${index+1}–${Math.min(index+size,slides.length)} / ${slides.length}`;
 }
 function move(direction){const size=pageSize(),lastStart=Math.floor((slides.length-1)/size)*size;index=Math.max(0,Math.min(lastStart,index+direction*size));update();}
 prev.addEventListener('click',()=>move(-1));next.addEventListener('click',()=>move(1));
 carousel.classList.add('is-ready');controls.hidden=false;update();
 mobile.addEventListener?.('change',update);
 viewport.addEventListener('touchstart',e=>{touchX=e.changedTouches[0]?.clientX??null;},{passive:true});
 viewport.addEventListener('touchend',e=>{if(touchX===null)return;const dx=(e.changedTouches[0]?.clientX??touchX)-touchX;touchX=null;if(Math.abs(dx)>48){suppressClick=true;move(dx<0?1:-1);setTimeout(()=>{suppressClick=false;},500);}},{passive:true});
 viewport.addEventListener('click',e=>{if(suppressClick){e.preventDefault();e.stopImmediatePropagation();suppressClick=false;}},true);
})();
