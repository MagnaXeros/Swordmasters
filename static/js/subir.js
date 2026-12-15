// subir.js — subida de nivel (capítulo 14 del manual): de a un nivel, o varios juntos para crear un personaje más alto
import { cargarDatos } from './api.js';
import { estado, guardar, cargar, tablaCarac, nivelHab, costoTramo, chequeoTexto, calcularDerivados, calcularModsVentajas,
         calcularPuntosCultura, slotsIdioma, dificultadDe, MAGIAS, ARMA_PUEBLO, IDIOMAS_HAB } from './estado.js';
import { iniciarGuardados, guardarEnLista } from './guardados.js';

const ARMAS = ['Arcos y Ballestas', 'Armas Arrojadizas', 'Armas de Asta', 'Armas de Filo de una Mano',
  'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas', 'Escudos'];
const CAMBIA = ['nivel', 'px', 'pxAprendiz', 'pvComprados', 'culturaGuardada', 'caracteristicas', 'habilidades', 'especializaciones',
  'idiomasElegidos', 'hechizos', 'maestrias', 'canciones', 'bendiciones'];   // lo que toca una subida
const copia = x => JSON.parse(JSON.stringify(x));
const $ = id => document.getElementById(id);

let DATOS, pueblo, mods;
let antes;          // valores de CAMBIA antes de esta subida
let meta = null;    // nivel al que se va
let compra;         // lo elegido hasta ahora; `estado` siempre es antes + compra

document.addEventListener('DOMContentLoaded', async () => {
  if (!cargar() || !estado.pueblo) { window.location.replace('/'); return; }
  DATOS  = await cargarDatos();
  pueblo = DATOS.pueblos[estado.pueblo];
  mods   = calcularModsVentajas();
  if (!estado.id) { guardarEnLista(); guardar(); }   // vino de un PDF o un JSON
  antes = tomarValores();
  iniciarGuardados(DATOS, hayCompras);
  $('btn-cancelar').addEventListener('click', () => elegirMeta(meta));
  $('btn-confirmar').addEventListener('click', confirmar);
  dibujarFicha();
});
window.addEventListener('pageshow', e => { if (e.persisted) window.location.reload(); });

const tomarValores = () => copia(Object.fromEntries(CAMBIA.map(k => [k, estado[k]])));
const nivelMax     = () => Math.max(...Object.keys(DATOS.niveles).map(Number));

// ── FICHA: nivel actual, a cuál subir e historial ─────────────────────────────
function dibujarFicha() {
  const ficha = $('ficha');
  ficha.innerHTML = `<div class="card-title"></div><div id="ficha-subir"></div><div id="ficha-historial"></div>
    <div class="nav-row"></div>`;
  ficha.querySelector('.card-title').textContent = `${estado.nombre || 'Sin nombre'} · ${estado.pueblo} · Nivel ${antes.nivel}`;

  const subir = $('ficha-subir');
  if (antes.nivel >= nivelMax()) {
    subir.innerHTML = `<p>Por ahora la app llega hasta el nivel ${nivelMax()}.</p>`;
  } else {
    subir.innerHTML = `<p style="margin-bottom:8px">¿Hasta qué nivel te autorizó tu director?</p><div class="elegir-lista"></div>`;
    for (let n = antes.nivel + 1; n <= nivelMax(); n++) {
      subir.lastChild.appendChild(boton(`Nivel ${n}`, n === meta, () => {
        if (n !== meta && (!hayCompras() || confirm('Se borra lo que elegiste hasta ahora. ¿Seguimos?'))) elegirMeta(n);
      }, n === antes.nivel + 1 ? 'el siguiente' : 'todo junto'));
    }
  }

  const ultimas = estado.subidas || [];
  if (ultimas.length) {
    const hist = $('ficha-historial');
    hist.innerHTML = '<div class="sub-titulo">Historial</div><ul class="version-lista"></ul>';
    ultimas.forEach(s => {
      const li = document.createElement('li');
      li.textContent = `Nivel ${s.desde} → ${s.hasta} (${s.fecha}): ${s.cambios.join(', ') || 'sin compras'}${s.guardado ? `. Guarda ${s.guardado}` : ''}`;
      hist.lastChild.appendChild(li);
    });
  }

  const nav = ficha.querySelector('.nav-row');
  const izq = document.createElement('button');
  izq.className = 'btn btn-outline';
  if (ultimas.length) {
    const s = ultimas.at(-1);
    izq.id = 'btn-deshacer';
    izq.textContent = `Deshacer y volver al nivel ${s.desde}`;
    izq.addEventListener('click', () => deshacer(s));
  } else {
    izq.textContent = '← Volver al creador';
    izq.addEventListener('click', () => { if (!hayCompras() || confirm('Se pierde lo que elegiste acá. ¿Seguimos?')) window.location.href = '/'; });
  }
  const hoja = document.createElement('button');
  hoja.className = 'btn btn-primary';
  hoja.id = 'btn-hoja';
  hoja.textContent = 'Ver hoja de personaje →';
  hoja.addEventListener('click', () => { if (!hayCompras() || confirm('Todavía no confirmaste la subida y se pierde. ¿Seguimos?')) window.location.href = '/hoja'; });
  nav.append(izq, hoja);
}

