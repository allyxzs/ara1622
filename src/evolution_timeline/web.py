"""Trilingual page for ARA 1622 (EN default, PT, ES)."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1622 — Evolution Timeline</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 12% -10%,#4ade8033,transparent),radial-gradient(800px 500px at 110% 110%,#22d3ee2b,transparent),#070d16;color:#eef6ff}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbeafe;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#4ade80,#22d3ee);color:#0b1220}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#a9c3d9;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr;gap:18px;margin-top:22px}
@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35);min-width:0}
.motif{width:100%;height:auto;display:block}
.wall{position:relative;display:flex;height:230px;border-radius:20px;overflow:hidden;border:1px solid rgba(255,255,255,.25)}
.wall .band{flex:1}.wall .hot{background:linear-gradient(180deg,#ef4444,#4ade80)}
.wall .slab{background:repeating-linear-gradient(45deg,#334155 0 14px,#1e293b 14px 28px)}
.wall .cold{background:linear-gradient(180deg,#38bdf8,#1d4ed8)}
.wall .arrows{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:54px;letter-spacing:38px;color:#fff;text-shadow:0 0 18px #000}
.cellblob{position:relative;height:300px;border-radius:46% 54% 58% 42%/52% 44% 56% 48%;background:radial-gradient(circle at 35% 30%,#4ade8055,rgba(255,255,255,.06) 65%);border:3px solid #4ade80;overflow:hidden}
.cellblob .org{position:absolute;border-radius:50%;opacity:.92}
.cellblob .nucleus{left:40%;top:36%;width:74px;height:74px;background:#4ade80;box-shadow:inset 0 0 0 14px rgba(0,0,0,.25)}
.helix{max-height:320px}
.big{font-size:clamp(44px,7vw,68px);font-weight:800;line-height:1.05;overflow-wrap:anywhere}
.unit{color:#4ade80;font-size:24px;font-weight:700}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:clamp(24px,4vw,34px);display:block;overflow-wrap:anywhere}
.kpi span{color:#a9c3d9;font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;padding:12px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px;border-left:6px solid #4ade80}
.row .note{color:#a9c3d9;flex-basis:100%}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#050b13;color:#eef6ff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#4ade80,#22d3ee);color:#0b1220;cursor:pointer;margin-top:12px}
.note{color:#93aec4;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1622</strong></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="hero"></h2><svg class="motif" viewBox="0 0 640 230" role="img"><line x1="320" y1="215" x2="320" y2="120" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="320" y1="150" x2="190" y2="80" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="320" y1="150" x2="450" y2="80" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="320" y1="120" x2="255" y2="45" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="320" y1="120" x2="390" y2="45" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="190" y1="80" x2="120" y2="35" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="190" y1="80" x2="250" y2="30" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="450" y1="80" x2="520" y2="35" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><line x1="450" y1="80" x2="395" y2="30" stroke='#4ade80' stroke-width="7" stroke-linecap="round" opacity=".85"/><circle cx="120" cy="32" r="15" fill='#4ade80'/><circle cx="250" cy="26" r="12" fill='#22d3ee'/><circle cx="255" cy="42" r="13" fill='#facc15'/><circle cx="390" cy="42" r="13" fill='#4ade80'/><circle cx="395" cy="26" r="12" fill='#f472b6'/><circle cx="520" cy="32" r="15" fill='#22d3ee'/><circle cx="320" cy="108" r="11" fill='#e8f6ff'/></svg>
<p class="note" data-i18n="headline"></p>
<div class="big"><span id="headline">–</span> <span class="unit" id="headline-unit"></span></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis" id="kpis"></div>
<h2 data-i18n="details"></h2><div id="rows"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N={"en": {"title": "Evolution Timeline", "subtitle": "Four billion years on one branching tree — drop a pin and meet your neighbours in deep time.", "hero": "Branching tree of life", "headline": "Nearest milestone age", "indicators": "Indicators", "details": "Details", "try": "Try your own input", "tryhint": "Paste JSON with focus_mya (millions of years ago, 0-4600) and analyze locally.", "analyze": "Analyze", "limits": "Honest limits: Milestone ages are rounded textbook values; dating keeps improving and several origins are still debated. Natural selection is explained, not simulated here, and the timeline is a study aid, not a paleontology reference.", "ok": "Analysis updated.", "err": "Invalid JSON or input values.", "m1": "Nearest milestone", "m2": "Distance to focus", "m3": "Older milestones", "m4": "Younger milestones", "origin_life": "Origin of life", "oxygen": "Oxygen atmosphere", "eukaryotes": "Eukaryote cells", "cambrian": "Cambrian explosion", "tetrapods": "Tetrapods on land", "dinosaurs": "First dinosaurs", "birds": "First birds", "kpg": "Asteroid ends non-avian dinosaurs", "hominins": "Hominin lineage splits", "sapiens": "Homo sapiens", "precambrian": "Precambrian", "paleozoic": "Paleozoic", "mesozoic": "Mesozoic", "cenozoic": "Cenozoic"}, "pt": {"title": "Linha do Tempo da Evolução", "subtitle": "Quatro bilhões de anos numa árvore ramificada — solte um alfinete e conheça os vizinhos no tempo profundo.", "hero": "Árvore da vida ramificada", "headline": "Idade do marco mais próximo", "indicators": "Indicadores", "details": "Detalhes", "try": "Teste sua própria entrada", "tryhint": "Cole JSON com focus_mya (milhões de anos atrás, 0-4600) e analise localmente.", "analyze": "Analisar", "limits": "Limites honestos: As idades dos marcos são valores arredondados de livro-texto; as datações seguem melhorando e várias origens ainda são debatidas. A seleção natural é explicada, não simulada aqui, e a linha do tempo é apoio de estudo, não referência de paleontologia.", "ok": "Análise atualizada.", "err": "JSON ou valores de entrada inválidos.", "m1": "Marco mais próximo", "m2": "Distância ao foco", "m3": "Marcos mais antigos", "m4": "Marcos mais recentes", "origin_life": "Origem da vida", "oxygen": "Atmosfera com oxigênio", "eukaryotes": "Células eucariontes", "cambrian": "Explosão cambriana", "tetrapods": "Tetrápodes em terra", "dinosaurs": "Primeiros dinossauros", "birds": "Primeiras aves", "kpg": "Asteroide encerra dinossauros não aviários", "hominins": "Linhagem hominínea se separa", "sapiens": "Homo sapiens", "precambrian": "Pré-cambriano", "paleozoic": "Paleozoico", "mesozoic": "Mesozoico", "cenozoic": "Cenozoico"}, "es": {"title": "Línea de Tiempo de la Evolución", "subtitle": "Cuatro mil millones de años en un árbol ramificado: deja un marcador y conoce a tus vecinos en el tiempo profundo.", "hero": "Árbol de la vida ramificado", "headline": "Edad del hito más cercano", "indicators": "Indicadores", "details": "Detalles", "try": "Prueba tu propia entrada", "tryhint": "Pega JSON con focus_mya (millones de años atrás, 0-4600) y analiza localmente.", "analyze": "Analizar", "limits": "Límites honestos: Las edades de los hitos son valores redondeados de libro de texto; las dataciones siguen mejorando y varios orígenes aún se debaten. La selección natural se explica, no se simula aquí, y la línea de tiempo es apoyo de estudio, no referencia de paleontología.", "ok": "Análisis actualizado.", "err": "JSON o valores de entrada no válidos.", "m1": "Hito más cercano", "m2": "Distancia al enfoque", "m3": "Hitos más antiguos", "m4": "Hitos más recientes", "origin_life": "Origen de la vida", "oxygen": "Atmósfera con oxígeno", "eukaryotes": "Células eucariotas", "cambrian": "Explosión cámbrica", "tetrapods": "Tetrápodos en tierra", "dinosaurs": "Primeros dinosaurios", "birds": "Primeras aves", "kpg": "El asteroide acaba con los dinosaurios no avianos", "hominins": "Se separa el linaje hominino", "sapiens": "Homo sapiens", "precambrian": "Precámbrico", "paleozoic": "Paleozoico", "mesozoic": "Mesozoico", "cenozoic": "Cenozoico"}};
let lang=localStorage.getItem("ara1622-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function fmt(v){if(typeof v!=="number")return String(v);
 return v.toLocaleString(lang==="pt"?"pt-BR":lang,{maximumFractionDigits:2});}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]||e.dataset.i18n);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const t=I18N[lang];
 document.getElementById("headline").textContent=fmt(data.headline);
 document.getElementById("headline-unit").textContent=data.headline_unit||"";
 document.getElementById("kpis").innerHTML=data.metrics.map(m=>
  '<div class="kpi"><span>'+(t[m.id]||m.id)+'</span><b>'+fmt(m.value)+' <small>'+(m.unit||"")+'</small></b></div>').join("");
 document.getElementById("rows").innerHTML=data.rows.map(r=>
  '<div class="row"><strong>'+(t[r.id]||r.id)+'</strong><span>'+(r.value_key?(t[r.value_key]||r.value):fmt(r.value))+' '+(r.unit||"")+'</span>'+
  (r.note_id?'<span class="note">'+(t[r.note_id]||"")+'</span>':"")+'</div>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1622-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"focus_mya": 66},null,2);
apply();
</script></body></html>'''
