// hoja.js — escribe el personaje sobre la hoja oficial del manual (2 páginas) y arma el anexo
import { cargar, guardar, estado, exportarJSON, calcularBase, calcularDerivados, MAGIAS,
         calcularModsVentajas, basePueblo, nivelHab, chequeoTexto, slotsIdioma, IDIOMAS_HAB } from './estado.js';
import { cargarDatos } from './api.js';
import { codificar, guardarEnLista } from './guardados.js';

const ARMAS = ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos',
  'Armas de Asta', 'Armas Arrojadizas', 'Arcos y Ballestas', 'Escudos', 'Combate sin Armas'];
// Nombres que entran en el renglón de las armas
const ARMA_CORTA = { 'Armas de Filo de una Mano': 'Filo de una Mano', 'Armas Pesadas de una Mano': 'Pesadas 1 Mano',
  'Armas Pesadas de dos Manos': 'Pesadas 2 Manos', 'Armas Arrojadizas': 'Arrojadizas' };

// Renglones de la hoja (altura en unidades del fondo, ver hoja.css)
const FILAS_HAB   = [1508, 1546, 1582, 1619, 1657, 1694, 1730, 1766, 1804, 1841, 1878, 1915, 1952, 1989, 2025, 2065];
const FILAS_HECH  = [1570, 1604, 1639, 1672, 1708, 1744, 1779, 1812, 1848];
const FILAS_BEND  = [2016, 2050, 2086];
const FILAS_EQUIP = [326, 365, 407, 451, 493, 537, 578, 621, 663, 705, 748];
const FILAS_VENT  = [[1822, 310], [1863, 155], [1905, 155], [1947, 155], [1990, 155]];
const FILAS_DEF   = [2084, 2131];