function deshacer(s) {
  if (!confirm(`Se borra la subida del nivel ${s.desde} al ${s.hasta}, con todo lo que compraste. ¿Seguimos?`)) return;
  Object.assign(estado, copia(s.antes));
  estado.subidas = estado.subidas.slice(0, -1);
  guardarEnLista();
  guardar();
  window.location.href = '/';   // con nivel 1 queda en el creador; si no, vuelve acá
}

// ── COMPRA ────────────────────────────────────────────────────────────────────
function elegirMeta(n) {
  meta = n;
  compra = { caracteristicas: {}, habilidades: {}, especializaciones: {}, idiomas: {}, pv: 0, maestrias: {}, canciones: [],
             bendiciones: [...(antes.bendiciones || [])] };
  $('compras').hidden = false;
  dibujarFicha();
  actualizar();
}

const niveles = () => Array.from({ length: meta - antes.nivel }, (_, i) => DATOS.niveles[antes.nivel + 1 + i]);
const suma    = (lista, f) => lista.reduce((a, x) => a + f(x), 0);

/** Deja en `estado` el personaje como quedaría con lo comprado */
function aplicar() {
  Object.assign(estado, copia(antes));
  estado.nivel = meta;
  Object.entries(compra.caracteristicas).forEach(([c, n]) => { estado.caracteristicas[c] += n; });
  Object.entries(compra.habilidades).forEach(([h, n]) => { estado.habilidades[h] = (estado.habilidades[h] || 0) + n; });
  Object.assign(estado.especializaciones, compra.especializaciones);
  Object.assign(estado.idiomasElegidos, compra.idiomas);
  estado.pvComprados += compra.pv * 2;
  Object.entries(compra.maestrias).forEach(([a, ms]) => { estado.maestrias[a] = [...(estado.maestrias[a] || []), ...ms]; });
  estado.canciones   = [...(estado.canciones || []), ...compra.canciones];
  estado.bendiciones = [...compra.bendiciones];
  // La Dificultad de los hechizos arcanos depende de otras habilidades
  estado.hechizos.forEach(h => {
    const m = (DATOS['hechizos' + h.tipo[0].toUpperCase() + h.tipo.slice(1)] || []).find(x => x.nombre === h.nombre);
    if (m?.habilidad) h.dificultad = dificultadDe(m);
  });
}

/** Cuentas de la compra actual, con `estado` ya aplicado */
function cuentas() {
  const ns = niveles();
  const c = { total: antes.px + suma(ns, n => n.px), caracMax: suma(ns, n => n.carac), habMax: 6 * ns.length, pvMax: 4 * ns.length };
  c.aprendiz = antes.pxAprendiz + (estado.ventajas.includes('buen_aprendiz') ? Math.floor(meta / 2) - Math.floor(antes.nivel / 2) : 0);
  c.carac = suma(Object.entries(compra.caracteristicas), ([nombre, n]) => {
    const t = tablaCarac(nombre, pueblo), v = estado.caracteristicas[nombre];
    return t[v] - t[v - n];
  });

  // Subir Sabiduría da Puntos de Cultura, que pagan primero las habilidades de conocimiento
  const cult = s => calcularPuntosCultura(s, pueblo.cultura_especial);
  c.cultura = antes.culturaGuardada + cult(estado.caracteristicas.Sabiduría) - cult(antes.caracteristicas.Sabiduría);
  c.culturaLibre = c.cultura;
  c.hab = 0; c.habNuevas = 0;
  Object.entries(compra.habilidades).forEach(([h, n]) => {
    const fin = nivelHab(h);
    for (let v = fin - n + 1; v <= fin; v++) {
      const p = costoTramo(h, v - 1, v);
      if (DATOS.habilidadesCultura.includes(h) && p <= c.culturaLibre) c.culturaLibre -= p;
      else if (v === 1) c.habNuevas += 2;   // una habilidad nueva cuesta 2 y arranca en 1
      else c.hab += p;
    }
  });
  c.espec  = suma(Object.keys(compra.especializaciones), costoEspec);
  const enHabs = c.hab + c.habNuevas + c.espec;
  c.aprendizLibre = Math.max(0, c.aprendiz - enHabs);   // los de Buen Aprendiz se usan primero
  c.gasto  = c.carac * 2 + enHabs + compra.pv;
  c.libres = c.total - (c.gasto - (c.aprendiz - c.aprendizLibre));
  return c;
}

