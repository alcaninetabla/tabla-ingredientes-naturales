/* ---------- mención de producto ---------- */
S.pm='auto';S.plW=0;
/* Datos verificados donde la mención encaja sin sugerir que el producto trata una enfermedad. Lista corta a propósito. */
const PROD_MAP={relaxdent:['K1','E10','E11','T2','K25','M26','M28'],vitalbalm:['K2','K5'],primesource:['N4']};
function prodAuto(f){if(!f||f.calc)return null;if(f.prod)return f.prod;for(const k in PROD_MAP)if(PROD_MAP[k].includes(f.id))return k;return null}
function prodFor(f){if(!f||f.calc||S.pm=='none')return null;if(S.pm=='auto')return prodAuto(f);const p=PRODUCTOS[S.pm];return p&&!(p.esp=='perro'&&f.esp=='gato')?S.pm:null}
function pmUI(){const el=$('pmH');if(!el||!S.f)return;const p=prodFor(S.f);el.textContent=S.f.calc?'':S.pm=='none'?'El guion no mencionará ningún producto.':p?`El guion mencionará ${PRODUCTOS[p].n} en una sola escena, con su aviso.`:S.pm=='auto'?'Este dato no se presta para mencionar un producto, así que el guion no llevará mención.':`${PRODUCTOS[S.pm].n} es solo para perros y este dato es de gatos: no se mencionará.`}
$('pm').onchange=e=>{S.pm=e.target.value;pmUI()};
/* ---------- plan semanal ---------- */
const PIL=[
 {d:'Lunes',n:'Perros',o:'Alcance: datos que sorprenden a quien vive con perro.',pick:f=>f.esp=='perro'&&['Sentidos','Edad','Longevidad','Razas y récords','Razas y cuidados'].includes(f.cat)},
 {d:'Martes',n:'Gatos',o:'Alcance con el público gatuno.',pick:f=>f.esp=='gato'&&!f.mito&&!f.ficha&&!['Conducta','Tóxicos y prevención','Primeros auxilios'].includes(f.cat)},
 {d:'Miércoles',n:'Comportamiento',o:'Vínculo: es el tipo de tema que más vistas y me gusta tuvo en la cuenta que analizamos.',pick:f=>f.cat=='Conducta'},
 {d:'Jueves',n:'Nutrición e ingredientes',o:'Marca: una semana un dato de nutrición, la siguiente un tema de producto o ingrediente.',pick:(f,w)=>w%2?!!f.ficha:f.cat=='Nutrición'},
 {d:'Viernes',n:'Mitos que se rompen',o:'Gancho: contradice una creencia ("No es que…").',pick:f=>!!f.mito},
 {d:'Sábado',n:'Cuidado con esto',o:'Compartidos: tóxicos y primeros auxilios, el contenido de "cuidado con esto".',pick:f=>['Tóxicos y prevención','Primeros auxilios'].includes(f.cat)},
 {d:'Domingo',n:'México, cuidados y curiosidades',o:'Guardados: contenido útil para la semana o de orgullo local.',pick:f=>['Historia y México','Cuidados'].includes(f.cat)}];
function planPool(p,w){return ALL.filter(f=>!f.calc&&p.pick(f,w)&&!S.pub[f.id]&&trust(f)[0]!='b')}
function openFact(f){select(f);const b=document.querySelector('[data-tab="st"]');if(b)b.click();window.scrollTo(0,0)}
function renderPlan(){const W=$('plW');W.innerHTML='';[0,1,2,3].forEach(w=>{const b=document.createElement('button');b.textContent='Semana '+(w+1);b.className=S.plW==w?'on':'';b.onclick=()=>{S.plW=w;renderPlan()};W.append(b)});
 const D=$('plD');D.innerHTML='';const w=S.plW;PIL.forEach(p=>{const pool=planPool(p,w),n=pool.length,card=document.createElement('div');card.className='day';const hd=document.createElement('div');const h=document.createElement('h3');h.textContent=p.d;const pn=document.createElement('div');pn.className='pn';pn.textContent=p.n;const ob=document.createElement('div');ob.className='ob';ob.textContent=p.o;hd.append(h,pn,ob);const bd=document.createElement('div');bd.className='bd';
  if(!n){const e=document.createElement('div');e.className='ob';e.textContent='Ya publicaste todos los temas de este día. Elige uno de otra categoría en el Estudio.';bd.append(e)}
  else{const main=pool[w%n],tp=document.createElement('div');tp.className='tp';tp.textContent=main.g;const mt=document.createElement('div');mt.className='meta';const add=(t,c)=>{const s=document.createElement('span');s.textContent=t;if(c)s.className=c;mt.append(s)};const[tc,tl]=trust(main);add(main.id);add(main.cat);add(tl,'pill p-'+(tc=='ok'?'ok':'w'));const pa=prodAuto(main);if(pa)add('Producto: '+PRODUCTOS[pa].n,'pill p-d');if(S.story[main.id])add('Con guion','pill p-ok');if(NARR.idx[main.id])add('Narrado','pill p-ok');
   const go=document.createElement('button');go.textContent='Abrir en el Estudio';go.onclick=()=>openFact(main);bd.append(tp,mt,go);
   const alts=[...new Set([pool[(w+4)%n],pool[(w+8)%n]])].filter(x=>x&&x!==main);if(alts.length){const al=document.createElement('div');al.className='alt';al.append('Otras opciones: ');alts.forEach((x,i)=>{const a=document.createElement('button');a.className='lk';a.textContent=x.g;a.onclick=()=>openFact(x);al.append(a)});bd.append(al)}
   const lf=document.createElement('div');lf.className='ob';lf.textContent=`Quedan ${n} temas sin publicar para este día.`;bd.append(lf)}
  card.append(hd,bd);D.append(card)});
 const T=$('plP');if(!T.rows.length)Object.values(PRODUCTOS).forEach(p=>{const r=T.insertRow();[p.n,p.esp=='perro'?'Perros':'Perros y gatos',p.cuando,p.aviso].forEach(t=>r.insertCell().textContent=t)})}
