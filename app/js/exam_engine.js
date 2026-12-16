import {api,escapeHTML as esc,notice,formatNames,difficultyNames,points,dayLabel} from './api.js';
import {markdown} from './markdown.js';
import {openDrawer,clearKnowledge} from './kb_viewer.js';
let current=null,mainNode,timer,saveTimeout,queue=Promise.resolve(),offset=0,onFinished,dirty=false,saveError=false;
let timeWarnings=new Set();
const LOCAL='aitc-active-draft-v1';
export const activeAttempt=()=>current?.status==='active'?current:null;
function answered(id){const a=current.answers[id];return Array.isArray(a)?a.length>0:Boolean(a?.trim());}
function snapshot(){return {answers:structuredClone(current.answers),flagged:[...current.flagged],current_index:current.current_index,revision:current.revision};}
function markDirty(){current.revision++;dirty=true;saveError=false;try{localStorage.setItem(LOCAL,JSON.stringify({id:current.id,...snapshot()}));}catch{notice('Trình duyệt không lưu được bản dự phòng. Bài vẫn được lưu trên server khi có kết nối.');}updateStatus();clearTimeout(saveTimeout);saveTimeout=setTimeout(()=>save(),400);}
function updateStatus(){const el=document.querySelector('#save-state');if(el)el.textContent=saveError?'Chưa lưu được trên máy. Đang giữ bản nháp trong trình duyệt.':dirty?'Đang lưu…':`Đã lưu trên máy · ${new Date(current.saved_at).toLocaleTimeString('vi-VN')}`;const count=document.querySelector('#answered-count');if(count)count.textContent=`${current.questions.filter(q=>answered(q.id)).length} / ${current.questions.length} câu đã trả lời`;}
export async function save(){
  if(!current||current.status!=='active'||!dirty)return queue;
  const payload=snapshot(),id=current.id;
  queue=queue.catch(()=>{}).then(async()=>{
    try{const response=await api(`/api/exam/${id}/save`,payload);if(current?.id!==id)return;
      if(response.status==='submitted'){await finish(response);return;}
      current.saved_at=response.saved_at;if(current.revision===payload.revision){dirty=false;saveError=false;}updateStatus();
    }catch(e){saveError=true;updateStatus();notice(`Chưa lưu được bài: ${e.message}`);throw e;}
  });return queue;
}
export async function startAttempt(main,obj,finished){
  clearInterval(timer);clearTimeout(saveTimeout);clearKnowledge();mainNode=main;current=obj;onFinished=finished;offset=obj.server_now*1000-Date.now();dirty=false;timeWarnings=new Set();
  try{const draft=JSON.parse(localStorage.getItem(LOCAL)||'null');if(draft?.id===obj.id&&draft.revision>obj.revision){Object.assign(current,draft);dirty=true;await save();}}catch(e){notice(`Kiểm tra lưu nháp: ${e.message}`);}
  if(current.status!=='active')return;
  drawQuestion();tick();timer=setInterval(()=>{tick();if(dirty)save().catch(()=>{});},1000);
}
function tick(){
  if(!current||current.status!=='active')return;
  const el=document.querySelector('#exam-timer');if(!el)return;
  const seconds=current.deadline===null?Math.floor((Date.now()+offset-current.started_ts*1000)/1000):Math.max(0,Math.ceil((current.deadline*1000-Date.now()-offset)/1000));
  el.textContent=`${String(Math.floor(seconds/60)).padStart(2,'0')}:${String(seconds%60).padStart(2,'0')}`;
  el.classList.toggle('warn',current.mode==='exam'&&seconds<=600&&seconds>300);el.classList.toggle('urgent',current.mode==='exam'&&seconds<=300);
  if(current.mode==='exam')for(const threshold of [600,300])if(seconds>0&&seconds<=threshold&&!timeWarnings.has(threshold)){timeWarnings.add(threshold);notice(`Còn ${threshold/60} phút hoặc ít hơn. Kiểm tra các câu bỏ trống và câu đã đánh dấu.`);}
  if(current.mode==='exam'&&seconds===0){clearInterval(timer);submit().catch(e=>notice(e.message));}
}
function drawQuestion(){
  const q=current.questions[current.current_index];const a=current.answers[q.id];
  mainNode.innerHTML=`<div class="exam-topline"><div><h1>${current.mode==='exam'?'Thi thử toàn khóa':'Ôn tập'}</h1><span class="muted">${current.mode==='exam'?'Tài liệu và lời giải đang khóa đến khi nộp bài.':'Không giới hạn thời gian · Có thể tra cứu và xem lời giải.'}</span></div><div><div class="timer" id="exam-timer" aria-label="Đồng hồ làm bài"></div><span class="muted">${current.mode==='exam'?'Thời gian còn lại':'Thời gian ôn tập'}</span></div></div><div class="exam-layout"><section class="panel question-panel"><div class="question-meta"><span>Câu ${current.current_index+1} / ${current.questions.length}</span><span class="tag">${dayLabel(q.day)}</span><span>${formatNames[q.format]}</span><span>${difficultyNames[q.difficulty]} · ${points[q.format]}đ</span></div><div class="question-text markdown">${markdown(q.question)}</div>${q.options?`<div class="option-list">${q.options.map(o=>`<label class="option"><input type="${q.format==='mcq_single'?'radio':'checkbox'}" name="answer" value="${o.key}" ${a?.includes(o.key)?'checked':''}><span class="option-letter">${o.key}.</span><span>${esc(o.text)}</span></label>`).join('')}</div>`:`<label class="field" for="written-answer">Câu trả lời của bạn</label><textarea class="answer-input" id="written-answer" rows="${q.format==='essay_case'?9:5}" maxlength="30000" placeholder="Viết lập luận, cách làm và bằng chứng bạn sẽ kiểm tra…">${esc(a||'')}</textarea><p class="muted">Phần viết được lưu cùng rubric để chấm sau. Điểm chưa được tính tự động.</p>`}<label class="inline-check"><input id="flag-question" type="checkbox" ${current.flagged.includes(q.id)?'checked':''}>Đánh dấu xem lại</label>${current.mode==='study'?'<div class="actions"><button id="show-hint">Gợi ý</button><button id="show-answer">Kiểm tra / đối chiếu</button><button id="lookup">Tra cứu kiến thức ↗</button></div>':''}<div id="answer-feedback"></div><div class="question-bottom"><button id="previous" ${current.current_index===0?'disabled':''}>← Câu trước</button><span class="muted">${esc(q.id)}</span><button id="next" class="primary" ${current.current_index===current.questions.length-1?'disabled':''}>Câu tiếp →</button></div><span class="save-state" id="save-state" aria-live="polite"></span></section><aside class="exam-nav"><div class="panel"><h3>Danh sách câu hỏi</h3><span class="muted" id="answered-count"></span><div class="question-grid">${current.questions.map((x,i)=>`<button class="q-number ${i===current.current_index?'current':''} ${answered(x.id)?'answered':''} ${current.flagged.includes(x.id)?'flagged':''}" data-index="${i}" aria-label="Câu ${i+1}${answered(x.id)?', đã trả lời':''}${current.flagged.includes(x.id)?', đánh dấu':''}">${i+1}</button>`).join('')}</div><p class="legend">Xanh: đã trả lời · Gạch vàng: xem lại</p><button id="submit-attempt" class="primary full-width">Nộp bài</button><p class="legend">Bạn có thể đóng tab và mở lại để tiếp tục. Thời gian thi vẫn chạy.</p></div></aside></div>`;
  mainNode.querySelectorAll('input[name=answer]').forEach(el=>el.addEventListener('change',()=>{current.answers[q.id]=[...mainNode.querySelectorAll('input[name=answer]:checked')].map(x=>x.value);markDirty();updateNumber(q.id);}));
  mainNode.querySelector('#written-answer')?.addEventListener('input',e=>{current.answers[q.id]=e.target.value;markDirty();updateNumber(q.id);});
  mainNode.querySelector('#flag-question').addEventListener('change',e=>{current.flagged=e.target.checked?[...new Set([...current.flagged,q.id])]:current.flagged.filter(x=>x!==q.id);markDirty();updateNumber(q.id);});
  mainNode.querySelector('#previous').onclick=()=>move(current.current_index-1);mainNode.querySelector('#next').onclick=()=>move(current.current_index+1);
  mainNode.querySelectorAll('[data-index]').forEach(el=>el.onclick=()=>move(Number(el.dataset.index)));
  mainNode.querySelector('#submit-attempt').onclick=()=>{document.querySelector('#submit-message').textContent=`Bạn đã trả lời ${current.questions.filter(x=>answered(x.id)).length}/${current.questions.length} câu, đánh dấu ${current.flagged.length} câu.`;document.querySelector('#submit-dialog').showModal();};
  if(current.mode==='study'){
    const reveal=()=>api(`/api/exam/${current.id}/reveal`,{question_id:q.id});
    mainNode.querySelector('#show-hint').onclick=async()=>{try{const full=await reveal();mainNode.querySelector('#answer-feedback').innerHTML=`<div class="explanation"><h3>Gợi ý</h3><p>${esc(full.hint)}</p></div>`;}catch(e){notice(e.message);}};
    mainNode.querySelector('#show-answer').onclick=async()=>{try{const full=await reveal();mainNode.querySelector('#answer-feedback').innerHTML=explanation(full,current.answers[q.id]);}catch(e){notice(e.message);}};
    mainNode.querySelector('#lookup').onclick=async()=>{try{const full=await reveal();await openDrawer(full);}catch(e){notice(e.message);}};
  }
  updateStatus();tick();
}
function updateNumber(id){const i=current.questions.findIndex(x=>x.id===id),b=mainNode.querySelector(`[data-index="${i}"]`);b?.classList.toggle('answered',answered(id));b?.classList.toggle('flagged',current.flagged.includes(id));}
function move(index){if(index<0||index>=current.questions.length)return;current.current_index=index;markDirty();save().catch(()=>{});drawQuestion();mainNode.querySelector('.question-panel').scrollIntoView({block:'start'});}
export function references(q){const r=q.references;return `<div class="reference-links"><a href="#knowledge/${q.day}/${r.kb_anchor}">Mục kiến thức ↗</a>${r.slide.pages.map(p=>`<a target="_blank" rel="noopener" href="/docs/lecture/Day${String(q.day).padStart(2,'0')}.pdf#page=${p}">PDF trang ${p} ↗</a>`).join('')}<a target="_blank" rel="noopener" href="/docs/lab/${encodeURI(r.lab.repo+'/'+r.lab.file)}">File lab gốc ↗</a></div>`;}
export function explanation(q,answer){return `<div class="explanation"><h3>${q.correct_answers?`Đáp án: ${q.correct_answers.join(', ')}`:'Đáp án tham chiếu'}</h3><div class="markdown">${markdown(q.model_answer||q.explanation)}</div>${q.model_answer?`<p>${esc(q.explanation)}</p><h3>Tiêu chí đối chiếu</h3><ul>${q.rubric.key_points.map(p=>`<li>${esc(p.text)} (${Math.round(p.weight*100)}%)</li>`).join('')}</ul>`:''}${references(q)}</div>`;}
async function finish(obj){clearInterval(timer);clearTimeout(saveTimeout);current=obj;dirty=false;saveError=false;try{localStorage.removeItem(LOCAL);}catch{}document.querySelector('#submit-dialog').close();clearKnowledge();await onFinished(obj);}
export async function submit(){
  if(!current||current.status!=='active')return;
  const button=document.querySelector('#confirm-submit');button.disabled=true;
  try{await queue.catch(()=>{});const obj=await api(`/api/exam/${current.id}/submit`,snapshot());await finish(obj);}finally{button.disabled=false;}
}
document.querySelector('#cancel-submit').onclick=()=>document.querySelector('#submit-dialog').close();
document.querySelector('#confirm-submit').onclick=()=>submit().catch(e=>notice(`Chưa nộp được bài: ${e.message}`));
window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});
window.addEventListener('pagehide',()=>{if(current?.status==='active'&&dirty){try{navigator.sendBeacon(`/api/exam/${current.id}/save`,new Blob([JSON.stringify(snapshot())],{type:'application/json'}));}catch{}}});
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelector('#knowledge-drawer').classList.add('hidden');if(!current||current.status!=='active'||/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;if(e.altKey&&e.key==='ArrowRight'){e.preventDefault();move(current.current_index+1);}if(e.altKey&&e.key==='ArrowLeft'){e.preventDefault();move(current.current_index-1);}});