document.addEventListener('DOMContentLoaded', async () => {
  if (!cargar()) { document.getElementById('hoja-error').style.display = 'block'; return; }
  const DATOS  = await cargarDatos();
  const pueblo = DATOS.pueblos[estado.pueblo] || {};
  const d      = calcularDerivados(pueblo, calcularModsVentajas());
  const p1     = document.getElementById('pagina-1');
  const p2     = document.getElementById('pagina-2');
  const buscar = (lista, id) => lista.find(x => x.id === id);

  document.getElementById('hoja').hidden = false;
  pintarFigura();
  paginaUno();
  paginaDos();
  anexo();
  conectar();
  document.title = `${estado.nombre} - Swordmasters`;   // nombre sugerido para el PDF
  await ponerCodigo();
  await document.fonts.ready;
  ajustarTextos();

  // ── PÁGINA 1 ────────────────────────────────────────────────────────────────
  function paginaUno() {
    campo(p1, 390, 245, 345, estado.nombre, { s: 40, id: 'p-nombre' });
    campo(p1, 890, 245, 340, estado.pueblo, { s: 40, id: 'p-pueblo' });
    campo(p1, 1354, 245, 85, estado.nivel, { s: 40, centro: true, id: 'p-nivel' });

    ['Fuerza', 'Agilidad', 'Percepción', 'Apariencia', 'Sabiduría', 'Inteligencia', 'Coraje'].forEach((c, i) => {
      const v = estado.caracteristicas[c] || 0;
      medio(p1, 408, 346 + i * 59.3, 54, v, { s: 40 });
      campo(p1, 490, 362 + i * 59.6, 68, v * 2, { centro: true });
    });

    medio(p1, [952, 1031, 1111, 1189, 1269][estado.fe - 1], 353, 46, '✕', { s: 46, id: 'p-fe' });
    medio(p1, 867,  533, 90, d.reaccion, { s: 46, id: 'd-reaccion' });
    medio(p1, 1031, 533, 90, d.re,       { s: 46, id: 'd-re' });
    medio(p1, 1196, 533, 90, d.esencia,  { s: 46, id: 'd-esencia' });
    medio(p1, 1359, 533, 90, d.ptosRezo, { s: 46, id: 'd-rezo' });
    medio(p1, 837,  679, 100, d.pv,      { s: 56, id: 'd-pv' });
    [['pecho', 1058, 1162, 681], ['cabeza', 1354, 1459, 681], ['brazos', 1059, 1164, 720], ['piernas', 1368, 1472, 720]]
      .forEach(([loc, x1, x2, y]) => {
        campo(p1, x1, y, 48, d.vc[loc].vc1, { centro: true, id: 'vc-' + loc + '-1' });
        campo(p1, x2, y, 48, d.vc[loc].vc2, { centro: true, id: 'vc-' + loc + '-2' });
      });

    // Las dos armas de mayor nivel van en su lugar; el resto, con las habilidades
    armasDeLaHoja().forEach((arma, i) => {
      const y = [853, 1140][i], filas = [[921, 962, 1005, 1046], [1208, 1250, 1292]][i];
      const tot = total(arma);
      campo(p1, 162, y, 204, ARMA_CORTA[arma] || arma, { s: 30, clase: 'p-arma' });
      campo(p1, 374, y, 70, nivelHab(arma), { centro: true });
      campo(p1, 452, y, 56, caracteristica(arma), { centro: true });
      campo(p1, 515, y, 58, tot, { centro: true });
      medio(p1, 698, y - 3, 68, tot, { s: 34, id: 'arma-ataque-' + i });
      medio(p1, 890, y - 3, 68, tot, { s: 34 });
      // La Especialización va en el primer renglón, antes de las maestrías
      const espec = estado.especializaciones?.[arma];
      const ms = [...(espec ? [`Especialización: ${espec}`] : []), ...(estado.maestrias?.[arma] || []).map(m => m.nombre)];
      // Si no entran una por renglón, se juntan en el último
      filas.forEach((f, k) => {
        const texto = k === filas.length - 1 ? ms.slice(k).join(', ') : ms[k];
        campo(p1, 164, f, 478, texto, { s: 29, clase: 'p-maestria' });
      });
    });

    const esq = nivelHab('Esquivar');
    if (esq) {
      campo(p1, 1030, 885, 70, esq, { centro: true });
      campo(p1, 1109, 885, 56, caracteristica('Esquivar'), { centro: true });
      campo(p1, 1172, 885, 58, total('Esquivar'), { centro: true });
      medio(p1, 1356, 880, 68, total('Esquivar'), { s: 34, id: 'd-esquivar' });
    }
    if (estado.fe >= 4) medio(p1, 1363, 1333, 46, 'I', { s: 36 });   // armadura nivel I contra daño mágico

    habilidadesDeLaHoja().slice(0, FILAS_HAB.length).forEach((h, i) => {
      const y = FILAS_HAB[i];
      campo(p1, 148, y, 322, h.texto, { s: 29, clase: 'p-hab' });
      campo(p1, 485, y, 66, nivelHab(h.nombre), { centro: true, s: 29 });
      campo(p1, 566, y, 60, caracteristica(h.nombre), { centro: true, s: 29 });
      campo(p1, 636, y, 60, total(h.nombre), { centro: true, s: 29 });
    });

    const magia = MAGIAS.find(m => nivelHab(m) > 0);
    if (magia) {
      const clase = buscar(DATOS.clasesMago, estado.claseMago);
      campo(p1, 935, 1477, 268, magia.replace('Magia ', '') + (clase ? ' · ' + clase.nombre : ''), { id: 'p-tipo-magia' });
      campo(p1, 1216, 1477, 66, nivelHab(magia), { centro: true });
      campo(p1, 1294, 1477, 56, caracteristica(magia), { centro: true });
      medio(p1, 1393, 1473, 56, total(magia), { s: 32 });
      estado.hechizos.slice(0, FILAS_HECH.length).forEach((h, i) => {
        const y = FILAS_HECH[i];
        campo(p1, 833, y, 372, h.nombre, { s: 29, clase: 'p-hechizo' });
        campo(p1, 1220, y, 61, h.nivel, { centro: true, s: 29 });
        campo(p1, 1288, y, 66, h.em, { centro: true, s: 29 });
        campo(p1, 1361, y, 65, h.dificultad, { centro: true, s: 29 });
        campo(p1, 1433, y, 57, String(h.disimulo).match(/\d+/)?.[0] ?? h.disimulo, { centro: true, s: 29 });
      });
    }

    if (nivelHab('Rezo')) {
      campo(p1, 914, 1932, 290, [estado.dios, estado.especializaciones.Rezo].filter(Boolean).join(' · '), { id: 'p-religion' });
      campo(p1, 1218, 1932, 64, nivelHab('Rezo'), { centro: true });
      campo(p1, 1296, 1932, 56, caracteristica('Rezo'), { centro: true });
      medio(p1, 1393, 1928, 56, total('Rezo'), { s: 32 });
      const bends = bendiciones();
      bends.forEach((b, i) => {
        if (i >= FILAS_BEND.length) return;
        const extra = i === FILAS_BEND.length - 1 ? bends.slice(i + 1) : [];
        campo(p1, 836, FILAS_BEND[i], 488, [b, ...extra].map(x => x.nombre).join(', '), { s: 29, clase: 'p-bendicion' });
        campo(p1, 1337, FILAS_BEND[i], 141, [b, ...extra].map(x => /^\d/.test(x.costo_rezo) ? x.costo_rezo : 'ver').join(', '), { centro: true, s: 29 });
      });
    }
  }

  // ── PÁGINA 2 ────────────────────────────────────────────────────────────────
  function paginaDos() {
    const eq = DATOS.equipamientoHoja[estado.equipamiento];
    if (eq) {
      eq.mochila.slice(0, FILAS_EQUIP.length).forEach((t, i) => campo(p2, 115, FILAS_EQUIP[i], 374, t, { clase: 'p-equipo' }));
      eq.armas.forEach((t, i) => campo(p2, 682, [318, 360, 402, 445][i], 390, t));
      eq.armadura.forEach((t, i) => campo(p2, 682, [543, 586, 628, 670][i], 390, t));
    }
    if (d.dinero !== null) medio(p2, 442, 906, 50, d.dinero, { s: 30, id: 'p-plata' });

    // Hasta 5 renglones: si hay más ventajas, se juntan en el último
    const vs = ventajas();
    FILAS_VENT.forEach(([y, x], i) => {
      const texto = (i === FILAS_VENT.length - 1 ? vs.slice(i) : vs.slice(i, i + 1)).map(v => v.titulo).join(' · ');
      campo(p2, x, y, 1440 - x, texto, { s: 34, clase: 'p-ventaja' });
    });
    defectos().forEach((v, i) => { if (FILAS_DEF[i]) campo(p2, 156, FILAS_DEF[i], 1284, v.nombre, { s: 34, clase: 'p-defecto' }); });
  }

  // ── ANEXO: lo que la hoja oficial no tiene lugar para mostrar ───────────────
  // (la religión y la clase de mago ya están en la hoja)
  function anexo() {
    document.getElementById('anexo-nombre').textContent = `${estado.nombre} · ${estado.pueblo} · Nivel ${estado.nivel}`;
    const id = DATOS.idiomasPueblo[estado.pueblo] || { nativos: [], conocidos: [] };
    const aprendidos = slotsIdioma().filter(s => estado.idiomasElegidos?.[s.key])
      .map(s => `${estado.idiomasElegidos[s.key]} (nivel ${s.nivel})`);
    seccion('Otros datos', [
      ['Idiomas', [...id.nativos.map(i => i + ' (nativo)'), ...id.conocidos.map(i => i + ' (conocido)'), ...aprendidos].join(', ')],
      ['Puntos de Sangrado', d.psangre],
      ['Puntos de Rezo', estado.especializaciones.Rezo === 'Bendecir' && d.ptosRezo && `${d.ptosRezo}, de los cuales 2 son solo para bendiciones`],
      ['Defensa Pasiva contra magia', d.defMagia && '+' + d.defMagia],
    ].filter(([, v]) => v).map(([nombre, v]) => ({ nombre, texto: [String(v)] })));

    seccion('Experiencia', (estado.subidas || []).map(s => ({
      nombre: `Nivel ${s.desde} → ${s.hasta}`,
      nota: `${s.fecha}${s.desde === 1 && s.hasta > 2 ? ` · creado en nivel ${s.hasta}` : ''}`,
      texto: [`Puntos de Experiencia: ${s.px}. ${s.guardado ? `Guarda ${s.guardado}.` : 'No guarda ninguno.'}`, s.cambios.join('. ') + (s.cambios.length ? '.' : 'Sin compras.')],
    })), 'p-experiencia');
    // La experiencia queda a la vista en el navegador, pero no sale en el PDF
    const exp = document.querySelector('#p-experiencia h2');
    if (exp) { exp.closest('section').classList.add('solo-pantalla'); exp.insertAdjacentHTML('beforeend', ' <small>(no sale en el PDF)</small>'); }
    seccion('Más habilidades', habilidadesDeLaHoja().slice(FILAS_HAB.length)
      .map(h => ({ nombre: h.texto, nota: `nivel ${nivelHab(h.nombre)} · total ${total(h.nombre)}`, texto: [] })));
    seccion('Ventajas', ventajas().map(v => ({ nombre: v.titulo, texto: [v.descripcion] })));
    seccion('Defectos', defectos().map(v => ({ nombre: v.nombre, texto: [v.descripcion] })));

    // Las de armas valen para cualquier arma; se aclara a cuál se la eligió
    seccion('Especializaciones', Object.entries(estado.especializaciones || {})
      .filter(([hab, esp]) => esp && nivelHab(hab) > 0)
      .map(([hab, esp]) => ({ nombre: esp, nota: hab,
        texto: (DATOS.especializacionesInfo?.[hab]?.[esp] || 'Ver el manual.').split('\n') })), 'p-especializaciones');

    const maestrias = new Map();
    Object.entries(estado.maestrias || {}).forEach(([arma, ms]) => ms.forEach(m =>
      maestrias.set(m.nombre, [...(maestrias.get(m.nombre) || []), arma])));
    seccion('Maestrías', [...maestrias].map(([nombre, armas]) => {
      const m = DATOS.maestrias.find(x => x.nombre === nombre);
      return { nombre, nota: `${m.tipo} · ${m.carac} · ${armas.join(', ')}`, texto: [m.desc] };
    }), 'p-maestrias');

    // El mismo nombre puede existir en dos tipos de magia con textos distintos
    const propios = buscar(DATOS.clasesMago, estado.claseMago)?.propios || [];
    const manual  = h => (DATOS['hechizos' + h.tipo[0].toUpperCase() + h.tipo.slice(1)] || []).find(x => x.nombre === h.nombre)
      || propios.find(x => x.nombre === h.nombre) || {};
    seccion('Hechizos', (estado.hechizos || []).map(h => {
      const m = manual(h);
      return { nombre: h.nombre, nota: `nivel ${h.nivel}${h.gratis ? ' · por la clase' : ''}`, texto: [
        `EM: ${m.em_texto || h.em}. Dificultad: ${m.dificultad_texto || h.dificultad}. Disimulo: ${String(h.disimulo).replace(/\.$/, '')}.`
          + (m.preparacion ? ` Preparación: ${m.preparacion}.` : ''),
        ...(m.texto || '').split('\n')] };
    }), 'p-hechizos');
    seccion('Bendiciones', bendiciones().map(b => ({ nombre: b.nombre,
      nota: b.dios === estado.dios ? '' : b.dios,
      texto: [`Puntos de Rezo: ${b.costo_rezo}. Duración: ${b.duracion}. Preparación: ${b.preparacion}. Objetivo: ${b.objetivo}.`, b.descripcion] })), 'p-bendiciones');
    seccion('Canciones', DATOS.canciones.filter(c => (estado.canciones || []).includes(c.nombre))
      .map(c => ({ nombre: c.nombre, nota: c.como, texto: [c.descripcion] })), 'p-canciones');
  }

  // ── DATOS DEL PERSONAJE ─────────────────────────────────────────────────────
  /** Las dos que van en la hoja: primero las que tienen maestrías, después las elegidas, después las de nivel gratis */
  function armasDeLaHoja() {
    const orden = a => (estado.maestrias?.[a]?.length ? 100 : 0) + (basePueblo(a) || estado.habilidades[a] ? 50 : 0) + nivelHab(a);
    return ARMAS.filter(a => nivelHab(a) > 0).sort((a, b) => orden(b) - orden(a)).slice(0, 2);
  }

  /** Habilidades con nivel que no tienen un lugar propio en la hoja. ★ = principal del pueblo */
  function habilidadesDeLaHoja() {
    const aparte = [...armasDeLaHoja(), 'Esquivar', 'Rezo', ...MAGIAS];
    return Object.keys(DATOS.habilidades).filter(h => nivelHab(h) > 0 && !aparte.includes(h))
      .sort((a, b) => basePueblo(b) - basePueblo(a) || a.localeCompare(b))
      .map(nombre => {
        const base  = IDIOMAS_HAB.includes(nombre) ? `Idioma: ${estado.idiomasElegidos?.[nombre] || '—'}` : nombre;
        const espec = estado.especializaciones?.[nombre];
        return { nombre, texto: (basePueblo(nombre) ? '★ ' : '') + base + (espec ? ` (${espec})` : '') };
      });
  }

  function total(hab) { return chequeoTexto(DATOS.habilidades[hab], estado.caracteristicas, nivelHab(hab)).replace(/ /g, ''); }

  /** Valor de la característica que usa la habilidad: "6", o "6/4" si puede ser una u otra */
  function caracteristica(hab) {
    const f = DATOS.habilidades[hab];
    if (f.startsWith('(')) return calcularBase(f, estado.caracteristicas);
    return [...new Set(f.split('/').map(c => estado.caracteristicas[c.trim()] || 0))].join('/');
  }

  function ventajas() {
    return (estado.ventajas || []).map(id => buscar(DATOS.ventajas, id)).filter(Boolean).map(v => {
      const op = v.opciones?.[estado.ventajasOpc?.[v.id] ?? (v.opciones[0].carac ? -1 : 0)];
      const detalle = v.id === 'viajero' ? estado.habViajero : op && !/^(Costo normal|Versión básica)/.test(op.efecto) && op.efecto;
      return { ...v, titulo: v.nombre + (detalle ? ` (${detalle})` : '') };
    });
  }
  function defectos()    { return (estado.defectos || []).map(id => buscar(DATOS.defectos, id)).filter(Boolean); }
  function bendiciones() { return (estado.bendiciones || []).map(id => buscar(DATOS.bendiciones, id)).filter(Boolean); }
});