const vale = c => c.libres >= 0 && c.carac <= c.caracMax && c.hab <= c.habMax && compra.pv <= c.pvMax && c.culturaLibre >= 0;

/** Prueba un cambio: devuelve las cuentas si se puede hacer, o null. No deja nada modificado */
function probar(cambio) {
  const original = copia(compra);
  cambio(compra);
  aplicar();
  const c = cuentas();
  compra = original;
  aplicar();
  return vale(c) ? c : null;
}

const hayCompras = () => !!compra && (cuentas().gasto > 0 || compra.canciones.length > 0 || Object.keys(compra.maestrias).length > 0
  || Object.values(compra.habilidades).some(Boolean) || compra.bendiciones.join() !== (antes.bendiciones || []).join());

// ── TOPES ─────────────────────────────────────────────────────────────────────
function topeCarac(nombre) {
  if (nombre === caracLegendaria()) return 10;
  const destacada = (pueblo.destacadas || []).includes(nombre);
  if (meta >= 5 && destacada) return 10;
  return meta >= 4 || destacada ? 9 : 8;
}
const caracLegendaria = () => estado.ventajas.includes('carac_legendaria')
  ? DATOS.ventajas.find(v => v.id === 'carac_legendaria').opciones[estado.ventajasOpc.carac_legendaria]?.carac : null;

/** 8 es solo el tope al crear, y desde el nivel 5 se llega a 10 */
function topeHab(nombre) {
  let tope = meta >= 5 ? 10 : 9;
  if (MAGIAS.includes(nombre)) tope = Math.min(tope, pueblo.magia_max ?? tope);
  if (pueblo.arma_alta_unica && ARMAS.includes(nombre) && ARMAS.some(a => a !== nombre && nivelHab(a) >= 8)) tope = 7;
  return tope;
}

/** Por qué no se puede aprender una habilidad que no tiene, o '' */
function habBloqueada(nombre) {
  if (nivelHab(nombre) > 0) return '';
  const activa = [...MAGIAS, 'Rezo'].find(m => nivelHab(m) > 0);
  if ([...MAGIAS, 'Rezo'].includes(nombre) && activa) return `no es compatible con ${activa}`;
  const i = IDIOMAS_HAB.indexOf(nombre);
  return i > 0 && nivelHab(IDIOMAS_HAB[i - 1]) === 0 ? `primero ${IDIOMAS_HAB[i - 1]}` : '';
}

function esDelPueblo(hab) {
  if (pueblo.habilidades_pueblo.includes(hab) || (hab === 'Música' && estado.ventajas.includes('alma_ceotana'))) return true;
  const tipos = { sin_pesadas: DATOS.tiposArmaSinPesadas, sin_arcos: DATOS.tiposArmaSinArcos }[pueblo.tipos_arma_disponibles] || DATOS.tiposArma;
  return pueblo.habilidades_pueblo.includes(ARMA_PUEBLO) && tipos.includes(hab);
}
const costoEspec = hab => (esDelPueblo(hab) ? 2 : 3) - (estado.ventajas.includes('dedicado') ? 1 : 0);

// ── DIBUJO ────────────────────────────────────────────────────────────────────
function actualizar() {
  aplicar();
  podar();
  const c = cuentas();
  $('px-barra').innerHTML = `<span>Puntos de Experiencia: <b id="px-libres">${c.libres}</b> libres de ${c.total}</span>
    ${c.aprendiz ? `<span id="px-aprendiz">Buen Aprendiz: ${c.aprendizLibre} libres de ${c.aprendiz} (solo habilidades y Especializaciones)</span>` : ''}
    ${c.caracMax ? `<span>Características: ${c.carac} de ${c.caracMax} puntos</span>` : ''}
    <span>Habilidades: ${c.hab} de ${c.habMax} puntos</span>
    ${c.cultura ? `<span>Cultura: ${c.culturaLibre} libres de ${c.cultura}</span>` : ''}`;
  const foco = document.activeElement?.dataset?.foco;
  $('secciones').replaceChildren(...[loQueGana(c), caracteristicas(c), habilidades(), especializaciones(), vida(c), maestrias(), canciones(), bendiciones()].filter(Boolean));
  if (foco) document.querySelector(`[data-foco="${CSS.escape(foco)}"]`)?.focus({ preventScroll: true });
  $('btn-confirmar').textContent = `Confirmar nivel ${meta}${c.libres ? ` y guardar ${c.libres} punto${c.libres > 1 ? 's' : ''}` : ''}`;
}

