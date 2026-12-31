import sys
SRC, OUT, BASES, PLAN = sys.argv[1:5]
h = open(SRC, encoding='utf-8').read()
def rep(old, new, count=1):
    global h
    n = h.count(old)
    assert n == count, (n, old[:90])
    h = h.replace(old, new)

# ---------- cabecera ----------
rep('<title>Estudio Alcan</title>\n', '<title>Estudio Alcan</title>\n<meta name="claude:search" content="Estudio Alcan es un generador de reels verticales para Alcanine Health. Se elige un dato verificado sobre perros o gatos, Claude escribe el guion por escenas y la página lo anima con gráficos, subtítulos tipo karaoke, música y narración. Incluye un plan semanal de temas, temas de producto e ingrediente y la descripción lista para publicar. Estudio de video, creador de reels, TikTok.">\n')

# ---------- CSS ----------
rep("@media (max-width:1050px){",
    ".plan{display:grid;gap:10px}.day{display:grid;grid-template-columns:minmax(150px,220px) minmax(0,1fr);gap:8px 18px;background:var(--bg);border-radius:12px;padding:14px}.day h3{margin:0;font:600 22px/1.1 var(--disp)}.day .pn{color:var(--au);font-weight:700;font-size:13px;margin-top:4px}.day .ob{font-size:12.5px;color:var(--mut);margin-top:4px}.day .bd{display:grid;gap:8px;justify-items:start;min-width:0}.day .tp{font-weight:600;font-size:16px}.day .alt{font-size:12.5px;color:var(--mut)}button.lk{background:none;border:0;padding:0 6px 0 0;color:var(--au);text-decoration:underline;text-align:left;font-size:12.5px}.bases{margin:0;padding-left:18px;display:grid;gap:6px;font-size:13.5px;max-width:75ch}\n"
    "@media (max-width:700px){.day{grid-template-columns:1fr}}\n"
    "@media (max-width:1050px){")

# ---------- HTML ----------
rep('<button data-tab="st" class="on">Estudio</button><button data-tab="ru">',
    '<button data-tab="st" class="on">Estudio</button><button data-tab="pl">Plan semanal</button><button data-tab="ru">')
rep('<div id="ru" class="page" hidden>', '''<div id="pl" class="page" hidden>
 <div class="col"><h2>Plan semanal</h2><p class="hint">Un tema por día según el pilar de la semana. Solo aparecen temas sin publicar: al marcar uno como publicado, el plan pasa al siguiente.</p><div class="chips" id="plW"></div><div id="plD" class="plan"></div></div>
 <div class="col"><h2>Bases del formato</h2><ul class="bases">
  <li><b>Duración:</b> cerca de 60 segundos, de 12 a 16 escenas y de 170 a 200 palabras.</li>
  <li><b>Gancho:</b> contradice lo que la gente supone ("No es que…", "No lo hace por…"), siempre fiel al dato.</li>
  <li><b>Guion:</b> gancho, el porqué paso a paso, el dato con su fuente, el matiz, qué hacer en casa, mención de producto si aplica y pregunta final.</li>
  <li><b>Descripción:</b> título en mayúsculas, un detalle extra, "Guarda este video y envíaselo a quien…", pregunta y la lista de estudios.</li>
  <li><b>Voz:</b> la narración con la voz yaya se pide a Claude en el chat con el código del dato.</li>
  <li><b>Al publicar:</b> activa la etiqueta de contenido generado con IA.</li></ul></div>
 <div class="col"><h2>Productos: cuándo se mencionan</h2><p class="hint">La mención es una sola escena antes de la pregunta final y siempre lleva su aviso. En automático solo entra en los temas de producto y en unos pocos datos donde encaja sin sugerir que el producto trata una enfermedad; en los demás puedes elegirla a mano. Los textos vienen de las fichas de producto de Alcanine.</p><div class="tw"><table><thead><tr><th>Producto</th><th>Para</th><th>Se menciona si el dato habla de</th><th>Aviso que siempre va</th></tr></thead><tbody id="plP"></tbody></table></div></div>
</div>
<div id="ru" class="page" hidden>''')
rep('<button class="pri" id="gB">',
    '<label>Mención de producto<select id="pm"><option value="auto">Automática, si el tema se presta</option><option value="none">Sin mención</option><option value="relaxdent">RelaxDent</option><option value="vitalbalm">VitalBalm</option><option value="nutriblend">Nutriblend (perros)</option><option value="primesource">Prime Source (perros)</option></select></label><p class="hint" id="pmH"></p>\n    <button class="pri" id="gB">')
