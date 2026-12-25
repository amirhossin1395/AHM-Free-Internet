const list=document.querySelector("#gateway-list");
const message=document.querySelector("#message");
const form=document.querySelector("#gateway-form");
async function api(url,options={}){const r=await fetch(url,{...options,headers:{"Content-Type":"application/json",...(options.headers||{})}});const d=await r.json();if(!r.ok)throw new Error(d.error||"خطا در ارتباط با برنامه");return d;}
function esc(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
async function refresh(){try{const d=await api("/api/gateways");const rows=d.gateways.filter(g=>g.active);if(!rows.length){list.innerHTML='<p class="empty">هنوز Gateway داوطلبانه‌ای ثبت نشده است.</p>';return;}
list.innerHTML=rows.map(g=>'<article class="gateway"><span class="dot"></span><div class="gateway-info"><strong>'+esc(g.name)+'</strong><small>'+esc(g.device_type)+' · '+esc(g.connection_type)+' · حداکثر '+g.max_mbps+' Mbps · بدون عبور ترافیک در نسخه فعلی</small></div><button class="stop" type="button" data-stop="'+esc(g.id)+'">توقف</button></article>').join("");
}catch(e){list.innerHTML='<p class="empty">ارتباط با سرویس برقرار نشد.</p>';message.textContent=e.message;}}
form.addEventListener("submit",async e=>{e.preventDefault();message.textContent="در حال ثبت Gateway...";const p={name:document.querySelector("#gateway-name").value.trim(),max_mbps:Number(document.querySelector("#bandwidth").value),device_type:document.querySelector("#device-type").value,connection_type:document.querySelector("#connection-type").value,consent:document.querySelector("#consent").checked};
try{const d=await api("/api/gateways",{method:"POST",body:JSON.stringify(p)});message.textContent=d.notice;form.reset();document.querySelector("#bandwidth").value=5;await refresh();}catch(err){message.textContent=err.message;}});
list.addEventListener("click",async e=>{const b=e.target.closest("[data-stop]");if(!b)return;b.disabled=true;try{await api("/api/gateways/"+encodeURIComponent(b.dataset.stop),{method:"DELETE"});message.textContent="ثبت اشتراک‌گذاری این Gateway متوقف شد.";await refresh();}catch(err){message.textContent=err.message;b.disabled=false;}});
document.querySelector("#refresh").addEventListener("click",refresh);refresh();
