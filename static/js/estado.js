// estado.js — estado del personaje en memoria + derivados calculados

export const estado = {
  id: null,               // en la lista de personajes guardados (guardados.js)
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
  ventajasOpc: {},        // { id: índice de la opción elegida } (ventajas con versiones)
  habViajero: '',         // habilidad principal de otro pueblo (ventaja Viajero)
  defectos: [],
  defectosAzar: [],       // ids de los defectos que salieron al azar (+8)
  pvRoll: null,
  pvExtra: null,          // +1d6 de Montañés y Snoteikano
  idiomasElegidos: {},
  hechizos: [],
  maestrias: {},
  claseMago: null,
  hechizoClase: null,     // hechizo gratis elegido, en las clases que dan a elegir
  canciones: [],
  religion: null,
  dios: null,             // dios principal
  bendiciones: [],
  dineroRoll: null,       // 4d6
  equipamiento: null,     // índice de la opción elegida
  figura: 'a',            // silueta de la hoja: 'a' o 'b'
  // Desde acá, lo que cambia al subir de nivel (subir.js)
  nivel: 1,
  px: 0,                  // Puntos de Experiencia guardados
  pxAprendiz: 0,          // los de Buen Aprendiz sin usar (solo habilidades y Especializaciones)
  pvComprados: 0,         // Puntos de Vida comprados con experiencia
  culturaGuardada: 0,     // Puntos de Cultura ganados al subir Sabiduría y sin usar
  subidas: [],            // [{ desde, hasta, fecha, px, guardado, cambios: [texto], antes: {…} }]
};