/* ---------- guion de 60 segundos con el estilo que funciona ---------- */
function storyPrompt(f){const fact={tema:f.g,categoria:f.cat,especie:f.esp,contexto:f.ctx||'',dato:f.d,matiz:f.m||'',por_que_importa:f.imp||'',creencia_falsa:f.mito?f.creencia:'',fuentes:f.src.map(s=>s.l),requiere_veterinario:!!f.vet};
 const rules=DB.rules.map(r=>`- Evita: ${r.evita}. Di: ${r.di}`).join('\n'),pid=prodFor(f),p=pid&&PRODUCTOS[pid];
 const prod=p?`

Mención de producto: agrega UNA sola escena de tipo "producto" con "producto":"${pid}", justo antes de la pregunta final. En su texto, de 12 a 22 palabras, presenta ${p.n} como un apoyo relacionado con el tema, usando solo esta información de su ficha:
- Qué es: ${p.linea}.
- Ficha: ${p.ficha}
- Aviso que debe quedar dicho con tus palabras: ${p.aviso}
No digas que cura, trata o previene enfermedades, ni que sustituye al veterinario, ni lo presentes como la solución al problema del dato. Fuera de esa escena no menciones productos ni marcas.`:`

No menciones productos ni marcas.`;
 return `Eres guionista de reels verticales (TikTok y Reels) para Alcanine Health, marca mexicana de salud para perros y gatos. Escribe el guion de UN reel explicado por escenas, en español de México, tuteando, cálido, directo y con ritmo, a partir SOLO de este ${f.ficha?'tema tomado de la ficha de un producto de la marca':'dato verificado'}:

${JSON.stringify(fact,null,1)}

Reglas de contenido (obligatorias):
- No agregues hechos, cifras, porcentajes, plazos, nombres de instituciones ni consejos que no estén en el dato. Puedes reformular, ordenar y explicar con palabras sencillas lo que el dato ya dice.
- Conserva el matiz y las advertencias. Si requiere_veterinario es true, una escena debe decir que lo revise o atienda su veterinario.
- Las cifras van tal como aparecen en el dato, escritas con números.
- Nada de dosis, medicamentos ni diagnósticos que el dato no mencione.
${rules}

Duración: el video dura cerca de 60 segundos. Escribe de 12 a 16 escenas y de 170 a 200 palabras en total, cada escena de 8 a 18 palabras.

Estructura:
1. Gancho que contradiga lo que la gente supone ("No es que…", "No lo hace por…", "Esto no es tan inofensivo como crees"), fiel al dato, sin exagerar ni mentir.
2. El porqué, paso a paso, en 3 a 5 escenas cortas.
3. El dato central, con su fuente (usa una escena "fuente").
4. El matiz, dicho con naturalidad.
5. Qué puede hacer hoy en casa quien lo ve, solo con lo que el dato permite.
6. La última escena es una pregunta fácil de contestar en comentarios (tipo "pregunta").
Usa expresiones mexicanas naturales con medida ("aguas con…", "cerquita", "a gusto").

En cada "texto" marca con asteriscos de 1 a 3 palabras clave, por ejemplo: "Todo empieza con la *placa*".

Cada escena lleva un gráfico que ilustra exactamente lo que dice esa frase. Usa al menos 6 tipos distintos y no repitas el mismo tipo en escenas seguidas:
${Object.entries(TIPOS).filter(([k])=>k!='producto').map(([k,v])=>`- ${k}: ${v}`).join('\n')}

Iconos disponibles (solo estos nombres): ${Object.keys(ICONS).join(', ')}${prod}

Portada (primer cuadro del video), fiel al dato: "arriba" de 1 a 4 palabras, "clave" de 1 a 3 palabras en MAYÚSCULAS con lo más llamativo, "abajo" de 1 a 5 palabras y "etiqueta" de 2 a 6 palabras que complete la idea.

Descripción para publicar, fiel al dato: "titulo" de 4 a 9 palabras en MAYÚSCULAS, distinto a la portada; "extra" con 1 o 2 frases que den un detalle o el matiz del dato que no cupo en el video (puede llevar 1 o 2 emojis); "guardar" que empiece con "Guarda este video y envíaselo a quien" y termine con una situación concreta y simpática; "pregunta" para comentar.

Responde solo con un JSON con esta forma:
{"portada":{"arriba":"…","clave":"…","abajo":"…","etiqueta":"…"},"descripcion":{"titulo":"…","extra":"…","guardar":"…","pregunta":"…"},"escenas":[{"texto":"…","tipo":"presentador"},{"texto":"…","tipo":"icono","icono":"…","etiqueta":"…"},{"texto":"…","tipo":"pregunta"}]}`}
