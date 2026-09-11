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
  idiomasElegidos: {},
  hechizos: [],
  maestrias: {},
  religion: null,
  bendiciones: [],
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
 * Costo en Puntos de Habilidades para `habExtra` niveles extra.
 * Orden: pueblo base (5 gratis) → cultura (gratis) → habilidades (se cobran acá).
 */
export function costeHab(nombre, totalExtra, habsPueblo) {
  // Un arma elegida como habilidad principal de pueblo también tiene base 5
  const esArmaPueblo = habsPueblo?.includes('Tipo de Arma a Elegir')
                    && nombre === estado.armaElegida;
  const puebloBase   = (habsPueblo?.includes(nombre) || esArmaPueblo) ? 5 : 0;
  const culturaExtra = estado.cultura[nombre] || 0;
  const desde        = puebloBase + culturaExtra;
  const hasta        = puebloBase + totalExtra;
  return Math.max(0, (TABLA_HAB[hasta] ?? 0) - (TABLA_HAB[desde] ?? 0));
}

/** Suma total de Puntos de Habilidades gastados */
export function puntosHabGastados(habsPueblo) {
  // Reemplazar 'Tipo de Arma a Elegir' por el arma real para el cálculo de base
  const habsEfectivas = (habsPueblo || []).map(h =>
    h === 'Tipo de Arma a Elegir' && estado.armaElegida ? estado.armaElegida : h
  );
  return Object.entries(estado.habilidades).reduce((acc, [nombre, habExtra]) => {
    return acc + costeHab(nombre, habExtra, habsEfectivas);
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

/** Puntos de Cultura gastados.
 *  Costo = ir desde (puebloBase) hasta (puebloBase + culturaExtra), usando TABLA_HAB.
 *  Los niveles de habilidades NO cuentan acá porque la cultura se gasta primero.
 */
export function puntosCulturaGastados() {
  return Object.entries(estado.cultura).reduce((acc, [nombre, culturaExtra]) => {
    if (!culturaExtra) return acc;
    const puebloBase = (estado.habilidadesPueblo || []).includes(nombre) ? 5 : 0;
    const desde      = puebloBase;
    const hasta      = puebloBase + culturaExtra;
    return acc + Math.max(0, (TABLA_HAB[hasta] ?? 0) - (TABLA_HAB[desde] ?? 0));
  }, 0);
}

// ── CÁLCULO DE BASE DE HABILIDAD ──────────────────────────────────────────────
export function calcularBase(formula, stats) {
  const CHARS = ['Fuerza','Agilidad','Percepción','Apariencia','Inteligencia','Sabiduría','Coraje'];
  const found = CHARS.filter(c => formula.includes(c));
  if (!found.length) return 0;
  const sum = found.reduce((acc, c) => acc + (stats[c] || 0), 0);
  return Math.floor(sum / found.length);
}

// ── DERIVADOS ─────────────────────────────────────────────────────────────────
export function calcularDerivados(pueblo, mods = {}) {
  const s       = estado.caracteristicas;
  const fuerza  = s['Fuerza']       || 0;
  const agilidad= s['Agilidad']     || 0;
  const intel   = s['Inteligencia'] || 0;
  const sabid   = s['Sabiduría']    || 0;
  const coraje  = s['Coraje']       || 0;
  const fe      = estado.fe         || 3;

  const MOD_FUERZA = { 2:-4, 3:-2, 4:0, 5:0, 6:2, 7:4, 8:6, 9:9, 10:14, 11:18 };
  const pvBase  = 35 + (MOD_FUERZA[fuerza] ?? 0);
  const pvRoll  = estado.pvRoll || 0;
  const pv      = pvBase + pvRoll + (mods.pv_bonus || 0);

  const reaccion  = agilidad + intel + (mods.reaccion_bonus || 0);
  const psangre   = Math.floor(pv / 2);
  const bonusEMFe = fe === 1 ? 8 : fe === 2 ? 4 : 0;
  const esencia   = intel + sabid + bonusEMFe + (mods.esencia_bonus || 0);
  const defMagia  = sabid;
  // Puntos de Rezo solo si el personaje tiene la habilidad Rezo
  const nivelRezo  = Object.keys(estado.habilidades || {}).includes('Rezo')
    ? (estado.habilidadesPueblo?.includes('Rezo') ? 5 : 0) + (estado.habilidades['Rezo'] || 0)
    : 0;
  const ptosRezo   = nivelRezo > 0 ? Math.floor((sabid + coraje) / 2) + fe : 0;
  const ptosCultura = calcularPuntosCultura(sabid, pueblo?.cultura_especial);

  const MAX_PV = { 2:40, 3:50, 4:50, 5:60, 6:64, 7:68, 8:72, 9:78, 10:86, 11:94 };

  const vc1b = mods.vc1_bonus || 0;
  const vc2b = mods.vc2_bonus || 0;
  const vc = {
    cabeza:  { vc1: Math.floor(pv * 0.50) + vc1b, vc2: Math.floor(pv * 0.25) + vc2b },
    pecho:   { vc1: Math.floor(pv * 0.50) + vc1b, vc2: Math.floor(pv * 0.25) + vc2b },
    brazos:  { vc1: Math.floor(pv * 0.40) + vc1b, vc2: Math.floor(pv * 0.20) + vc2b },
    piernas: { vc1: Math.floor(pv * 0.40) + vc1b, vc2: Math.floor(pv * 0.20) + vc2b },
  };

  return { pv, pvBase, reaccion, psangre, esencia, defMagia, ptosRezo, ptosCultura, vc,
           pvMax: MAX_PV[fuerza] ?? 0 };
}
