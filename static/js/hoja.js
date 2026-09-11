import { cargar, estado, exportarJSON, calcularBase, calcularDerivados } from './estado.js';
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
  const d = calcularDerivados(pueblo);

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
  set('d-defmagia', d.defMagia || 0);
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

  // Arma elegida como habilidad de pueblo
  const armaElegida = estado.armaElegida || '';
  const armasConPts = ARMAS_TIPOS.filter(a =>
    (habsPuebloSet.has(a) || habsPuebloSet.has('Tipo de Arma a Elegir') && a === armaElegida)
    || (estado.habilidades[a] || 0) > 0
  );

  if (armasConPts.length === 0) {
    // Show 2 empty rows
    for (let i = 0; i < 2; i++) {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td style="font-family:'Cinzel',serif;font-size:.65rem;">—</td>${'<td class="bold">—</td>'.repeat(7)}`;
      armasTbody?.appendChild(tr);
    }
  } else {
    armasConPts.forEach(nombre => {
      const pts    = (habsPuebloSet.has(nombre) || (habsPuebloSet.has('Tipo de Arma a Elegir') && nombre === armaElegida)) ? 5 : 0;
      const extra  = estado.habilidades[nombre] || 0;
      const total  = pts + extra;
      const formula = DATOS.habilidades?.[nombre] || DATOS.habilidades?.['Tipo de Arma a Elegir'] || 'Ag';
      const base   = calcularBase(formula, estado.caracteristicas);
      const chq    = total > 0 ? base + total : '—';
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

  // Esquivar
  const esquivar = 'Esquivar';
  const esqPts   = (habsPuebloSet.has(esquivar) ? 5 : 0) + (estado.habilidades[esquivar] || 0);
  const esqForm  = DATOS.habilidades?.[esquivar] || 'Agilidad';
  const esqBase  = calcularBase(esqForm, estado.caracteristicas);
  set('esq-nivel', esqPts || '—');
  set('esq-car',   esqForm);
  set('esq-tot',   esqPts > 0 ? esqBase + esqPts : '—');

  // ── HABILIDADES ──
  const habsTbody = document.querySelector('#tbl-habs tbody');
  const todasConPts = Object.entries(DATOS.habilidades || {})
    .filter(([n]) => habsPuebloSet.has(n) || (estado.habilidades[n] || 0) > 0)
    .sort(([a], [b]) => (habsPuebloSet.has(a)?0:1) - (habsPuebloSet.has(b)?0:1) || a.localeCompare(b));

  todasConPts.forEach(([nombre, formula]) => {
    const pts   = estado.habilidades[nombre] || 0;
    const esPueblo = habsPuebloSet.has(nombre) || (habsPuebloSet.has('Tipo de Arma a Elegir') && nombre === armaElegida);
    const base  = calcularBase(formula, estado.caracteristicas);
    const total = (esPueblo ? 5 : 0) + pts;
    const chq   = total > 0 ? base + total : '—';
    const espec = estado.especializaciones?.[nombre] || '—';
    let nomMostrado = nombre;
    if (nombre === 'Tipo de Arma a Elegir' && armaElegida) nomMostrado = armaElegida;
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="hab-star">${esPueblo ? '⭐' : ''}</td>
      <td class="hab-name">${nomMostrado}</td>
      <td style="font-size:.6rem;color:var(--muted);font-style:italic;">${espec}</td>
      <td class="hab-val">${total}</td>
      <td style="font-size:.6rem;color:var(--muted);">${formula}</td>
      <td class="hab-chq">${chq}</td>`;
    habsTbody?.appendChild(tr);
  });

  // ── HABILIDADES DERIVADAS AUTOMÁTICAS ──
  // Esquivar = floor(max_arma / 2) + puntos asignados
  const ARMAS_COMBAT = ['Armas de Filo de una Mano','Armas Pesadas de una Mano','Armas Pesadas de dos Manos',
    'Armas de Asta','Armas Arrojadizas','Arcos y Ballestas','Combate sin Armas'];
  const maxArmaNivel = Math.max(0, ...ARMAS_COMBAT.map(a => {
    const esPuebloArma = habsPuebloSet.has(a) || (habsPuebloSet.has('Tipo de Arma a Elegir') && a === armaElegida);
    return (esPuebloArma ? 5 : 0) + (estado.habilidades[a] || 0);
  }));
  const esqAutoBase = Math.floor(maxArmaNivel / 2);
  const esqExtra    = estado.habilidades['Esquivar'] || 0;
  const esqTotal    = esqAutoBase + esqExtra;

  // Conocimiento Religioso = floor(rezo / 2) + puntos asignados
  const rezoPtsHab    = (habsPuebloSet.has('Rezo') ? 5 : 0) + (estado.habilidades['Rezo'] || 0);
  const crAutoBase    = Math.floor(rezoPtsHab / 2);
  const crExtra       = estado.habilidades['Conocimiento Religioso'] || 0;
  const crTotal       = crAutoBase + crExtra;

  // Teoría de la Magia = floor(magia_nivel / 2) + puntos asignados
  const magiaHab      = ['Magia Blanca','Magia Negra','Magia Arcana'].find(m =>
    (habsPuebloSet.has(m) ? 5 : 0) + (estado.habilidades[m] || 0) > 0);
  const magNivel      = magiaHab ? (habsPuebloSet.has(magiaHab) ? 5 : 0) + (estado.habilidades[magiaHab] || 0) : 0;
  const tmAutoBase    = Math.floor(magNivel / 2);
  const tmExtra       = estado.habilidades['Teoría de la Magia'] || 0;
  const tmTotal       = tmAutoBase + tmExtra;

  // Add derived skills to table
  const derivadas = [
    { nombre:'Esquivar', auto: esqAutoBase, extra: esqExtra, total: esqTotal, formula: 'Agilidad' },
    ...(crAutoBase > 0 || crExtra > 0 ? [{ nombre:'Conocimiento Religioso', auto: crAutoBase, extra: crExtra, total: crTotal, formula: 'Sabiduría' }] : []),
    ...(tmAutoBase > 0 || tmExtra > 0 ? [{ nombre:'Teoría de la Magia', auto: tmAutoBase, extra: tmExtra, total: tmTotal, formula: 'Sabiduría' }] : []),
  ];

  derivadas.forEach(({ nombre, auto, extra, total, formula }) => {
    if (total === 0) return;
    const base = calcularBase(formula, estado.caracteristicas);
    const chq  = base + total;
    const tr = document.createElement('tr');
    tr.style.background = 'rgba(201,168,76,.06)';
    tr.innerHTML = `
      <td class="hab-star" style="color:#aaa">◈</td>
      <td class="hab-name">${nombre}</td>
      <td style="font-size:.58rem;color:var(--muted);font-style:italic;">${auto > 0 ? '½ auto' : ''}</td>
      <td class="hab-val">${total}</td>
      <td style="font-size:.6rem;color:var(--muted);">${formula}</td>
      <td class="hab-chq">${chq}</td>`;
    habsTbody?.appendChild(tr);
  });

  // Update Esquivar display in combat section
  set('esq-nivel', esqTotal || '—');
  set('esq-car',   'Agilidad');
  set('esq-tot',   esqTotal > 0 ? calcularBase('Agilidad', estado.caracteristicas) + esqTotal : '—');

  // ── IDIOMAS ──
  const idiomasCont = document.getElementById('p-idiomas');
  if (idiomasCont) {
    const pd = DATOS.idiomasPueblo?.[estado.pueblo] || {};
    const aprendidos = Object.values(estado.idiomasElegidos || {}).filter(Boolean);
    const items = [
      ...(pd.nativos  || []).map(i => `<b>${i}</b> <em style="color:var(--muted);font-size:.6em">(nativo)</em>`),
      ...(pd.conocidos|| []).map(i => `${i} <em style="color:var(--muted);font-size:.6em">(conocido)</em>`),
      ...aprendidos.map(i => `${i} <em style="color:var(--muted);font-size:.6em">(aprendido)</em>`),
    ];
    idiomasCont.innerHTML = items.length ? items.join(' · ') : '—';
  }

  // ── VENTAJAS / DEFECTOS ──
  const ulV = document.getElementById('p-ventajas');
  const ulD = document.getElementById('p-defectos');
  (estado.ventajas || []).forEach(id => {
    const v = (DATOS.ventajas || []).find(x => x.id === id);
    if (v && ulV) { const li = document.createElement('li'); li.textContent = v.nombre; ulV.appendChild(li); }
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
    set('p-tipo-magia', magiaActiva);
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
    (DATOS[k] || []).forEach(h => { hechizosIndice[h.nombre] = h; });
  });

  (estado.hechizos || []).forEach(h => {
    const master = hechizosIndice[h.nombre] || {};
    const dificultad = h.dificultad ?? master.dificultad ?? '—';
    const disimulo   = h.disimulo   ?? master.disimulo   ?? '—';
    const tipoKey = h.tipo === 'blanca' ? 'descBlanca' : h.tipo === 'negra' ? 'descNegra' : 'descArcana';
    const desc = (DATOS.descComunes||{})[h.nombre] || (DATOS[tipoKey]||{})[h.nombre] || '';
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="spell-name">${h.nombre}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${h.nivel ?? '—'}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${h.em ?? '—'}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${dificultad}</td>
      <td style="text-align:center;font-family:'Cinzel',serif;font-size:.65rem;">${disimulo}</td>`;
    hechTbody?.appendChild(tr);
    if (desc) {
      const tr2 = document.createElement('tr');
      tr2.innerHTML = `<td colspan="5" style="font-size:.58rem;color:var(--muted);font-style:italic;padding:0 3px 3px;">${desc}</td>`;
      hechTbody?.appendChild(tr2);
    }
  });

  // ── REZO ──
  const rezoPts  = (habsPuebloSet.has('Rezo') ? 5 : 0) + (estado.habilidades['Rezo'] || 0);
  if (rezoPts > 0) {
    const rezoForm = DATOS.habilidades?.['Rezo'] || 'Sabiduría';
    const rezoBase = calcularBase(rezoForm, estado.caracteristicas);
    set('p-religion', estado.religion || '—');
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
          <div style="font-family:'Cinzel',serif;font-size:.63rem;font-weight:600;">${b.nombre} <em style="font-weight:400;color:var(--muted);font-size:.55rem;">${b.costo_rezo} PR · ${b.duracion}</em></div>
          ${b.descripcion ? `<div style="font-size:.58rem;color:var(--muted);font-style:italic;line-height:1.35;">${b.descripcion.slice(0,120)}${b.descripcion.length>120?'…':''}</div>` : ''}
        </div>`;
      }).join('');
    } else bendCont.textContent = '—';
  }

  // ── MAESTRÍAS ──
  const maestCont = document.getElementById('p-maestrias');
  if (maestCont) {
    const maestrias = estado.maestrias || {};
    const items = Object.entries(maestrias).flatMap(([arma, mlist]) =>
      (mlist || []).map(m => `<div style="font-size:.65rem;padding:1px 0;"><span style="font-family:'Cinzel',serif;font-size:.62rem;">${m.nombre}</span> <em style="color:var(--muted);font-size:.58rem;">(${m.tipo})</em></div>`)
    );
    maestCont.innerHTML = items.length ? items.join('') : '—';
  }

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