rep('<textarea id="cap" rows="5" aria-label="Descripción para publicar" readonly></textarea>',
    '<textarea id="cap" rows="8" aria-label="Descripción para publicar" readonly></textarea>\n  <p class="hint">Al publicar en TikTok o Instagram, activa la etiqueta de contenido generado con IA.</p>')
rep("Claude escribe el guion por escenas con este dato, elige los gráficos y arma el video con subtítulos.",
    "Claude escribe un guion de unos 60 segundos con este dato, elige los gráficos, arma el video con subtítulos y redacta la descripción.")

# ---------- datos: temas de producto ----------
rep("const ALL=[CAL,...DB.myths,...DB.facts];", open(BASES, encoding='utf-8').read() + "const ALL=[CAL,...DB.myths,...DB.facts,...PRODF];")
rep("const trust=f=>{", "const trust=f=>{if(f.ficha)return['ok','Ficha de producto'];")
rep("'Nutrición','Tóxicos y prevención'];\nfunct", "'Nutrición','Tóxicos y prevención','Productos e ingredientes'];\nfunct")
rep("+msgs[t]+(ed?", "+(f.ficha?'Tema de producto: el texto viene de la ficha de Alcanine, no de un estudio independiente. Conserva el aviso en pantalla.':msgs[t])+(ed?")

# ---------- pestañas ----------
rep("['st','ru','bi'].forEach(i=>$(i).hidden=i!=b.dataset.tab)", "['st','pl','ru','bi'].forEach(i=>$(i).hidden=i!=b.dataset.tab);if(b.dataset.tab=='pl')renderPlan()")

# ---------- descripción con el formato nuevo ----------
rep("function caption(){const f=cur();const tags=f.esp=='gato'?'#gatos #datoscuriosos':f.esp=='perro'?'#perros #datoscuriosos':'#perros #gatos #datoscuriosos';",
    "function caption(){const f=cur();const tags=f.esp=='gato'?'#gatos #datoscuriosos':f.esp=='perro'?'#perros #datoscuriosos':'#perros #gatos #datoscuriosos';"
    "const st=S.story[S.f.id];if(st&&st.desc&&st.desc.titulo&&S.tpl=='historia'){const d=st.desc,ps=st.escenas.find(e=>e.tipo=='producto'&&PRODUCTOS[e.producto]),p=ps&&PRODUCTOS[ps.producto];"
    "$('cap').value=`${d.titulo} 👇\\n\\n${d.extra}\\n\\n📌 ${d.guardar}\\n\\n${d.pregunta}\\n\\n📖 ${f.ficha?'Información':'Estudios'}:\\n${f.src.map(s=>'- '+s.l).join('\\n')}${p&&!f.ficha?`\\n\\n🐾 ${p.n}: ${p.linea}. ${p.aviso} ${p.url}`:f.ficha&&p?`\\n\\n🐾 ${p.aviso} ${p.url}`:''}\\n\\n${tags} #mascotas #AlcanineHealth #4ForLife`;return}")
rep("$('tpl').onchange=e=>{S.tpl=e.target.value;S.t=0;build();auStart()};", "$('tpl').onchange=e=>{S.tpl=e.target.value;S.t=0;build();auStart();caption()};")
rep("if(S.f.id==id){build();storyUI()}", "if(S.f.id==id){build();storyUI();caption()}")

