import {escapeHTML as esc} from './api.js';
export const slug=text=>text.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
function inline(text) {
  const code=[];
  text=text.replace(/`([^`]+)`/g,(_,s)=>`\u0000${code.push(`<code>${esc(s)}</code>`)-1}\u0000`);
  text=esc(text).replace(/\[([^\]]+)\]\(([^\s)]+)\)/g,(_,label,href)=>{
    const decoded=href.replace(/&amp;/g,'&');
    if (!/^(\/docs\/|#)/.test(decoded)) return label;
    return `<a href="${href}" ${decoded.startsWith('/docs/')?'target="_blank" rel="noopener"':''}>${label}</a>`;
  }).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/(?<!\*)\*([^*]+)\*(?!\*)/g,'<em>$1</em>');
  return text.replace(/\u0000(\d+)\u0000/g,(_,n)=>code[Number(n)]);
}
export function markdown(source) {
  const lines=source.replace(/\r/g,'').split('\n');let html='',i=0;
  while(i<lines.length){const line=lines[i];
    if(!line.trim()){i++;continue;}
    if(line.startsWith('```')){const chunk=[];i++;while(i<lines.length&&!lines[i].startsWith('```'))chunk.push(lines[i++]);i++;html+=`<pre><code>${esc(chunk.join('\n'))}</code></pre>`;continue;}
    const heading=line.match(/^(#{1,4})\s+(.+)$/);
    if(heading){const level=heading[1].length;let title=heading[2];const explicit=title.match(/\s*\{#([\w-]+)\}$/);if(explicit)title=title.slice(0,explicit.index);html+=`<h${level} id="${explicit?explicit[1]:slug(title)}">${inline(title)}</h${level}>`;i++;continue;}
    if(line.includes('|') && i+1<lines.length && /^\s*\|?\s*:?-{3,}/.test(lines[i+1])){
      const cells=s=>s.replace(/^\s*\||\|\s*$/g,'').split('|').map(x=>inline(x.trim()));
      html+=`<table><thead><tr>${cells(line).map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>`;i+=2;
      while(i<lines.length&&lines[i].includes('|')&&lines[i].trim()){html+=`<tr>${cells(lines[i++]).map(c=>`<td>${c}</td>`).join('')}</tr>`;}html+='</tbody></table>';continue;
    }
    if(/^\s*[-*]\s/.test(line)){html+='<ul>';while(i<lines.length&&/^\s*[-*]\s/.test(lines[i]))html+=`<li>${inline(lines[i++].replace(/^\s*[-*]\s/,''))}</li>`;html+='</ul>';continue;}
    if(/^\s*\d+\.\s/.test(line)){html+='<ol>';while(i<lines.length&&/^\s*\d+\.\s/.test(lines[i]))html+=`<li>${inline(lines[i++].replace(/^\s*\d+\.\s/,''))}</li>`;html+='</ol>';continue;}
    if(/^>\s?/.test(line)){let body=[];while(i<lines.length&&/^>\s?/.test(lines[i]))body.push(lines[i++].replace(/^>\s?/,''));html+=`<blockquote><p>${inline(body.join(' '))}</p></blockquote>`;continue;}
    if(/^---+$/.test(line.trim())){html+='<hr>';i++;continue;}
    const para=[line];i++;while(i<lines.length&&lines[i].trim()&&!/^(#|```|[-*] |\d+\. |>|\|)/.test(lines[i]))para.push(lines[i++]);html+=`<p>${inline(para.join(' '))}</p>`;
  }
  return html;
}
