"""Trilingual robot-pet-dock page for ARA 2090 (EN default, PT, ES).

The hero is the charging dock: the pet robot asleep on its dock under a
cyan arch, battery bars filling, cable coiled beside it — care, cost and
limits made visible.
"""
import json

I18N = {
    "en": {
        "title": "Robot Pet Notebook",
        "subtitle": "A charging dock for robot pets in therapy and at home — log sessions, calm change, care burden and the limits that keep real contact real. Local, private, offline.",
        "dock": "The robot pet dock", "dockhint": "Click a notebook entry to inspect its benefit, burden, flags and notes.",
        "indicators": "Notebook indicators", "entries": "Entries", "mean": "Mean suitability",
        "calm": "Mean calm gain", "cost": "Cost / month", "cards": "Notebook entries",
        "benefit": "Benefit", "burden": "Care burden", "limit": "Limit risk", "suitability": "Suitability",
        "detail": "Selected entry", "flags": "Flags", "notes": "Notes", "noflags": "No flags raised.",
        "try": "Log your robot pets",
        "tryhint": "Paste JSON like the example ({\"entries\":[...]}) and analyze locally. Nothing leaves this machine.",
        "analyze": "Analyze",
        "limits": "Honest limits: a notebook over numbers you log. It makes no therapeutic claim and does not replace professional care, a real animal, human company or the maker's safety guidance. Calm and engagement are subjective observations.",
        "ok": "Notebook updated.", "err": "Invalid JSON or entry fields.",
        "verdict_keep": "keep", "verdict_adjust": "adjust", "verdict_reconsider": "reconsider",
        "pet_seal": "seal", "pet_cat": "cat", "pet_dog": "dog", "pet_bird": "bird", "pet_dino": "dino",
        "setting_therapy": "therapy", "setting_home": "home", "setting_school": "school", "setting_care": "care setting",
        "flag_no-calm-gain": "no calm gain logged", "flag_replaces-real-contact": "replacing real contact",
        "flag_believes-alive": "believed to be alive", "flag_records-data": "records data",
        "flag_high-maintenance": "high maintenance", "flag_high-cost": "high cost",
        "note_allergy-friendly": "allergy-friendly", "note_strong-calm-gain": "strong calm gain",
        "note_therapy-supervised": "therapy-supervised",
    },
    "pt": {
        "title": "Caderno de Pet Robô",
        "subtitle": "Uma base de recarga para pets robôs na terapia e em casa — registre sessões, mudança de calma, custo de cuidado e os limites que mantêm o contato real de verdade. Local, privado, offline.",
        "dock": "A base do pet robô", "dockhint": "Clique num registro do caderno para ver benefício, custo, alertas e notas.",
        "indicators": "Indicadores do caderno", "entries": "Registros", "mean": "Adequação média",
        "calm": "Ganho médio de calma", "cost": "Custo / mês", "cards": "Registros do caderno",
        "benefit": "Benefício", "burden": "Custo de cuidado", "limit": "Risco de limites", "suitability": "Adequação",
        "detail": "Registro selecionado", "flags": "Alertas", "notes": "Notas", "noflags": "Nenhum alerta levantado.",
        "try": "Registre seus pets robôs",
        "tryhint": "Cole JSON como o exemplo ({\"entries\":[...]}) e analise localmente. Nada sai desta máquina.",
        "analyze": "Analisar",
        "limits": "Limites honestos: um caderno sobre números que você registra. Não faz alegação terapêutica e não substitui cuidado profissional, um animal de verdade, companhia humana nem as orientações de segurança do fabricante. Calma e engajamento são observações subjetivas.",
        "ok": "Caderno atualizado.", "err": "JSON ou campos de registro inválidos.",
        "verdict_keep": "manter", "verdict_adjust": "ajustar", "verdict_reconsider": "reconsiderar",
        "pet_seal": "foca", "pet_cat": "gato", "pet_dog": "cachorro", "pet_bird": "pássaro", "pet_dino": "dinossauro",
        "setting_therapy": "terapia", "setting_home": "casa", "setting_school": "escola", "setting_care": "ambiente de cuidado",
        "flag_no-calm-gain": "sem ganho de calma registrado", "flag_replaces-real-contact": "substituindo contato real",
        "flag_believes-alive": "acreditado vivo", "flag_records-data": "grava dados",
        "flag_high-maintenance": "manutenção alta", "flag_high-cost": "custo alto",
        "note_allergy-friendly": "amigo de alérgicos", "note_strong-calm-gain": "ganho forte de calma",
        "note_therapy-supervised": "supervisionado em terapia",
    },
    "es": {
        "title": "Cuaderno de Mascota Robot",
        "subtitle": "Una base de carga para mascotas robot en terapia y en casa — registra sesiones, cambio de calma, coste de cuidado y los límites que mantienen real el contacto real. Local, privado, sin conexión.",
        "dock": "La base de la mascota robot", "dockhint": "Haz clic en un registro del cuaderno para ver beneficio, coste, alertas y notas.",
        "indicators": "Indicadores del cuaderno", "entries": "Registros", "mean": "Idoneidad media",
        "calm": "Ganancia media de calma", "cost": "Coste / mes", "cards": "Registros del cuaderno",
        "benefit": "Beneficio", "burden": "Coste de cuidado", "limit": "Riesgo de límites", "suitability": "Idoneidad",
        "detail": "Registro seleccionado", "flags": "Alertas", "notes": "Notas", "noflags": "Sin alertas.",
        "try": "Registra tus mascotas robot",
        "tryhint": "Pega JSON como el ejemplo ({\"entries\":[...]}) y analiza localmente. Nada sale de esta máquina.",
        "analyze": "Analizar",
        "limits": "Límites honestos: un cuaderno sobre números que registras. No hace ninguna afirmación terapéutica y no sustituye el cuidado profesional, un animal real, la compañía humana ni las indicaciones de seguridad del fabricante. La calma y la implicación son observaciones subjetivas.",
        "ok": "Cuaderno actualizado.", "err": "JSON o campos de registro no válidos.",
        "verdict_keep": "mantener", "verdict_adjust": "ajustar", "verdict_reconsider": "reconsiderar",
        "pet_seal": "foca", "pet_cat": "gato", "pet_dog": "perro", "pet_bird": "pájaro", "pet_dino": "dinosaurio",
        "setting_therapy": "terapia", "setting_home": "hogar", "setting_school": "escuela", "setting_care": "entorno de cuidado",
        "flag_no-calm-gain": "sin ganancia de calma registrada", "flag_replaces-real-contact": "sustituyendo contacto real",
        "flag_believes-alive": "creído vivo", "flag_records-data": "graba datos",
        "flag_high-maintenance": "mantenimiento alto", "flag_high-cost": "coste alto",
        "note_allergy-friendly": "apto para alérgicos", "note_strong-calm-gain": "fuerte ganancia de calma",
        "note_therapy-supervised": "supervisado en terapia",
    },
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 2090 — Robot Pet Notebook</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 12% -10%,#083344,transparent),radial-gradient(820px 520px at 112% 112%,#0c2a3a,transparent),#03131a;color:#cffafe}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(34,211,238,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#a5f3fc;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#22d3ee,#67e8f9);color:#083344}
h1{font-size:clamp(28px,5vw,50px);margin:18px 0 4px;line-height:1.08}.sub{color:#9fd8e4;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.05fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(236,254,255,.06);border:1px solid rgba(34,211,238,.28);border-radius:28px;padding:22px;backdrop-filter:blur(14px)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.05);border:1px solid rgba(34,211,238,.25);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#67e8f9}.kpi span{color:#9fd8e4;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.ficha{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:13px 16px;border-radius:18px;background:rgba(255,255,255,.05);margin-top:10px;cursor:pointer;border:1px solid transparent}
.ficha.sel{border-color:#22d3ee;background:rgba(34,211,238,.12)}
.ficha .big{font-size:26px;font-weight:800;color:#67e8f9}
.tag{border:1px solid rgba(34,211,238,.5);border-radius:999px;padding:3px 10px;font-size:12px;color:#a5f3fc}
.bar{height:9px;border-radius:99px;background:rgba(255,255,255,.1);overflow:hidden;margin:5px 0 12px}
.bar i{display:block;height:100%;border-radius:99px}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(34,211,238,.35);background:#04202b;color:#cffafe;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#22d3ee,#67e8f9);color:#083344;cursor:pointer;margin-top:12px}
.note{color:#8fc7d4;font-size:14px;line-height:1.55;margin-top:16px}
ul{margin:6px 0 0;padding-left:20px;line-height:1.6}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 2090 · #22d3ee</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="dock"></h2>
<svg viewBox="0 0 640 470" style="width:100%;height:auto" role="img" aria-label="robot pet dock">
<rect x="30" y="24" width="580" height="420" rx="26" fill="#052531"/>
<path d="M140 380 L140 190 Q140 70 320 70 Q500 70 500 190 L500 380" fill="none" stroke="#22d3ee" stroke-width="16" stroke-linecap="round" opacity=".9"/>
<path d="M172 380 L172 200 Q172 102 320 102 Q468 102 468 200 L468 380" fill="none" stroke="#67e8f9" stroke-width="5" opacity=".45"/>
<circle cx="320" cy="70" r="15" fill="#22d3ee"/>
<rect x="96" y="368" width="448" height="46" rx="23" fill="#0e3a4a"/>
<rect x="96" y="368" width="448" height="14" rx="7" fill="#22d3ee" opacity=".75"/>
<circle cx="150" cy="396" r="8" fill="#67e8f9"/><circle cx="490" cy="396" r="8" fill="#164e63"/>
<ellipse cx="320" cy="356" rx="150" ry="30" fill="#083344"/>
<ellipse cx="320" cy="292" rx="128" ry="84" fill="#ecfeff"/>
<path d="M232 250 Q320 196 408 250 L408 292 Q320 340 232 292 Z" fill="#cffafe"/>
<circle cx="276" cy="282" r="10" fill="#083344"/><circle cx="364" cy="282" r="10" fill="#083344"/>
<path d="M296 312 Q320 328 344 312" stroke="#0891b2" stroke-width="6" fill="none" stroke-linecap="round"/>
<ellipse cx="320" cy="300" rx="13" ry="9" fill="#22d3ee"/>
<path d="M214 318 Q168 338 176 366 Q214 360 238 340" fill="#a5f3fc"/>
<path d="M426 318 Q472 338 464 366 Q426 360 402 340" fill="#a5f3fc"/>
<path d="M252 214 L238 172 L282 196 Z" fill="#ecfeff"/><path d="M388 214 L402 172 L358 196 Z" fill="#ecfeff"/>
<path d="M256 206 L248 184 L272 198 Z" fill="#22d3ee"/><path d="M384 206 L392 184 L368 198 Z" fill="#22d3ee"/>
<g><rect x="508" y="150" width="86" height="44" rx="12" fill="#04202b" stroke="#22d3ee" stroke-width="3"/>
<rect x="518" y="160" width="14" height="24" rx="4" fill="#22d3ee"/><rect x="538" y="160" width="14" height="24" rx="4" fill="#22d3ee"/>
<rect x="558" y="160" width="14" height="24" rx="4" fill="#22d3ee"/><rect x="578" y="160" width="10" height="24" rx="4" fill="#164e63"/></g>
<path d="M500 392 Q560 420 596 392 Q624 368 592 352" fill="none" stroke="#22d3ee" stroke-width="7" stroke-linecap="round"/>
<path d="M96 150 q10 -18 26 -8 q16 -10 26 8 q8 18 -26 34 q-34 -16 -26 -34" fill="#22d3ee" opacity=".85"/>
<circle cx="110" cy="250" r="7" fill="#67e8f9"/><circle cx="530" cy="262" r="6" fill="#67e8f9"/>
<circle cx="286" cy="432" r="6" fill="#22d3ee"/><circle cx="320" cy="432" r="6" fill="#67e8f9"/><circle cx="354" cy="432" r="6" fill="#164e63"/>
</svg>
<p class="note" data-i18n="dockhint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="entries"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="mean"></span><b id="k-mean">–</b></div>
<div class="kpi"><span data-i18n="calm"></span><b id="k-calm">–</b></div>
<div class="kpi"><span data-i18n="cost"></span><b id="k-cost">–</b></div></div>
<h2 data-i18n="cards"></h2><div id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="detail"></h2><div id="detail"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script id="i18n-data" type="application/json">__I18N_JSON__</script>
<script>
const I18N=JSON.parse(document.getElementById("i18n-data").textContent);
let lang=localStorage.getItem("ara2090-lang") || "en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function bar(label,v,color){return '<div>'+label+' · <strong>'+v+'</strong></div><div class="bar"><i style="width:'+v+'%;background:'+color+'"></i></div>';}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-mean").textContent=d.meanSuitability;
 document.getElementById("k-calm").textContent=(d.meanCalmGain>0?"+":"")+d.meanCalmGain;
 document.getElementById("k-cost").textContent=d.totalMonthlyCost;
 document.getElementById("cards").innerHTML=d.entries.map((s,i)=>
  '<div class="ficha'+(i===sel?" sel":"")+'" data-i="'+i+'"><span><strong>'+s.name+'</strong><br><span class="tag">'+t["pet_"+s.petType]+'</span> <span class="tag">'+t["setting_"+s.setting]+'</span> <span class="tag">'+t["verdict_"+s.verdict]+'</span></span><span class="big">'+s.suitability+'</span></div>').join("");
 const s=d.entries[sel];
 document.getElementById("detail").innerHTML='<h3>'+s.name+' · '+t.suitability+' '+s.suitability+' · '+t["verdict_"+s.verdict]+'</h3>'
  +bar(t.benefit,s.benefitScore,"#22d3ee")+bar(t.burden,s.burdenScore,"#64748b")+bar(t.limit,s.limitRisk,"#f87171")
  +'<strong>'+t.flags+'</strong>'+(s.flags.length?'<ul>'+s.flags.map(f=>'<li>'+t["flag_"+f]+'</li>').join("")+'</ul>':'<p class="note">'+t.noflags+'</p>')
  +(s.notes.length?'<strong>'+t.notes+'</strong><ul>'+s.notes.map(n=>'<li>'+t["note_"+n]+'</li>').join("")+'</ul>':"");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara2090-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/notebook",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({entries:[{id:"X1",name:"Evening Cat",petType:"cat",setting:"home",sessionsPerWeek:5,minutesPerSession:30,engagement:7,stressBefore:6,stressAfter:4,maintenanceMinWeek:30,costMonthly:50,realContactHoursWeek:8,hasAllergy:true,believesAlive:false,recordsData:false}]},null,2);
apply();
</script></body></html>
""".replace("__I18N_JSON__", json.dumps(I18N, ensure_ascii=False))