# ---------- guion: quitar el prompt viejo, tipo producto y limpieza ----------
a = h.index("function storyPrompt(f){"); b = h.index("function cleanStory(o,f){")
h = h[:a] + h[b:]
rep("pregunta:'{} Burbuja de comentario. Solo para la última escena.'};", "pregunta:'{} Burbuja de comentario. Solo para la última escena.',producto:'{producto} Presenta un producto de Alcanine.'};")
rep("const TIPO_N={presentador:'Presentador (acercamiento)',", "const TIPO_N={producto:'Producto Alcanine',presentador:'Presentador (acercamiento)',")
rep("o.escenas.slice(0,14)", "o.escenas.slice(0,18)")
rep("if(ti=='fuente'){const nm=", "if(ti=='producto'){e.producto=PRODUCTOS[s.producto]?s.producto:pf;if(!pf||!e.producto)return null}\n  if(ti=='fuente'){const nm=")
rep("return e}).filter(e=>e.texto);", "return e}).filter(e=>e&&e.texto);")
rep("function cleanStory(o,f){", "function cleanStory(o,f){const pf=prodFor(f),pp=pf&&PRODUCTOS[pf];")
rep("const base=[f.g,f.ctx,f.d,f.m,f.imp,f.creencia].join(' '),", "const d0=o.descripcion||{},desc={titulo:str(d0.titulo,90).toUpperCase(),extra:str(d0.extra,320),guardar:str(d0.guardar,200),pregunta:str(d0.pregunta,160)};\n const base=[f.g,f.ctx,f.d,f.m,f.imp,f.creencia,pp?pp.ficha+' '+pp.aviso+' '+pp.linea:''].join(' '),")
rep("Object.values(portada).forEach(scan);", "Object.values(portada).forEach(scan);Object.values(desc).forEach(scan);")
rep("return{portada,escenas:esc,warn:", "return{portada,desc,escenas:esc,warn:")
# dibujo y maquetación de la escena de producto
rep("if(c.tipo=='alerta')o.aviso=", "if(c.tipo=='producto'){const p=PRODUCTOS[c.producto];if(p)o.linea=fitC(p.linea,mb,860,170,46,32)}if(c.tipo=='alerta')o.aviso=")
rep(" if(t=='pregunta'){const s=pop(0);",
    " if(t=='producto'){const p=PRODUCTOS[c.producto];if(p){const s=pop(0);ic(p.ic,540,540+fy,1.8*s);pill('ALCANINE HEALTH',540,690,32,'#204E40','#D8BC7E');let z=118;X.font=`600 ${z}px Play`;while(X.measureText(p.n).width>900&&z>60){z-=6;X.font=`600 ${z}px Play`}X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=12;X.strokeStyle='rgba(8,24,19,.9)';X.strokeText(p.n,540,800);X.fillStyle='#F2C166';X.fillText(p.n,540,800);X.textAlign='left';if(L.linea&&lt>.3)wordsC(L.linea,880,'#FFFFFF');if(lt>.6)pill(p.url,540,880+(L.linea?L.linea.h:0)+50,36,'#F2C166','#14332A')}}\n"
    " if(t=='pregunta'){const s=pop(0);")
rep("function storyUI(){const f=S.f;if(!f)return;narrUI();", "function storyUI(){const f=S.f;if(!f)return;narrUI();pmUI();")

# ---------- módulo nuevo y estado al recargar ----------
rep("/* ---------- arranque ---------- */", open(PLAN, encoding='utf-8').read() + "\n/* ---------- arranque ---------- */")
rep("select(ALL.find(f=>f.id=='S9')||ALL[0]);window.__ready=true;",
    "const go=d=>{d=d||{};try{if(d.edits)Object.assign(S.edits,d.edits);if(d.tpl&&$('tpl').querySelector(`[value=\"${d.tpl}\"]`)){S.tpl=d.tpl;$('tpl').value=d.tpl}if(d.pm&&(d.pm=='auto'||d.pm=='none'||PRODUCTOS[d.pm])){S.pm=d.pm;$('pm').value=d.pm}}catch(e){}select(ALL.find(f=>f.id==(d.id||'S9'))||ALL[0])};"
    "const hot=window.claude&&window.claude.hot;try{hot&&hot.snapshot&&hot.snapshot(()=>({id:S.f&&S.f.id,edits:S.edits,tpl:S.tpl,pm:S.pm}))}catch(e){}"
    "if(hot&&hot.ready)hot.ready(go);else go(hot&&hot.data);window.__ready=true;")
open(OUT, 'w', encoding='utf-8').write(h)
print('ok', len(h))
