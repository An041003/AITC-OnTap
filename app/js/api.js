export async function api(path, data) {
  const response = await fetch(path, {method: data === undefined ? 'GET' : 'POST', headers: data === undefined ? {} : {'Content-Type':'application/json'}, body: data === undefined ? undefined : JSON.stringify(data)});
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || `HTTP ${response.status}`);
  return result;
}
export const escapeHTML = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export function notice(message='') {const el=document.querySelector('#notice');el.textContent=message;el.classList.toggle('hidden',!message);}
export const formatNames={mcq_single:'Chọn một đáp án',mcq_multi:'Chọn nhiều đáp án',short_answer:'Trả lời ngắn',essay_case:'Tự luận / tình huống'};
export const difficultyNames={easy:'Cơ bản',medium:'Vận dụng',hard:'Nâng cao'};
export const points={mcq_single:1,mcq_multi:1.5,short_answer:2.5,essay_case:7};
export const dayLabel=d=>`Day ${String(d).padStart(2,'0')}`;
export const dateLabel=value=>new Date(value).toLocaleString('vi-VN',{dateStyle:'short',timeStyle:'short'});