// ── ESCRIBIR SOBRE LA HOJA ────────────────────────────────────────────────────
/** Texto apoyado en un renglón: x e y del renglón, w ancho disponible */
function campo(pagina, x, y, w, texto, { s = 32, centro = false, clase = '', id = '' } = {}) {
  if (texto === undefined || texto === null || texto === '') return;
  const el = document.createElement('div');
  el.className = `campo ${centro ? 'centro' : ''} ${clase}`;
  if (id) el.id = id;
  Object.entries({ x, y, w, s }).forEach(([k, v]) => el.style.setProperty('--' + k, v));
  el.textContent = texto;
  pagina.appendChild(el);
  return el;
}

/** Número dentro de un círculo o hexágono: x e y son el centro */
function medio(pagina, x, y, w, texto, op = {}) {
  campo(pagina, x - w / 2, y, w, texto, op)?.classList.add('medio');
}

/** Al pie de la página 2: con esto el creador puede volver a abrir el personaje desde el PDF */
async function ponerCodigo() {
  document.getElementById('codigo-datos').textContent = await codificar(estado);
}

/** Achica los textos que no entran en su renglón */
function ajustarTextos() {
  document.querySelectorAll('.campo').forEach(el => {
    const s = parseFloat(el.style.getPropertyValue('--s'));
    for (let n = s; el.scrollWidth > el.clientWidth + 1 && n > 12; n--) el.style.setProperty('--s', n - 1);
  });
}

