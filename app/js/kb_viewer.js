import {api,escapeHTML as esc,dayLabel} from './api.js';
import {markdown} from './markdown.js';
let cache;
export async function knowledge(){return cache || (cache=await api('/api/knowledge'));}
export function clearKnowledge(){cache=null;document.querySelector('#knowledge-drawer').classList.add('hidden');document.querySelector('#drawer-content').innerHTML='';}
export async function renderKnowledge(main,parts){
  const data=await knowledge();
  if(parts[1]){
    const day=Number(parts[1]);const item=data.days.find(x=>x.day===day);
    const source=parts[1]==='map'?data.cross_day:item?.markdown;
    if(!source)throw new Error('Không tìm thấy ngày học.');
    main.innerHTML=`<a class="kb-back" href="#knowledge">← Toàn bộ kiến thức</a><div class="kb-layout"><article class="kb-content markdown">${markdown(source)}</article><aside class="toc"><h3>Trong bài này</h3><div id="toc-links"></div></aside></div>`;
    const headings=[...main.querySelectorAll('article h2')];
    main.querySelector('#toc-links').innerHTML=headings.map(h=>`<a href="#knowledge/${parts[1]}/${h.id}">${esc(h.textContent)}</a>`).join('');
    if(parts[2])requestAnimationFrame(()=>document.getElementById(parts[2])?.scrollIntoView({block:'start'}));
    return;
  }
  main.innerHTML=`<div class="page-heading"><div><h1>Kho kiến thức</h1><p>Từ khái niệm đến thực hành. Mỗi chủ đề có đường dẫn về slide và lab gốc.</p></div><a href="#knowledge/map">Bản đồ toàn khóa ↗</a></div><div class="toolbar"><label class="search"><span class="hidden">Tìm kiếm toàn bộ kiến thức</span><input id="kb-search" type="search" placeholder="Tìm kiến thức, công thức, lỗi thường gặp…" aria-label="Tìm kiếm toàn bộ kiến thức"></label><select id="kb-phase" aria-label="Lọc giai đoạn"><option value="all">Cả hai giai đoạn</option><option value="GD1">Giai đoạn 1 · Day 01–15</option><option value="GD2-T2">Track 2 · Day 16–28</option></select></div><div id="kb-results"></div>`;
  function draw(){const term=main.querySelector('#kb-search').value.trim().toLocaleLowerCase('vi');const phase=main.querySelector('#kb-phase').value;
    const filtered=data.days.filter(d=>(phase==='all'||d.phase===phase)&&(!term||`${d.title} ${d.markdown}`.toLocaleLowerCase('vi').includes(term)));
    const area=main.querySelector('#kb-results');
    if(!filtered.length){area.innerHTML='<div class="panel empty">Không tìm thấy kiến thức phù hợp. Thử từ khóa khác.</div>';return;}
    if(term){area.innerHTML=`<p class="muted">${filtered.length} ngày học có nội dung phù hợp</p><div class="panel">${filtered.map(d=>{const pos=d.markdown.toLocaleLowerCase('vi').indexOf(term);let snippet=d.markdown.slice(Math.max(0,pos-80),pos+220).replace(/[#*`{}]/g,'');return `<a class="search-result" href="#knowledge/${d.day}"><strong>${dayLabel(d.day)} · ${esc(d.title)}</strong><p>${esc(snippet)}…</p></a>`;}).join('')}</div>`;return;}
    area.innerHTML=`<div class="table-wrap"><table class="day-table"><thead><tr><th>Ngày</th><th>Chủ đề / bài thực hành</th><th class="pages-col">PDF</th><th>Câu hỏi</th><th></th></tr></thead><tbody>${filtered.map(d=>`<tr><td>${String(d.day).padStart(2,'0')}</td><td><a href="#knowledge/${d.day}">${esc(d.title)}</a><div class="sub">${d.phase==='GD1'?'Giai đoạn 1':'Giai đoạn 2 · Track 2'}</div></td><td class="pages-col">${d.pages} trang</td><td>${d.question_count}</td><td><a href="#knowledge/${d.day}" aria-label="Đọc ${dayLabel(d.day)}">→</a></td></tr>`).join('')}</tbody></table></div>`;
  }
  main.querySelector('#kb-search').addEventListener('input',draw);main.querySelector('#kb-phase').addEventListener('change',draw);draw();
}
export async function openDrawer(q){
  const data=await knowledge();const d=data.days.find(x=>x.day===q.day);
  const drawer=document.querySelector('#knowledge-drawer');drawer.classList.remove('hidden');
  const content=document.querySelector('#drawer-content');content.innerHTML=markdown(d.markdown);
  const section=content.querySelector(`[id="${q.references.kb_anchor}"]`);if(section)section.scrollIntoView();
  document.querySelector('#close-drawer').focus();
}