/** Saca lo que dejó de corresponder al bajar una habilidad */
function podar() {
  const n = JSON.stringify(compra);
  Object.keys(compra.especializaciones).forEach(h => { if (nivelHab(h) < 5) delete compra.especializaciones[h]; });
  const slots = slotsIdioma().map(s => s.key);
  Object.keys(compra.idiomas).forEach(k => { if (!slots.includes(k)) delete compra.idiomas[k]; });
  Object.keys(compra.maestrias).forEach(a => { if (nivelHab(a) < 7) delete compra.maestrias[a]; });
  aplicar();
  while (Object.keys(compra.maestrias).length && !entranMaestrias(estado.maestrias)) {
    const a = Object.keys(compra.maestrias).at(-1);
    compra.maestrias[a].pop();
    if (!compra.maestrias[a].length) delete compra.maestrias[a];
    aplicar();
  }
  compra.canciones = compra.canciones.filter(x => DATOS.canciones.find(m => m.nombre === x).minimo <= nivelHab('Música'))
    .slice(0, Math.max(0, maxCanciones() - (antes.canciones || []).length));
  while (compra.bendiciones.length > maxBendiciones(compra.bendiciones)) compra.bendiciones.pop();
  if (JSON.stringify(compra) !== n) aplicar();
}

function tarjeta(titulo, nota = '') {
  const div = document.createElement('div');
  div.className = 'card';
  div.innerHTML = `<div class="card-title">${titulo}</div>${nota ? `<p class="dios-ayuda">${nota}</p>` : ''}`;
  return div;
}

function boton(texto, elegido, accion, detalle = '') {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'dios-btn' + (elegido ? ' selected' : '');
  b.setAttribute('aria-pressed', !!elegido);
  b.dataset.foco = 'op ' + texto;
  b.textContent = texto;
  if (detalle) { const s = document.createElement('small'); s.textContent = detalle; b.appendChild(s); }
  b.addEventListener('click', accion);
  return b;
}

/** Renglón con − y +. Al sumar se prueba antes si alcanza */
function renglon({ nombre, valor, costo, cambiada, menos, mas, puedeMas }) {
  const div = document.createElement('div');
  div.className = 'compra' + (cambiada ? ' cambiada' : '');
  div.dataset.compra = nombre;
  div.innerHTML = `<span class="nombre">${nombre}</span><span class="costo">${costo}</span>
    <button type="button" data-foco="menos ${nombre}" aria-label="Bajar ${nombre}" ${cambiada ? '' : 'disabled'}>−</button>
    <span class="valor">${valor}</span>
    <button type="button" data-foco="mas ${nombre}" aria-label="Subir ${nombre}" ${puedeMas ? '' : 'disabled'}>+</button>`;
  const [bMenos, bMas] = div.querySelectorAll('button');
  bMenos.addEventListener('click', () => { menos(); actualizar(); });
  bMas.addEventListener('click', () => { mas(); actualizar(); });
  return div;
}

function loQueGana(c) {
  const ahora = calcularDerivados(pueblo, mods);
  const compraActual = compra;
  Object.assign(estado, copia(antes));
  const previo = calcularDerivados(pueblo, mods);
  compra = compraActual; aplicar();
  const t = tarjeta(`Del nivel ${antes.nivel} al ${meta}`);
  const fila = (n, a, b) => a === b ? '' : `<div class="derivado-item"><div class="derivado-label">${n}</div><div class="derivado-val">${a} → ${b}</div></div>`;
  t.insertAdjacentHTML('beforeend', `<div class="derivados-grid" id="derivados">
    ${fila('Puntos de Experiencia', antes.px, c.total)}${fila('Reserva de Experiencia', previo.re, ahora.re)}
    ${fila('Esencia Mágica', previo.esencia, ahora.esencia)}${fila('Puntos de Rezo', previo.ptosRezo, ahora.ptosRezo)}
    ${fila('Puntos de Vida', previo.pv, ahora.pv)}${fila('Reacción', previo.reaccion, ahora.reaccion)}</div>`);
  const extra = [];
  if (meta >= 3 && antes.nivel < 3) extra.push('+1 Punto de Maestrías.');
  if (MAGIAS.some(m => nivelHab(m) > 0)) extra.push('Subir Magia no da hechizos nuevos: se aprenden en la historia, con libros, pergaminos o un maestro.');
  extra.push('Los Puntos de Experiencia que no gastes quedan guardados.');
  t.insertAdjacentHTML('beforeend', `<p class="dios-ayuda" style="margin-top:8px">${extra.join(' ')}</p>`);
  return t;
}