function seccion(titulo, entradas, id = '') {
  if (!entradas.length) return;
  const sec = document.createElement('section');
  if (id) sec.id = id;
  const h2 = document.createElement('h2');
  h2.textContent = titulo;
  const cols = document.createElement('div');
  cols.className = 'columnas';
  entradas.forEach(e => {
    const parrafos = e.texto.filter(Boolean);
    const div = document.createElement('div');
    div.className = 'entrada' + (parrafos.join('').length < 700 ? ' corta' : '');
    const h3 = document.createElement('h3');
    h3.textContent = e.nombre + ' ';
    if (e.nota) { const n = document.createElement('small'); n.textContent = e.nota; h3.appendChild(n); }
    div.append(h3, ...parrafos.map(t => { const p = document.createElement('p'); p.textContent = t; return p; }));
    cols.appendChild(div);
  });
  sec.append(h2, cols);
  document.getElementById('anexo-cuerpo').appendChild(sec);
}

// ── BOTONES ───────────────────────────────────────────────────────────────────
function pintarFigura() {
  document.getElementById('fondo-1').src = `${document.getElementById('hoja').dataset.img}hoja-1${estado.figura === 'b' ? 'b' : 'a'}.png`;
}

function conectar() {
  document.getElementById('btn-volver').addEventListener('click', () => history.back());
  document.getElementById('btn-exportar').addEventListener('click', exportarJSON);
  document.getElementById('btn-imprimir').addEventListener('click', () => window.print());
  document.getElementById('btn-figura').addEventListener('click', () => {
    estado.figura = estado.figura === 'b' ? 'a' : 'b';   // la hoja oficial trae dos
    guardar();
    guardarEnLista();
    pintarFigura();
    ponerCodigo();
  });
  document.getElementById('chk-anexo').addEventListener('change', e => document.body.classList.toggle('sin-anexo', !e.target.checked));
}
