import { cargar, estado, exportarJSON, calcularBase, calcularDerivados,
         calcularModsVentajas, basePueblo, nivelBase, nivelHab, chequeoTexto, slotsIdioma } from './estado.js';
import { cargarDatos } from './api.js';

document.addEventListener('DOMContentLoaded', async () => {
  const ok = cargar();
  if (!ok) { document.getElementById('hoja-error').style.display = 'block'; return; }

  const DATOS = await cargarDatos();
  const pueblo = DATOS.pueblos[estado.pueblo] || {};

  // ── IDENTIDAD ──
  set('p-nombre', estado.nombre || '—');
  set('p-pueblo', estado.pueblo || '—');
  set('p-fecha',  new Date().toLocaleDateString('es-UY'));
  set('p-id',     Math.random().toString(36).slice(2, 8).toUpperCase());

  // ── FE (círculos activos) ──
  const feCont = document.getElementById('fe-circles');
  const feLabels = ['5em','4em','1dp','2dp','3dp'];
  const feActual = estado.fe || 3;
  if (feCont) {
    [1,2,3,4,5].forEach(n => {
      const dot = document.createElement('div'); dot.className = 'fe-dot';
      const circ = document.createElement('div');
      circ.className = 'fe-dot-circle' + (n === feActual ? ' active' : '');
      circ.textContent = n;
      const sub = document.createElement('div'); sub.className = 'fe-dot-sub';
      sub.textContent = feLabels[n-1];
      dot.appendChild(circ); dot.appendChild(sub); feCont.appendChild(dot);
    });
  }

  // ── CARACTERÍSTICAS ──
  const CHARS = ['Fuerza','Agilidad','Percepción','Apariencia','Sabiduría','Inteligencia','Coraje'];
  const tbody = document.getElementById('carac-tbody');
  const d = calcularDerivados(pueblo, calcularModsVentajas());

  CHARS.forEach(c => {
    const val  = estado.caracteristicas[c] || 0;
    const dest = (pueblo.destacadas  || []).includes(c);
    const pen  = (pueblo.penalizadas || []).includes(c);
    const tag  = dest ? '★' : pen ? '↓' : '';
    const chq  = val > 0 ? val * 2 : '—';
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="carac-name">${c} <span style="color:${dest?'#5a8a4a':pen?'#a06040':'var(--muted)'};font-size:.55rem;">${tag}</span></td>
      <td><div class="carac-circle">${val||'—'}</div></td>
      <td class="carac-line">${chq}</td>
      <td class="carac-line">—</td>`;
    tbody?.appendChild(tr);
  });

  // ── DERIVADOS ──
  set('d-pv',       d.pv       || '—');
  set('d-psangre',  d.psangre  || '—');
  set('d-reaccion', d.reaccion || '—');
  set('d-esencia',  d.esencia  || 0);
  set('d-defmagia', d.defMagia ? '+' + d.defMagia : 0);
  set('d-re',       d.re);
  set('p-creencia', estado.religion ? (estado.dios && estado.dios !== estado.religion ? `${estado.dios} · ${estado.religion}` : estado.religion) : '—');
  set('p-equipo',   [d.dinero !== null ? `${d.dinero} monedas de plata.` : '', DATOS.equipamiento[estado.equipamiento] || ''].filter(Boolean).join(' ') || '—');
  set('d-rezo',     d.ptosRezo || '—');
  set('vc-cabeza',  d.vc.cabeza.vc1  + ' / ' + d.vc.cabeza.vc2);
  set('vc-pecho',   d.vc.pecho.vc1   + ' / ' + d.vc.pecho.vc2);
  set('vc-brazos',  d.vc.brazos.vc1  + ' / ' + d.vc.brazos.vc2);
  set('vc-piernas', d.vc.piernas.vc1 + ' / ' + d.vc.piernas.vc2);

  // ── ARMAS (habilidades de combate con puntos) ──
  const ARMAS_TIPOS = ['Armas de Filo de una Mano','Armas Pesadas de una Mano','Armas Pesadas de dos Manos',
    'Armas de Asta','Armas Arrojadizas','Arcos y Ballestas','Combate sin Armas','Escudos'];
  const armasTbody = document.getElementById('armas-tbody');
  const habsPuebloSet = new Set(estado.habilidadesPueblo || []);

  const armasConPts = ARMAS_TIPOS.filter(a => nivelHab(a) > 0);

  if (armasConPts.length === 0) {
    // Show 2 empty rows
    for (let i = 0; i < 2; i++) {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td style="font-family:'Cinzel',serif;font-size:.65rem;">—</td>${'<td class="bold">—</td>'.repeat(7)}`;
      armasTbody?.appendChild(tr);
    }
  } else {
    armasConPts.forEach(nombre => {
      const total   = nivelHab(nombre);
      const formula = DATOS.habilidades[nombre];
      const chq     = chequeoTexto(formula, estado.caracteristicas, total);
      const maestrias = Object.entries(estado.maestrias || {})
        .filter(([arma]) => arma === nombre).flatMap(([,ms]) => ms.map(m => m.nombre)).join(', ');
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td style="font-family:'Cinzel',serif;font-size:.65rem;font-weight:600;">${nombre}</td>
        <td class="bold">${total}</td>
        <td class="bold">${formula}</td>
        <td class="bold">${chq}</td>
        <td class="bold">—</td>
        <td class="bold">${chq}</td>
        <td class="bold">—</td>
        <td class="bold">${chq}</td>`;
      armasTbody?.appendChild(tr);
      if (maestrias) {
        const tr2 = document.createElement('tr');
        tr2.innerHTML = `<td colspan="8" style="font-size:.6rem;color:var(--muted);font-style:italic;padding-left:8px;">Maestrías: ${maestrias}</td>`;
        armasTbody?.appendChild(tr2);
      }
    });
  }

  // ── HABILIDADES ──
  const habsTbody = document.querySelector('#tbl-habs tbody');
  // Estas pueden venir gratis por otra habilidad: se muestran aparte, más abajo
  const DERIVADAS = ['Esquivar', 'Combate sin Armas', 'Conocimiento Religioso', 'Teoría de la Magia'];
  const todasConPts = Object.entries(DATOS.habilidades || {})
    .filter(([n]) => !DERIVADAS.includes(n) && nivelHab(n) > 0)
    .sort(([a], [b]) => basePueblo(b) - basePueblo(a) || a.localeCompare(b));

  todasConPts.forEach(([nombre, formula]) => {
    const esPueblo = basePueblo(nombre) > 0;
    const total = nivelHab(nombre);
    const chq   = chequeoTexto(formula, estado.caracteristicas, total);
    const espec = estado.especializaciones?.[nombre] || '—';
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="hab-star">${esPueblo ? '⭐' : ''}</td>
      <td class="hab-name">${nombre}</td>
      <td style="font-size:.6rem;color:var(--muted);font-style:italic;">${espec}</td>
      <td class="hab-val">${total}</td>
      <td style="font-size:.6rem;color:var(--muted);">${formula}</td>
      <td class="hab-chq">${chq}</td>`;
    habsTbody?.appendChild(tr);
  });

  // ── HABILIDADES DERIVADAS AUTOMÁTICAS ──
  DERIVADAS.forEach(nombre => {
    const total = nivelHab(nombre);
    if (total === 0) return;
    const formula  = DATOS.habilidades[nombre];
    const esPueblo = basePueblo(nombre) > 0;
    const esAuto   = nivelBase(nombre) > basePueblo(nombre);
    const espec    = estado.especializaciones?.[nombre];
    const tr = document.createElement('tr');
    tr.style.background = 'rgba(201,168,76,.06)';
    tr.innerHTML = `
      <td class="hab-star" style="color:#aaa">${esPueblo ? '⭐' : '◈'}</td>
      <td class="hab-name">${nombre}</td>
      <td style="font-size:.58rem;color:var(--muted);font-style:italic;">${[espec, esAuto ? '½ auto' : ''].filter(Boolean).join(' · ')}</td>
      <td class="hab-val">${total}</td>
      <td style="font-size:.6rem;color:var(--muted);">${formula}</td>
      <td class="hab-chq">${chequeoTexto(formula, estado.caracteristicas, total)}</td>`;
    habsTbody?.appendChild(tr);
  });

  const esqTotal = nivelHab('Esquivar');
  set('esq-nivel', esqTotal || '—');
  set('esq-car',   'Agilidad');
  set('esq-tot',   esqTotal ? chequeoTexto('Agilidad', estado.caracteristicas, esqTotal) : '—');

  // ── IDIOMAS ──
  const idiomasCont = document.getElementById('p-idiomas');
  if (idiomasCont) {
    const pd = DATOS.idiomasPueblo?.[estado.pueblo] || {};
    const aprendidos = slotsIdioma().filter(s => estado.idiomasElegidos?.[s.key])
      .map(s => ({ idioma: estado.idiomasElegidos[s.key], nivel: s.nivel }));
    const items = [
      ...(pd.nativos  || []).map(i => `<b>${i}</b> <em style="color:var(--muted);font-size:.6em">(nativo)</em>`),
      ...(pd.conocidos|| []).map(i => `${i} <em style="color:var(--muted);font-size:.6em">(conocido)</em>`),
      ...aprendidos.map(i => `${i.idioma} <em style="color:var(--muted);font-size:.6em">(nivel ${i.nivel})</em>`),
    ];
    idiomasCont.innerHTML = items.length ? items.join(' · ') : '—';
  }

  // ── VENTAJAS / DEFECTOS ──
  const ulV = document.getElementById('p-ventajas');
  const ulD = document.getElementById('p-defectos');
  (estado.ventajas || []).forEach(id => {
    const v = (DATOS.ventajas || []).find(x => x.id === id);
    if (v && ulV) { const li = document.createElement('li');
      const op = v.opciones?.[estado.ventajasOpc?.[id] ?? (v.opciones?.[0].carac ? -1 : 0)];
      li.textContent = v.nombre + (op ? ` (${op.efecto.toLowerCase()})` : ''); ulV.appendChild(li); }
  });
  (estado.defectos || []).forEach(id => {
    const def = (DATOS.defectos || []).find(x => x.id === id);
    if (def && ulD) { const li = document.createElement('li'); li.textContent = def.nombre; ulD.appendChild(li); }
  });

  // ── MAGIA ──
  const MAGIAS = ['Magia Blanca','Magia Negra','Magia Arcana'];
  const magiaActiva = MAGIAS.find(m => (habsPuebloSet.has(m) ? 5 : 0) + (estado.habilidades[m] || 0) > 0);
  const rezoPtsCheck = (habsPuebloSet.has('Rezo') ? 5 : 0) + (estado.habilidades['Rezo'] || 0);

  // Ocultar sección magia si no tiene
  const magiaSection = document.querySelector('.hoja-bottom > .sec-box:first-child');
  if (magiaSection && !magiaActiva) magiaSection.style.display = 'none';
  // Ocultar sección rezo si no tiene
  const rezoSection = document.querySelector('.hoja-bottom > .sec-box:last-child');
  if (rezoSection && !rezoPtsCheck) rezoSection.style.display = 'none';
  // Si ninguna tiene, ocultar el div bottom completo
  const hojaBottom = document.querySelector('.hoja-bottom');
  if (hojaBottom && !magiaActiva && !rezoPtsCheck) hojaBottom.style.display = 'none';

  if (magiaActiva) {
    const magPts  = (habsPuebloSet.has(magiaActiva) ? 5 : 0) + (estado.habilidades[magiaActiva] || 0);
    const magForm = DATOS.habilidades?.[magiaActiva] || 'Inteligencia';
    const magBase = calcularBase(magForm, estado.caracteristicas);
    const clase = DATOS.clasesMago.find(c => c.id === estado.claseMago);
    set('p-tipo-magia', magiaActiva + (clase ? ' · ' + clase.nombre : ''));
    set('mag-nivel', magPts);
    setConNota('mag-car', magBase, formatFormula(magForm));
    set('mag-tot',   magBase + magPts);
    set('mag-em',    d.esencia);
  }

  const hechTbody = document.getElementById('hechizos-tbody');
  // Índice de hechizos por nombre, para completar dificultad/disimulo en personajes
  // guardados antes de que estos campos existieran.
  const hechizosIndice = {};
  ['hechizosBlanca','hechizosNegra','hechizosArcana'].forEach(k => {
    (DATOS[k] || []).forEach(h => { hechizosIndice[k.slice(8).toLowerCase() + h.nombre] = h; });
  });
  // El mismo nombre puede existir en dos tipos de magia con textos distintos
  const propiosClase = DATOS.clasesMago.find(c => c.id === estado.claseMago)?.propios || [];
  const buscarHechizo = h => hechizosIndice[h.tipo + h.nombre] || propiosClase.find(p => p.nombre === h.nombre) || {};

  (estado.hechizos || []).forEach(h => {
    const master = buscarHechizo(h);
    const dificultad = h.dificultad ?? master.dificultad ?? '—';
    const disimulo   = h.disimulo   ?? master.disimulo   ?? '—';
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="spell-name">${h.nombre}${h.gratis ? ' <em style="font-weight:400;color:var(--muted)">(clase)</em>' : ''}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${h.nivel ?? '—'}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${h.em ?? '—'}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${dificultad}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${disimulo}</td>`;
    hechTbody?.appendChild(tr);
  });

  // ── REZO ──
  const rezoPts  = (habsPuebloSet.has('Rezo') ? 5 : 0) + (estado.habilidades['Rezo'] || 0);
  if (rezoPts > 0) {
    const rezoForm = DATOS.habilidades?.['Rezo'] || 'Sabiduría';
    const rezoBase = calcularBase(rezoForm, estado.caracteristicas);
    set('p-religion', estado.dios || estado.religion || '—');
    set('rezo-nivel', rezoPts);
    setConNota('rezo-car', rezoBase, formatFormula(rezoForm));
    set('rezo-tot',   rezoBase + rezoPts);
    set('rezo-pts',   d.ptosRezo || '—');
  }

  // ── BENDICIONES ──
  const bendCont = document.getElementById('p-bendiciones');
  if (bendCont) {
    const bends = estado.bendiciones || [];
    const allBends = DATOS.bendiciones || [];
    if (bends.length) {
      bendCont.innerHTML = bends.map(id => {
        const b = allBends.find(x => x.id === id);
        if (!b) return '';
        return `<div style="padding:3px 0;border-bottom:1px dotted #c9a84c44;">
          <div style="font-family:'Cinzel',serif;font-size:.63rem;font-weight:600;">${b.nombre} <em style="font-weight:400;color:var(--muted);font-size:.55rem;">${/^\d/.test(b.costo_rezo) ? b.costo_rezo + ' PR · ' : ''}${b.duracion}${estado.dios && b.dios !== estado.dios ? ' · ' + b.dios : ''}</em></div>
          ${b.descripcion ? `<div style="font-size:.58rem;color:var(--muted);font-style:italic;line-height:1.35;">${b.descripcion}</div>` : ''}
        </div>`;
      }).join('');
    } else bendCont.textContent = '—';
  }

  // ── MAESTRÍAS Y CANCIONES ──
  const detalles = (seccion, cont, items) => {
    if (!items.length) { document.getElementById(seccion).style.display = 'none'; return; }
    document.getElementById(cont).innerHTML = items.map(i =>
      `<div class="detalle"><b>${i.nombre}</b> <em>${i.nota}</em><p>${i.texto}</p></div>`).join('');
  };
  const maestriasUnicas = new Map();
  Object.entries(estado.maestrias || {}).forEach(([arma, ms]) => (ms || []).forEach(m =>
    maestriasUnicas.set(m.nombre, [...(maestriasUnicas.get(m.nombre) || []), arma])));
  detalles('sec-maestrias', 'p-maestrias', [...maestriasUnicas].map(([nombre, armas]) => {
    const m = DATOS.maestrias.find(x => x.nombre === nombre) || {};
    return { nombre, nota: `${m.tipo} · ${m.carac} · ${armas.join(', ')}`, texto: m.desc || '' };
  }));
  detalles('sec-hechizos', 'p-hechizos', (estado.hechizos || []).map(h => {
    const m = buscarHechizo(h);
    const previo = [m.em_texto && `EM: ${m.em_texto}.`, m.dificultad_texto && `Dificultad: ${m.dificultad_texto}.`, m.preparacion && `Preparación: ${m.preparacion}.`].filter(Boolean).join(' ');
    return { nombre: h.nombre, nota: `nivel ${h.nivel}`, texto: [previo, ...(m.texto || '').split('\n')].filter(Boolean).join('<br>') };
  }));
  detalles('sec-canciones', 'p-canciones', DATOS.canciones.filter(c => (estado.canciones || []).includes(c.nombre))
    .map(c => ({ nombre: c.nombre, nota: c.como, texto: c.descripcion })));

  // ── BOTONES ──
  document.getElementById('btn-volver')?.addEventListener('click', () => history.back());
  document.getElementById('btn-imprimir')?.addEventListener('click', () => window.print());
  document.getElementById('btn-exportar')?.addEventListener('click', exportarJSON);
});

function set(id, val) { const el = document.getElementById(id); if (el) el.textContent = val; }
function safeid(str)  { return str.replace(/[^a-zA-Z0-9]/g, '_'); }

// Muestra un valor principal grande, con una etiqueta aclaratoria chica debajo
// (por ejemplo: "7" y, más chico, "Prom. Int/Sab")
function setConNota(id, valor, nota) {
  const el = document.getElementById(id);
  if (!el) return;
  el.innerHTML = `${valor}<div style="font-size:.45rem;font-weight:400;color:var(--muted);margin-top:1px;">${nota}</div>`;
}

// Convierte fórmulas como "(Inteligencia + Sabiduría)/2" o "Inteligencia / Agilidad"
// en etiquetas cortas y legibles: "Prom. Int/Sab" o "Int/Agi"
function formatFormula(formula) {
  if (!formula) return formula;
  const ABBR = {
    'Percepción':'Perc', 'Apariencia':'Apar', 'Inteligencia':'Int',
    'Sabiduría':'Sab', 'Agilidad':'Agi', 'Fuerza':'Fue', 'Coraje':'Cor'
  };
  let out = formula;
  Object.entries(ABBR).forEach(([full, abbr]) => { out = out.split(full).join(abbr); });
  const esPromedio = /\)\s*\/\s*2/.test(out);
  out = out.replace(/[()]/g, '');
  if (esPromedio) {
    out = out.replace(/\/\s*2/, '').replace(/\+/g, '/').replace(/\s+/g, '');
    return 'Prom. ' + out;
  }
  return out.replace(/\s+/g, '');
}