/** Guarda el personaje en sessionStorage, para pasar del creador a la hoja */
export function guardar(datos = estado) {
  const json = JSON.stringify(datos);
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

/** Borra el personaje guardado (para empezar uno nuevo) */
export function borrarGuardado() { sessionStorage.removeItem('sm_personaje'); }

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

export const ARMA_PUEBLO  = 'Tipo de Arma a Elegir';
export const ARMA_ESCUDO4 = 'Arma nivel 4 + Escudos nivel 4';
export const MAGIAS = ['Magia Arcana', 'Magia Blanca', 'Magia Negra'];
// Armas que dan gratis Esquivar y Combate sin Armas a la mitad de su nivel
const ARMAS_CON_MITAD = ['Armas de Filo de una Mano','Armas de Asta','Armas Pesadas de una Mano',
                         'Armas Pesadas de dos Manos','Arcos y Ballestas'];

/** Nivel gratis por ser habilidad principal del pueblo (5, o 4 con la opción arma + escudos) */
export function basePueblo(nombre) {
  const habs = estado.habilidadesPueblo || [];
  if (habs.includes(nombre)) return 5;
  if (habs.includes(ARMA_PUEBLO)  && nombre === estado.armaElegida) return 5;
  if (habs.includes(ARMA_ESCUDO4) && (nombre === 'Escudos' || (nombre && nombre === estado.armaElegida))) return 4;
  return 0;
}

/**
 * Nivel gratis total: el del pueblo o la mitad de la habilidad que la otorga, el mayor.
 * Rezo → Conocimiento Religioso · Magia → Teoría de la Magia · Armas → Esquivar y Combate sin Armas
 */
export function nivelBase(nombre) {
  const mitad = habs => Math.floor(Math.max(0, ...habs.map(nivelHab)) / 2);
  let auto = 0;
  if (nombre === 'Conocimiento Religioso') auto = mitad(['Rezo']);
  if (nombre === 'Teoría de la Magia')     auto = mitad(MAGIAS);
  if (nombre === 'Combate sin Armas')      auto = mitad(ARMAS_CON_MITAD);
  if (nombre === 'Esquivar')               auto = mitad([...ARMAS_CON_MITAD, 'Combate sin Armas']);
  return Math.max(basePueblo(nombre), auto);
}

/** Nivel final de una habilidad */
export function nivelHab(nombre) {
  return nivelBase(nombre) + (estado.habilidades?.[nombre] || 0);
}

const ARMAS_TODAS = [...ARMAS_CON_MITAD, 'Armas Arrojadizas', 'Escudos', 'Combate sin Armas'];

/** Puntos de Habilidades para llevar una habilidad de un nivel a otro (las armas con Talentoso usan la Tabla 2) */
export function costoTramo(nombre, desde, hasta) {
  const tabla = ARMAS_TODAS.includes(nombre) && estado.especializaciones?.[nombre] === 'Talentoso'
    ? { ...TABLA_HAB, ...TABLA_CARAC_DEST } : TABLA_HAB;
  return Math.max(0, (tabla[hasta] ?? 0) - (tabla[desde] ?? 0));
}

/**
 * Los hechizos arcanos piden un mínimo en otra habilidad. Lo que falte se suma a la Dificultad;
 * con 0 en la habilidad, o si faltan 3 o más, no se puede lanzar.
 */
export function requisitoArcano(h) {
  if (!h.habilidad) return { extra: 0, imposible: false, texto: '' };
  const faltan = h.habilidad.map(([n, min]) => nivelHab(n) ? Math.max(0, min - nivelHab(n)) : Infinity);
  const extra  = h.habilidad_modo === 'y' ? Math.max(...faltan) : Math.min(...faltan);
  return { extra: extra === Infinity ? 0 : extra, imposible: extra >= 3,
           texto: h.habilidad.map(([n, min]) => `${n} ${min}`).join(h.habilidad_modo === 'y' ? ' y ' : ' o ') };
}

/** Dificultad de un hechizo del manual para este personaje */
export function dificultadDe(h) {
  const { extra } = requisitoArcano(h);
  return !extra ? h.dificultad : h.dificultad === '*' ? `* +${extra}` : String((parseInt(h.dificultad) || 0) + extra);
}

/**
 * Costo en Puntos de Habilidades de los niveles extra.
 * Orden: nivel gratis → cultura → habilidades (se cobran acá).
 */
export function costeHab(nombre, totalExtra) {
  const base  = nivelBase(nombre);
  const desde = base + (estado.cultura[nombre] || 0);
  return costoTramo(nombre, desde, base + totalExtra);
}

/** Idiomas a elegir: uno por cada habilidad Idioma, y otro en nivel 4 con la Especialización Facilidad */
export const IDIOMAS_HAB = ['Idioma', 'Idioma 2', 'Idioma 3'];
export function slotsIdioma() {
  return IDIOMAS_HAB.filter(h => nivelHab(h) > 0).flatMap(h =>
    estado.especializaciones?.[h] === 'Facilidad'
      ? [{ key: h, nivel: nivelHab(h) }, { key: h + ' (Facilidad)', nivel: 4 }]
      : [{ key: h, nivel: nivelHab(h) }]);
}

/** Suma total de Puntos de Habilidades gastados */
export function puntosHabGastados() {
  return Object.entries(estado.habilidades).reduce((acc, [nombre, extra]) => acc + costeHab(nombre, extra), 0);
}

/** Valor mínimo de una característica al crear: el del pueblo, 4 si es destacada, 2 el resto */
export function minCarac(nombre, pueblo) {
  return pueblo?.carac_min?.[nombre] ?? ((pueblo?.destacadas || []).includes(nombre) ? 4 : 2);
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
    const puebloBase = nivelBase(nombre);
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

/**
 * Objetivo del chequeo (nivel + característica), como texto.
 * "(A + B)/2" es un promedio; "A / B" significa una u otra según la situación → "12 / 9".
 */
export function chequeoTexto(formula, stats, nivel) {
  if (formula.startsWith('(')) return String(calcularBase(formula, stats) + nivel);
  const vals = formula.split('/').map(c => (stats[c.trim()] || 0) + nivel);
  return vals.every(v => v === vals[0]) ? String(vals[0]) : vals.join(' / ');
}

// ── MODIFICADORES POR VENTAJAS ────────────────────────────────────────────────
/** Modificadores de las ventajas elegidas (los usan el creador y la hoja) */
export function calcularModsVentajas() {
  const ids = new Set(estado.ventajas || []);
  const opc = id => estado.ventajasOpc?.[id] || 0;
  const mods = {
    fe_min:           2,   // mínimo normal
    fe_max:           4,   // máximo normal
    pts_hab_combate:  0,   // pts extra solo para combate (Maestro de Armas)
    pts_hab_libre:    0,   // pts extra no-Sab no-combate (Talentoso)
    pts_cultura:      0,   // pts extra de cultura (Estudioso)
    pv_bonus:         0,
    reaccion_bonus:   0,
    vc1_bonus:        0,
    vc2_bonus:        0,
    esencia_bonus:    0,
    pts_conocimiento: 0,   // pts extra de Conocimiento (Magia en la Sangre)
    bendiciones_extra: 0,  // bendiciones extra (Bendecido por los Dioses)
    rezo_max:         8,
    magia_max:        8,
    arma_max:         8,
    dinero_mult:      1,
    otros_dioses_gratis: false, // sin -2 en bendiciones de otros dioses de su religión
  };

  if (ids.has('magia_sangre')) {
    mods.fe_min     = 1;
    mods.magia_max  = 9;
    mods.pts_conocimiento += 2;
    mods.esencia_bonus += opc('magia_sangre') === 1 ? 4 : 2;   // con 4 o 5 puntos
  }
  if (ids.has('bendecido_dioses')) {
    mods.fe_max   = 5;
    mods.rezo_max = 9;
    mods.bendiciones_extra += 1;
    mods.otros_dioses_gratis = opc('bendecido_dioses') === 1;
  }
  if (ids.has('coins_in_pocket')) {
    mods.dinero_mult = 2 + opc('coins_in_pocket');
  }
  if (ids.has('gigante')) {
    mods.pv_bonus += 4;
  }
  if (ids.has('maestro_armas')) {
    mods.pts_hab_combate += 3;
    mods.arma_max = 9;
  }
  if (ids.has('talentoso')) {
    mods.pts_hab_libre += 4;
  }
  if (ids.has('estudioso')) {
    mods.pts_cultura += 4;
  }
  if (ids.has('reflejos_combate')) {
    mods.reaccion_bonus += 1;
  }
  if (ids.has('resistencia_guerrero')) {
    mods.vc1_bonus += 1;
    mods.vc2_bonus += 2;
  }

  return mods;
}

// ── DERIVADOS ─────────────────────────────────────────────────────────────────
/** Característica de cada clase de mago que suma la mitad a la Esencia Mágica */
const EM_CLASE = { veterano: 'Sabiduría', battle_mage: 'Coraje', bardo_arcano: 'Apariencia' };

export function calcularDerivados(pueblo, mods = {}) {
  const s       = estado.caracteristicas;
  const fuerza  = s['Fuerza']       || 0;
  const agilidad= s['Agilidad']     || 0;
  const intel   = s['Inteligencia'] || 0;
  const sabid   = s['Sabiduría']    || 0;
  const fe      = estado.fe         || 3;
  const medioNivel = Math.floor((estado.nivel || 1) / 2);   // cada 2 niveles: +1 RE, EM y Rezo

  const MOD_FUERZA = { 2:-4, 3:-2, 4:0, 5:0, 6:2, 7:4, 8:6, 9:9, 10:14, 11:18 };
  const pvBase  = 35 + (MOD_FUERZA[fuerza] ?? 0);
  const pvRoll  = estado.pvRoll || 0;
  const pvExtra = pueblo?.dado_pv_extra ? (estado.pvExtra || 0) : 0;
  // La Fuerza limita los PV; solo Gigante puede superar ese máximo
  const MAX_PV  = { 2:40, 3:50, 4:50, 5:60, 6:64, 7:68, 8:72, 9:78, 10:86, 11:94 };
  const pv      = Math.min(pvBase + pvRoll + pvExtra + (estado.pvComprados || 0), MAX_PV[fuerza] ?? Infinity) + (mods.pv_bonus || 0);

  const reaccion  = agilidad + intel + (mods.reaccion_bonus || 0);
  const psangre   = pv;
  const re        = 1 + medioNivel;   // Reserva de Experiencia
  const bonusEMFe = fe === 1 ? 8 : fe === 2 ? 4 : 0;
  const esencia   = intel + sabid + bonusEMFe + medioNivel + (mods.esencia_bonus || 0)
                  + Math.floor((s[EM_CLASE[estado.claseMago]] || 0) / 2);
  const defMagia  = { 3: 1, 4: 2, 5: 3 }[fe] || 0;   // Defensa Pasiva contra magia
  // Puntos de Rezo: 4 con Fe 4, 6 con Fe 5 (si tiene la habilidad). Bendecir suma 2, solo para bendiciones
  const puedeRezar = nivelHab('Rezo') > 0 && fe >= 4;
  const ptosRezo   = puedeRezar ? (fe === 5 ? 6 : 4) + medioNivel + (pueblo?.rezo_bonus || 0)
    + (estado.especializaciones?.['Rezo'] === 'Bendecir' ? 2 : 0) : 0;
  const dinero     = estado.dineroRoll === null || estado.dineroRoll === undefined ? null
    : (10 + estado.dineroRoll) * (mods.dinero_mult || 1);
  const ptosCultura = calcularPuntosCultura(sabid, pueblo?.cultura_especial);

  const vc1b = mods.vc1_bonus || 0;
  const vc2b = mods.vc2_bonus || 0;
  // VC1: mitad de los PV en el cuerpo, un cuarto en cabeza y extremidades. VC2: la mitad del VC1
  const valores = vc1 => ({ vc1: vc1 + vc1b, vc2: Math.floor(vc1 / 2) + vc2b });
  const extremidad = valores(Math.floor(pv / 4));
  const vc = { cabeza: extremidad, pecho: valores(Math.floor(pv / 2)), brazos: extremidad, piernas: extremidad };

  return { pv, pvBase, pvExtra, reaccion, psangre, re, dinero, esencia, defMagia, ptosRezo, ptosCultura, vc,
           pvMax: MAX_PV[fuerza] ?? 0 };
}