function caracteristicas(c) {
  if (!c.caracMax) {
    const sig = DATOS.niveles[meta + 1];
    const t = tarjeta('Características');
    const falta = sig ? Math.max(0, sig.carac * 2 - sig.px) : 0;
    t.insertAdjacentHTML('beforeend', `<p id="aviso-carac">En el nivel ${meta} no se compran Características.${sig?.carac
      ? ` En el ${meta + 1} podés comprar hasta ${sig.carac} puntos (${sig.carac * 2} de Experiencia) y ese nivel da ${sig.px}${falta ? `: si guardás ${falta}, llegás al máximo` : ''}.` : ''}</p>`);
    return t;
  }
  const t = tarjeta('Características', `Cada punto cuesta 2 de Experiencia, y los valores altos piden más de un punto. Hasta ${c.caracMax} puntos en esta subida.`);
  DATOS.caracteristicas.forEach(nombre => {
    const v = estado.caracteristicas[nombre], n = compra.caracteristicas[nombre] || 0, tabla = tablaCarac(nombre, pueblo);
    const sumar = x => { x.caracteristicas[nombre] = (x.caracteristicas[nombre] || 0) + 1; };
    const enTope = v >= topeCarac(nombre), pts = enTope ? 0 : tabla[v + 1] - tabla[v];
    t.appendChild(renglon({
      nombre, cambiada: n > 0, valor: n ? `${v - n} → ${v}` : v,
      costo: enTope ? `máximo del nivel ${meta}` : `a ${v + 1}: ${pts * 2} de Exp.${pts > c.caracMax ? ` (pide ${pts} puntos)` : ''}`,
      puedeMas: !enTope && probar(sumar),
      mas: () => sumar(compra), menos: () => { if (!--compra.caracteristicas[nombre]) delete compra.caracteristicas[nombre]; },
    }));
  });
  return t;
}

function habilidades() {
  const t = tarjeta('Habilidades', 'Una habilidad nueva cuesta 2 y empieza en 1. Tiene que ser coherente con la historia reciente del personaje.');
  const fila = nombre => {
    const v = nivelHab(nombre), n = compra.habilidades[nombre] || 0;
    const sumar = x => { x.habilidades[nombre] = (x.habilidades[nombre] || 0) + 1; };
    const motivo = habBloqueada(nombre), enTope = v >= topeHab(nombre);
    const div = renglon({
      nombre, cambiada: n > 0, valor: n ? `${v - n} → ${v}` : v,
      costo: motivo || (enTope ? 'en el máximo' : v ? `a ${v + 1}: ${costoTramo(nombre, v, v + 1)} de Exp.` : 'nueva: 2 de Exp.'),
      puedeMas: !motivo && !enTope && probar(sumar),
      mas: () => sumar(compra), menos: () => { if (!--compra.habilidades[nombre]) delete compra.habilidades[nombre]; },
    });
    if (v) div.querySelector('.nombre').insertAdjacentHTML('beforeend',
      ` <small class="text-muted">(chequeo ${chequeoTexto(DATOS.habilidades[nombre], estado.caracteristicas, v)})</small>`);
    slotsIdioma().filter(s => IDIOMAS_HAB.includes(nombre) && (s.key === nombre || s.key === nombre + ' (Facilidad)') && !antes.idiomasElegidos[s.key])
      .forEach(s => div.appendChild(selectIdioma(s)));
    return div;
  };
  const todas = Object.keys(DATOS.habilidades).sort((a, b) => a.localeCompare(b));
  const tiene = h => nivelHab(h) - (compra.habilidades[h] || 0) > 0;
  todas.filter(tiene).forEach(h => t.appendChild(fila(h)));
  const det = document.createElement('details');
  det.id = 'hab-nuevas';
  det.open = $('hab-nuevas')?.open ?? false;
  det.innerHTML = '<summary style="cursor:pointer;margin-top:12px">Aprender una habilidad nueva</summary>';
  todas.filter(h => !tiene(h)).forEach(h => det.appendChild(fila(h)));
  t.appendChild(det);
  return t;
}

