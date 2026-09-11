// estado.js — estado del personaje en memoria + derivados calculados

export const estado = {
  nombre: '',
  pueblo: '',
  fe: 3,
  caracteristicas: {},    // { Fuerza: 4, Agilidad: 5, ... }
  habilidadesPueblo: [],  // nombres de las 3 principales elegidas
  armaElegida: '',
  // nivel final de cada hab por puntos_hab (incluye los 5 de base del pueblo si corresponde)
  habilidades: {},        // { nombre: nivel }  (0 por defecto, 5 si es pueblo)
  especializaciones: {},  // { nombre: texto }
  // nivel extra puesto con Puntos de Cultura (se suma al de habilidades)
  cultura: {},            // { nombre: nivel_cultura }
  ventajas: [],
  defectos: [],
  pvRoll: null,
};

/** Guarda el personaje en sessionStorage */
export function guardar() {
  const json = JSON.stringify(estado);
  sessionStorage.setItem('sm_personaje', json);
  return json;
}

/** Carga el personaje desde sessionStorage */
export function cargar() {
  const raw = sessionStorage.getItem('sm_personaje');
  if (!raw) return false;
  try { Object.assign(estado, JSON.parse(raw)); return true; }
  catch { return false; }
}

/** Exporta el personaje como JSON descargable */
export function exportarJSON() {
  const json = JSON.stringify(estado, null, 2);
  const blob = new Blob([json], { type: 'application/json' });
  const url  = URL.createObjectURL(blob);
  const a    = document.createElement('a');
  a.href = url; a.download = `${estado.nombre || 'personaje'}_swordmasters.json`;
  a.click(); URL.revokeObjectURL(url);
}

// ── TABLAS DE COSTOS ──────────────────────────────────────────────────────────
// Características (costos acumulados, Tablas 1-3 del manual)
const TABLA_CARAC_NORMAL = { 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:9, 9:12, 10:16, 11:22 };
const TABLA_CARAC_DEST   = { 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:11, 10:14, 11:20 };
const TABLA_CARAC_PEN    = { 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:10, 9:13, 10:18, 11:25 };

// Habilidades (costos acumulados, Tabla 4 del manual)
export const TABLA_HAB = { 0:0, 1:1, 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:9, 9:12, 10:16, 11:22 };

export function tablaCarac(nombre, pueblo) {
  if ((pueblo?.destacadas  || []).includes(nombre)) return TABLA_CARAC_DEST;
  if ((pueblo?.penalizadas || []).includes(nombre)) return TABLA_CARAC_PEN;
  return TABLA_CARAC_NORMAL;
}

export function puntosCaracGastados(pueblo) {
  return Object.entries(estado.caracteristicas).reduce((acc, [nombre, val]) => {
    return acc + (tablaCarac(nombre, pueblo)[val] ?? 0);
  }, 0);
}

export function costePts(nombre, valor, pueblo) {
  return tablaCarac(nombre, pueblo)[valor] ?? 999;
}

/**
 * Costo en Puntos de Habilidades para que una habilidad llegue a `nivel`.
 * Las Habilidades Principales (pueblo) tienen base 5 gratis → solo se cobra la diferencia.
 */
export function costeHab(nombre, nivel, habsPueblo) {
  const base = (habsPueblo || []).includes(nombre) ? 5 : 0;
  const nivelFinal = Math.max(base, nivel);
  return Math.max(0, (TABLA_HAB[nivelFinal] ?? 0) - (TABLA_HAB[base] ?? 0));
}

/** Suma total de Puntos de Habilidades gastados */
export function puntosHabGastados(habsPueblo) {
  return Object.entries(estado.habilidades).reduce((acc, [nombre, nivel]) => {
    return acc + costeHab(nombre, nivel, habsPueblo);
  }, 0);
}

// ── PUNTOS DE CULTURA ─────────────────────────────────────────────────────────
const TABLA_CULTURA_NORMAL   = { 2:0, 3:0, 4:2, 5:4, 6:6, 7:9, 8:12, 9:16, 10:22, 11:30 };
const TABLA_CULTURA_ESPECIAL = { 2:0, 3:0, 4:3, 5:5, 6:9, 7:12, 8:15, 9:20, 10:29, 11:34 };

/** Puntos de Cultura disponibles según Sabiduría y tipo de pueblo */
export function calcularPuntosCultura(sabiduría, culturaEspecial) {
  const tabla = culturaEspecial ? TABLA_CULTURA_ESPECIAL : TABLA_CULTURA_NORMAL;
  return tabla[sabiduría] ?? 0;
}

/** Puntos de Cultura gastados */
export function puntosCulturaGastados() {
  return Object.values(estado.cultura).reduce((acc, nivel) => {
    return acc + (TABLA_HAB[nivel] ?? 0);
  }, 0);
}

// ── CÁLCULO DE BASE DE HABILIDAD ──────────────────────────────────────────────
export function calcularBase(formula, stats) {
  const CHARS = ['Fuerza','Agilidad','Percepción','Apariencia','Inteligencia','Sabiduría','Coraje'];
  const found = CHARS.filter(c => formula.includes(c));
  if (!found.length) return 0;
  const sum = found.reduce((acc, c) => acc + (stats[c] || 0), 0);
  return Math.round(sum / found.length);
}

// ── DERIVADOS ─────────────────────────────────────────────────────────────────
export function calcularDerivados(pueblo) {
  const s       = estado.caracteristicas;
  const fuerza  = s['Fuerza']       || 0;
  const agilidad= s['Agilidad']     || 0;
  const intel   = s['Inteligencia'] || 0;
  const sabid   = s['Sabiduría']    || 0;
  const coraje  = s['Coraje']       || 0;
  const fe      = estado.fe         || 3;

  const MOD_FUERZA = { 2:-4, 3:-2, 4:0, 5:0, 6:2, 7:4, 8:6, 9:9, 10:14, 11:18 };
  const pvBase  = 35 + (MOD_FUERZA[fuerza] ?? 0);
  const pv      = pvBase + (estado.pvRoll || 0);

  const reaccion = agilidad + intel;
  const psangre  = Math.ceil(pv / 2);
  const esencia  = pueblo?.cultura_especial ? intel + sabid : 0;
  const defMagia = sabid;
  const ptosRezo = Math.round((sabid + coraje) / 2) + fe;
  const ptosCultura = calcularPuntosCultura(sabid, pueblo?.cultura_especial);

  const MAX_PV = { 2:40, 3:50, 4:50, 5:60, 6:64, 7:68, 8:72, 9:78, 10:86, 11:94 };

  const vc = {
    cabeza:  { vc1: Math.ceil(pv * 0.50), vc2: Math.ceil(pv * 0.25) },
    pecho:   { vc1: Math.ceil(pv * 0.50), vc2: Math.ceil(pv * 0.25) },
    brazos:  { vc1: Math.ceil(pv * 0.40), vc2: Math.ceil(pv * 0.20) },
    piernas: { vc1: Math.ceil(pv * 0.40), vc2: Math.ceil(pv * 0.20) },
  };

  return { pv, pvBase, reaccion, psangre, esencia, defMagia, ptosRezo, ptosCultura, vc,
           pvMax: MAX_PV[fuerza] ?? 0 };
}