function selectIdioma(slot) {
  const pd = DATOS.idiomasPueblo?.[estado.pueblo] || {};
  const usados = [...(pd.nativos || []), ...(pd.conocidos || []),
    ...Object.entries(estado.idiomasElegidos).filter(([k]) => k !== slot.key).map(([, v]) => v)];
  const sel = document.createElement('select');
  sel.setAttribute('aria-label', 'Idioma');
  sel.innerHTML = `<option value="">— Elegí el idioma —</option>` + DATOS.todosIdiomas.filter(i => !usados.includes(i))
    .map(i => `<option ${i === compra.idiomas[slot.key] ? 'selected' : ''}>${i}</option>`).join('');
  sel.addEventListener('change', () => { compra.idiomas[slot.key] = sel.value; actualizar(); });
  return sel;
}

function especializaciones() {
  const desde = estado.ventajas.includes('dedicado') ? 3 : 4;
  if (meta < desde) return null;
  const posibles = Object.keys(DATOS.especializaciones).filter(h => nivelHab(h) >= 5 && !antes.especializaciones[h]);
  const t = tarjeta('Especializaciones', `En habilidades de nivel 5 o más que todavía no tengan una. Las principales de tu pueblo cuestan ${desde === 3 ? 1 : 2}; las demás, ${desde === 3 ? 2 : 3}.`);
  if (!posibles.length) t.insertAdjacentHTML('beforeend', '<p>No tenés ninguna habilidad en esas condiciones.</p>');
  posibles.forEach(h => {
    const actual = compra.especializaciones[h];
    const puede  = actual || probar(x => { x.especializaciones[h] = DATOS.especializaciones[h][0]; });
    const div = document.createElement('div');
    div.className = 'compra' + (actual ? ' cambiada' : '');
    div.dataset.espec = h;
    div.innerHTML = `<span class="nombre">${h}</span><span class="costo">${costoEspec(h)} de Exp.</span>
      <select aria-label="Especialización de ${h}" data-foco="espec ${h}" ${puede ? '' : 'disabled'}><option value="">— Ninguna —</option>${DATOS.especializaciones[h]
        .filter(e => e !== 'Sed de Combate' || ['Blodgur', 'Ors', 'Hugrr'].includes(estado.dios))
        .map(e => `<option ${e === actual ? 'selected' : ''}>${e}</option>`).join('')}</select>`;
    div.querySelector('select').addEventListener('change', e => {
      const previo = copia(compra);
      if (e.target.value) compra.especializaciones[h] = e.target.value; else delete compra.especializaciones[h];
      aplicar();
      if (!vale(cuentas())) compra = previo;   // p. ej. sacar Talentoso encarece el arma ya comprada
      actualizar();
    });
    t.appendChild(div);
  });
  return t;
}

function vida(c) {
  const d = calcularDerivados(pueblo, mods);
  const t = tarjeta('Puntos de Vida', `Cada punto de Experiencia da 2, hasta ${c.pvMax * 2} en esta subida. Tu Fuerza permite ${d.pvMax + (mods.pv_bonus || 0)} como máximo.`);
  const enTope = d.pv >= d.pvMax + (mods.pv_bonus || 0);
  t.appendChild(renglon({
    nombre: 'Puntos de Vida', cambiada: compra.pv > 0, valor: d.pv, costo: enTope ? 'en el máximo de tu Fuerza' : '+2: 1 de Exp.',
    puedeMas: !enTope && probar(x => { x.pv++; }), mas: () => { compra.pv++; }, menos: () => { compra.pv--; },
  }));
  return t;
}

// ── MAESTRÍAS ─────────────────────────────────────────────────────────────────
/** Puntos de Maestrías de los niveles del personaje (sirven para cualquier arma) */
const puntosDeNivel = () => suma(Object.entries(DATOS.niveles).filter(([n]) => n <= meta), ([, x]) => x.maestrias);

/** Cuántos de esos puntos necesita un arma además de los propios, o Infinity si pasa la cantidad máxima */
function faltanPuntos(arma, lista) {
  const nivel = nivelHab(arma);
  const falta = l => l.length > (DATOS.maxMaestrias[nivel] || 0) ? Infinity
    : Math.max(0, suma(l, m => m.costo) - (DATOS.tablaMaestrias[nivel] || 0));
  // La Especialización Dedicado regala una de 3 puntos
  const opciones = [falta(lista)];
  if (estado.especializaciones[arma] === 'Dedicado') lista.forEach((m, i) => { if (m.costo === 3) opciones.push(falta(lista.filter((_, j) => j !== i))); });
  return Math.min(...opciones);
}
const entranMaestrias = todas => suma(Object.entries(todas), ([a, l]) => l.length ? faltanPuntos(a, l) : 0) <= puntosDeNivel();

function maestrias() {
  const armas = ARMAS.filter(a => nivelHab(a) >= 7);
  if (!armas.length) return null;
  const libres = puntosDeNivel() - suma(Object.entries(estado.maestrias), ([a, l]) => l.length ? faltanPuntos(a, l) : 0);
  const t = tarjeta('Maestrías', `Cada arma tiene los puntos de su nivel${puntosDeNivel() ? `; los de tu nivel de personaje sirven para cualquiera (${libres} libre${libres === 1 ? '' : 's'})` : ''}. Puede hacer falta un maestro que las enseñe.`);
  armas.forEach(arma => {
    const tiene = estado.maestrias[arma] || [], nivel = nivelHab(arma);
    t.insertAdjacentHTML('beforeend', `<div class="sub-titulo">${arma} · ${tiene.length} de ${DATOS.maxMaestrias[nivel]} maestrías · ${suma(tiene, m => m.costo)} de ${DATOS.tablaMaestrias[nivel]} puntos</div>`);
    const lista = document.createElement('div');
    lista.className = 'elegir-lista';
    DATOS.maestrias.filter(m => m.armas.includes(arma)).forEach(m => {
      const vieja = (antes.maestrias[arma] || []).some(x => x.nombre === m.nombre);
      const nueva = (compra.maestrias[arma] || []).some(x => x.nombre === m.nombre);
      const cabe  = entranMaestrias({ ...estado.maestrias, [arma]: [...tiene, m] });
      const b = boton(m.nombre, vieja || nueva, () => {
        const resto = (compra.maestrias[arma] || []).filter(x => x.nombre !== m.nombre);
        compra.maestrias[arma] = nueva ? resto : [...resto, { nombre: m.nombre, costo: m.costo, tipo: m.tipo }];
        if (!compra.maestrias[arma].length) delete compra.maestrias[arma];
        actualizar();
      }, vieja ? 'ya la tenés' : `${m.costo} pts · ${m.tipo}`);
      b.dataset.foco = `maestria ${arma} ${m.nombre}`;
      b.title = m.desc;
      b.disabled = vieja || (!nueva && !cabe);
      lista.appendChild(b);
    });
    t.appendChild(lista);
  });
  return t;
}

// ── CANCIONES Y BENDICIONES ───────────────────────────────────────────────────
const maxCanciones = () => DATOS.cancionesPorNivel[nivelHab('Música')] || 0;

function canciones() {
  const max = maxCanciones();
  if (max <= (antes.canciones || []).length) return null;
  const t = tarjeta('Canciones', `Con Música ${nivelHab('Música')} podés tener ${max}. Llevás ${estado.canciones.length}.`);
  const lista = document.createElement('div');
  lista.className = 'elegir-lista';
  DATOS.canciones.forEach(c => {
    const vieja = (antes.canciones || []).includes(c.nombre), nueva = compra.canciones.includes(c.nombre);
    const b = boton(c.nombre, vieja || nueva, () => {
      compra.canciones = nueva ? compra.canciones.filter(x => x !== c.nombre) : [...compra.canciones, c.nombre];
      actualizar();
    }, vieja ? 'ya la tenés' : `Música ${c.minimo}+`);
    b.title = c.descripcion;
    b.disabled = vieja || (!nueva && (c.minimo > nivelHab('Música') || estado.canciones.length >= max));
    lista.appendChild(b);
  });
  t.appendChild(lista);
  return t;
}

const PROTECCIONES = ['Protección contra la Magia', 'Protección contra la Oscuridad'];
const bendicion = id => DATOS.bendiciones.find(b => b.id === id);
const extraProteccion = ids => estado.especializaciones.Rezo === 'Protección contra la Oscuridad' && ids.some(id => PROTECCIONES.includes(bendicion(id)?.nombre)) ? 1 : 0;
function maxBendiciones(ids) {
  const base = DATOS.bendicionesPorNivel[nivelHab('Rezo')] || 0;
  return base ? base + mods.bendiciones_extra + extraProteccion(ids) : 0;
}

function bendiciones() {
  const max = maxBendiciones(compra.bendiciones);
  if (!max || !estado.dios) return null;
  const t = tarjeta('Bendiciones', `Con Rezo ${nivelHab('Rezo')} podés tener ${max}. Llevás ${compra.bendiciones.length}. También podés cambiar las que tenías.`);
  const lista = document.createElement('div');
  lista.className = 'elegir-lista';
  const deLaReligion = DATOS.bendiciones.filter(b => b.religion === estado.religion);
  const porEspec = estado.especializaciones.Rezo === 'Protección contra la Oscuridad'
    ? PROTECCIONES.filter(n => !deLaReligion.some(b => b.nombre === n)).map(n => DATOS.bendiciones.find(b => b.nombre === n)) : [];
  [...deLaReligion, ...porEspec].sort((a, b) => (b.dios === estado.dios) - (a.dios === estado.dios)).forEach(b => {
    const elegida = compra.bendiciones.includes(b.id);
    const el = boton(b.nombre, elegida, () => {
      compra.bendiciones = elegida ? compra.bendiciones.filter(x => x !== b.id) : [...compra.bendiciones, b.id];
      actualizar();
    }, b.dios);
    el.dataset.foco = 'bend ' + b.id;
    el.title = b.descripcion;
    const con = [...compra.bendiciones, b.id];
    el.disabled = !elegida && con.length > maxBendiciones(con);
    lista.appendChild(el);
  });
  t.appendChild(lista);
  return t;
}

// ── CONFIRMAR ─────────────────────────────────────────────────────────────────
function confirmar() {
  aplicar();
  const c = cuentas();
  const sinIdioma = slotsIdioma().filter(s => !estado.idiomasElegidos[s.key]);
  if (sinIdioma.length) { alert('Falta elegir el idioma nuevo.'); return; }
  const avisos = [];
  const faltanCanc = maxCanciones() - estado.canciones.length;
  if (faltanCanc > 0) avisos.push(`• Te falta elegir ${faltanCanc} canción(es).`);
  if (estado.dios && maxBendiciones(compra.bendiciones) > compra.bendiciones.length) avisos.push(`• Te falta elegir ${maxBendiciones(compra.bendiciones) - compra.bendiciones.length} bendición(es).`);
  if (c.libres) avisos.push(`• Puntos de Experiencia sin gastar: ${c.libres}. Se guardan para la próxima subida.`);
  if (c.aprendizLibre) avisos.push(`• Puntos de Buen Aprendiz sin gastar: ${c.aprendizLibre}. También se guardan.`);
  if (!confirm(`${estado.nombre} pasa a nivel ${meta}.\n${avisos.join('\n')}\n¿Confirmamos?`)) return;

  estado.px = c.libres;
  estado.pxAprendiz = c.aprendizLibre;
  estado.culturaGuardada = c.culturaLibre;
  estado.subidas = [...(estado.subidas || []), {
    desde: antes.nivel, hasta: meta, fecha: new Date().toLocaleDateString('es-UY'), px: c.total + c.aprendiz, guardado: c.libres + c.aprendizLibre, cambios: cambios(), antes,
  }];
  guardarEnLista();
  guardar();
  compra = null;
  window.location.href = '/hoja';
}

/** Lo comprado, en palabras, para el historial de la hoja */
function cambios() {
  const textos = [];
  Object.entries(compra.caracteristicas).forEach(([n, k]) => textos.push(`${n} ${estado.caracteristicas[n] - k} → ${estado.caracteristicas[n]}`));
  Object.entries(compra.habilidades).forEach(([h, k]) => textos.push(`${h} ${nivelHab(h) - k} → ${nivelHab(h)}`));
  Object.entries(compra.especializaciones).forEach(([h, e]) => textos.push(`Especialización ${e} (${h})`));
  if (compra.pv) textos.push(`+${compra.pv * 2} Puntos de Vida`);
  Object.entries(compra.maestrias).forEach(([a, ms]) => ms.forEach(m => textos.push(`Maestría ${m.nombre} (${a})`)));
  compra.canciones.forEach(n => textos.push(`Canción ${n}`));
  compra.bendiciones.filter(b => !(antes.bendiciones || []).includes(b)).forEach(b => textos.push(`Bendición ${bendicion(b).nombre}`));
  return textos;
}
