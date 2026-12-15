// crear.js — lógica del wizard de creación de personaje
import { cargarDatos } from './api.js';
import { estado, guardar, exportarJSON, calcularBase, calcularDerivados,
         tablaCarac, costePts, puntosCaracGastados,
         costeHab, puntosHabGastados, calcularPuntosCultura,
         puntosCulturaGastados, TABLA_HAB, basePueblo, nivelBase, nivelHab,
         minCarac, chequeoTexto, MAGIAS, ARMA_PUEBLO, ARMA_ESCUDO4,
         slotsIdioma, IDIOMAS_HAB, calcularModsVentajas, cargar,
         costoTramo, requisitoArcano, dificultadDe } from './estado.js';
import { iniciarGuardados, guardarEnLista } from './guardados.js';

let DATOS = null;
let puebloActual = null;
let pasoActual  = 0;

// Estado local del sistema de ventajas
const vd = {
  defectosElegidos: [],   // [{ id, azar: bool }]
  ventajasElegidas: [],   // [{ id, costoFinal }]
};

// ── INIT ──────────────────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', async () => {
  try {
    DATOS = await cargarDatos();
    construirPuebloSelect();
    construirCaracteristicas();
    construirHabilidadesGenerales();
    construirVentajasDefectos();
    iniciarMMR();
    const habia = cargar();
    if (estado.nivel > 1) { window.location.replace('/subir'); return; }   // el nivel 1 ya no se toca
    if (habia) restaurarPersonaje();   // al volver desde la hoja
    conectarEventos();
    iniciarGuardados(DATOS);
    irAPaso(0);
  } catch (e) {
    alert('Error al cargar los datos: ' + e.message);
  }
});

// Al volver con "atrás" el navegador puede mostrar la página como estaba antes de subir de nivel
window.addEventListener('pageshow', e => {
  if (e.persisted && JSON.parse(sessionStorage.getItem('sm_personaje') || '{}').nivel > 1) window.location.reload();
});

// ── PUEBLO SELECT ─────────────────────────────────────────────────────────────
function construirPuebloSelect() {
  const sel = document.getElementById('sel-pueblo');
  for (const nombre of Object.keys(DATOS.pueblos)) {
    const op = document.createElement('option');
    op.value = nombre; op.textContent = nombre;
    sel.appendChild(op);
  }
}

function onPuebloChange() {
  const nombre = document.getElementById('sel-pueblo').value;
  if (!nombre) return;
  estado.pueblo = nombre;

  // Reset primero — antes de cualquier render
  estado.habilidadesPueblo = [];
  estado.armaElegida       = '';
  estado.habilidades       = {};
  estado.cultura           = {};
  estado.idiomasElegidos   = {};
  estado.hechizos          = [];
  estado.maestrias         = {};
  mmr.tipoMagia         = null;
  mmr.hechizosElegidos  = [];
  mmr.maestriasElegidas = {};
  estado.especializaciones = {};
  const comunes = DATOS.religionesPueblo[nombre] || [];
  estado.religion          = comunes.length === 1 ? comunes[0] : null;
  elegirDiosUnico();
  estado.bendiciones       = [];
  estado.canciones         = [];
  estado.claseMago         = null;
  estado.hechizoClase      = null;
  // Costos, requisitos y prohibiciones de las ventajas dependen del pueblo
  vd.ventajasElegidas      = [];
  estado.ventajas          = [];
  estado.ventajasOpc       = {};
  estado.habViajero        = '';

  // Inicializar características en su mínimo
  DATOS.caracteristicas.forEach(c => { estado.caracteristicas[c] = minCarac(c, DATOS.pueblos[nombre]); });

  // Si ya había tirado los PV, agregar el dado extra del nuevo pueblo
  if (DATOS.pueblos[nombre].dado_pv_extra && estado.pvRoll !== null && estado.pvExtra === null) {
    estado.pvExtra = Math.ceil(Math.random() * 6);
  }

  renderPueblo();
}

/** Reconstruye el wizard a partir de un personaje guardado */
function restaurarPersonaje() {
  if (!DATOS.pueblos[estado.pueblo]) return;
  puebloActual = DATOS.pueblos[estado.pueblo];
  document.getElementById('inp-nombre').value = estado.nombre || '';
  document.getElementById('sel-pueblo').value = estado.pueblo;

  vd.ventajasElegidas = (estado.ventajas || [])
    .map(id => DATOS.ventajas.find(v => v.id === id)).filter(Boolean)
    .map(v => ({ id: v.id, costoFinal: costoVentajaParaPueblo(v) }));
  estado.defectos = (estado.defectos || []).filter(id => DATOS.defectos.some(d => d.id === id));
  vd.defectosElegidos = estado.defectos
    .map(id => ({ id, azar: (estado.defectosAzar || []).includes(id) }));

  mmr.tipoMagia         = (estado.hechizos || [])[0]?.tipo || null;
  mmr.hechizosElegidos  = (estado.hechizos || []).filter(h => !h.gratis
    && listaHechizos(h.tipo).some(x => x.nombre === h.nombre));
  // Descarta lo que no exista en el manual (personajes guardados con listas anteriores)
  mmr.maestriasElegidas = Object.fromEntries(Object.entries(estado.maestrias || {}).map(([arma, ms]) =>
    [arma, ms.filter(m => DATOS.maestrias.some(x => x.nombre === m.nombre && x.costo === m.costo && x.armas.includes(arma)))]));
  estado.maestrias   = mmr.maestriasElegidas;
  estado.bendiciones = (estado.bendiciones || []).filter(id => DATOS.bendiciones.some(b => b.id === id));
  if (!DATOS.religiones[estado.religion]) { estado.religion = null; estado.dios = null; }

  // Personajes guardados antes de que existieran los mínimos
  DATOS.caracteristicas.forEach(c => {
    estado.caracteristicas[c] = Math.max(minCarac(c, puebloActual), estado.caracteristicas[c] || 0);
  });

  // Primero los límites de Fe (dependen del pueblo y las ventajas), después el valor
  const inpFe = document.getElementById('inp-fe');
  inpFe.value = estado.fe || 3;
  renderPueblo();
  renderDefectos();
}

/** Dibuja todo lo que depende del pueblo, sin modificar las elecciones */
function renderPueblo() {
  const nombre = estado.pueblo;
  puebloActual = DATOS.pueblos[nombre];

  // Render
  construirHabilidadesGenerales();
  renderCaracteristicas();
  actualizarPtosHab();
  construirHabilidadesPueblo();
  actualizarDerivados();
  renderVentajas();
  renderReligion();
  renderDinero();
  actualizarPendientes();

  // Mostrar ficha completa del pueblo
  // Buscar o crear el contenedor de info — siempre dentro del card del select de pueblo
  let infoCont = document.getElementById('info-pueblo-contenido');
  if (!infoCont) {
    // Insertar justo después del row que contiene el select de pueblo
    const selPueblo = document.getElementById('sel-pueblo');
    const parentCard = selPueblo?.closest('.card') || selPueblo?.parentElement?.parentElement;
    if (parentCard) {
      const wrapper = document.createElement('div');
      wrapper.id    = 'info-pueblo-card';
      wrapper.style.cssText = 'margin-top:12px;border-top:1px solid var(--border);padding-top:12px';
      wrapper.innerHTML = '<div id="info-pueblo-contenido"></div>';
      parentCard.appendChild(wrapper);
      infoCont = document.getElementById('info-pueblo-contenido');
    }
  }
  if (!infoCont) return; // no se pudo encontrar dónde insertar
  const btnPV = document.getElementById('btn-tirar-pv');
  if (btnPV && estado.pvRoll === null) btnPV.textContent = puebloActual.dado_pv_extra ? 'Tirar vida: 3d6 + 1d6' : 'Tirar vida: 3d6';
  document.getElementById('pv-nota').textContent = puebloActual.dado_pv_extra ? `El 1d6 extra es por ser ${estado.pueblo}.` : '';
  const p        = puebloActual;
  const especial = p.especial || [];

  // Habilidades de pueblo (sin "Tipo de Arma a Elegir", que se muestra aparte)
  const habsPueblo = p.habilidades_pueblo.filter(h => h !== 'Tipo de Arma a Elegir');
  const tieneArma  = p.habilidades_pueblo.includes('Tipo de Arma a Elegir');

  infoCont.innerHTML = `
    <div class="pueblo-ficha">

      <div class="pueblo-ficha-stats">
        <div class="pueblo-stat-box">
          <div class="pueblo-stat-label">Puntos de Características</div>
          <div class="pueblo-stat-val">${p.puntos_carac}</div>
        </div>
        <div class="pueblo-stat-box">
          <div class="pueblo-stat-label">Puntos de Habilidades</div>
          <div class="pueblo-stat-val">${p.puntos_hab}</div>
        </div>
        <div class="pueblo-stat-box">
          <div class="pueblo-stat-label">Fe mínima</div>
          <div class="pueblo-stat-val">${p.fe_min ?? 2}</div>
        </div>
      </div>

      <div class="pueblo-ficha-caracs">
        ${p.destacadas.length ? `
        <div class="pueblo-carac-grupo">
          <span class="pueblo-carac-titulo dest">★ Destacadas</span>
          <span class="pueblo-carac-chips">
            ${p.destacadas.map(c => `<span class="chip chip-dest">${c}</span>`).join('')}
          </span>
          <span class="pueblo-carac-nota">Máx. 9 · tabla con bonificador</span>
        </div>` : ''}
        ${p.penalizadas.length ? `
        <div class="pueblo-carac-grupo">
          <span class="pueblo-carac-titulo pen">↓ Penalizadas</span>
          <span class="pueblo-carac-chips">
            ${p.penalizadas.map(c => `<span class="chip chip-pen">${c}</span>`).join('')}
          </span>
          <span class="pueblo-carac-nota">Máx. 8 · tabla con penalización</span>
        </div>` : ''}
      </div>

      <div class="pueblo-ficha-habs">
        <div class="pueblo-hab-titulo">Habilidades del pueblo (elegís 3) — en nivel 5</div>
        <div class="pueblo-hab-chips">
          ${tieneArma ? `<span class="chip chip-arma">⚔ Tipo de Arma a Elegir</span>` : ''}
          ${habsPueblo.map(h => `<span class="chip chip-hab">${h}</span>`).join('')}
        </div>
      </div>

      ${especial.length ? `
      <div class="pueblo-ficha-especial">
        <div class="pueblo-hab-titulo">Reglas especiales</div>
        <ul class="pueblo-especial-list">
          ${especial.map(e => `<li>${e}</li>`).join('')}
        </ul>
      </div>` : ''}

      <div class="pueblo-ficha-habs">
        <div class="pueblo-hab-titulo">Idiomas del pueblo</div>
        <div class="pueblo-hab-chips">
          ${(DATOS.idiomasPueblo?.[nombre]?.nativos || []).map(i =>
            `<span class="chip chip-dest" title="Idioma nativo">🗣 ${i}</span>`).join('')}
          ${(DATOS.idiomasPueblo?.[nombre]?.conocidos || []).map(i =>
            `<span class="chip chip-hab" title="Conocido">📖 ${i}</span>`).join('')}
        </div>
      </div>

    </div>`;

  document.getElementById('info-pueblo-card').style.display = 'block';
}

// ── RELIGIÓN ──────────────────────────────────────────────────────────────────
function elegirDiosUnico() {
  const dioses = DATOS.religiones[estado.religion]?.dioses || [];
  estado.dios = dioses.length === 1 ? dioses[0] : null;
}

/** Religión y dios principal (paso 1). Con Fe 3 o más es obligatorio elegir religión. */
function renderReligion() {
  const cont = document.getElementById('religion-wrap');
  if (!cont || !puebloActual) return;
  ocultarTooltip();   // el botón que lo mostraba se va a volver a crear
  const comunes = DATOS.religionesPueblo[estado.pueblo] || [];
  const otras   = Object.keys(DATOS.religiones).filter(r => !comunes.includes(r));
  const dioses  = DATOS.religiones[estado.religion]?.dioses || [];
  const boton   = (tipo, nombre, info) => `
    <button type="button" class="dios-btn ${estado[tipo] === nombre ? 'selected' : ''}" data-${tipo}="${nombre}" aria-pressed="${estado[tipo] === nombre}">
      ${nombre}<small>${info.rasgo}</small></button>`;
  const grupo   = lista => `<div class="dios-grupo">${lista.map(r => boton('religion', r, DATOS.religionesInfo[r])).join('')}</div>`;
  const elegido = (nombre, info) => `<p><b>${nombre}:</b> ${info.texto}${info.magia ? ` <b>Magia:</b> ${info.magia}` : ''}</p>`;

  cont.innerHTML = `
    <label>Religión${estado.fe >= 3 ? '' : ' (opcional con Fe 1–2)'}</label>
    <div class="dios-ayuda">Comunes en tu pueblo</div>${grupo(comunes)}
    <div class="dios-ayuda">Otras, con una buena historia</div>${grupo(otras)}
    ${dioses.length > 1 ? `
      <label>Dios principal</label>
      <div class="dios-ayuda">Es al que le reza tu personaje. Si tenés Rezo, de él salen tus bendiciones.</div>
      <div class="dios-grupo">${dioses.map(d => boton('dios', d, DATOS.diosesInfo[d])).join('')}</div>` : ''}
    ${estado.religion ? `<div class="dios-elegido">
      ${elegido(estado.religion, DATOS.religionesInfo[estado.religion])}
      ${dioses.length > 1 && estado.dios ? elegido(estado.dios, DATOS.diosesInfo[estado.dios]) : ''}</div>` : ''}`;

  const elegir = (tipo, nombre) => {
    estado[tipo] = estado[tipo] === nombre ? null : nombre;   // otro clic lo quita
    if (tipo === 'religion') { elegirDiosUnico(); estado.bendiciones = []; }
    renderReligion();
    cont.querySelector(`[data-${tipo}="${nombre}"]`).focus({ preventScroll: true });
    ocultarTooltip();
    actualizarPendientes();
  };
  cont.querySelectorAll('.dios-btn').forEach(btn => {
    const tipo   = btn.dataset.dios ? 'dios' : 'religion';
    const nombre = btn.dataset[tipo];
    const info   = tipo === 'dios' ? DATOS.diosesInfo[nombre] : DATOS.religionesInfo[nombre];
    const suyos  = DATOS.religiones[nombre]?.dioses || [];
    const lista  = suyos.length > 1
      ? ['Dioses', suyos.map(d => `${d} (${DATOS.diosesInfo[d].rasgo})`)]
      : ['Bendiciones que da', DATOS.bendiciones.filter(b => b.dios === nombre).map(b => b.nombre)];
    adjuntarTooltip(btn, `<div class="tt-nombre">${nombre}</div><div class="tt-desc">${info.texto}</div>
      ${info.magia ? `<div class="tt-section">Qué piensan de la magia</div><div>${info.magia}</div>` : ''}
      <div class="tt-section">${lista[0]}</div><div>${lista[1].join(', ')}</div>`);
    btn.addEventListener('click', () => elegir(tipo, nombre));
  });
}

// ── DINERO Y EQUIPAMIENTO ─────────────────────────────────────────────────────
function renderDinero() {
  const cont = document.getElementById('dinero-wrap');
  if (!cont) return;
  const { dinero } = calcularDerivados(puebloActual, calcularModsVentajas());
  cont.innerHTML = `
    <div class="sub-titulo">Dinero (monedas de plata)</div>
    <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:12px">
      <button class="btn btn-outline btn-sm" id="btn-dinero" ${dinero === null ? '' : 'disabled'}>${dinero === null ? 'Tirar dinero: 10 + 4d6' : 'Tirada realizada'}</button>
      <span class="font-cinzel text-gold" id="dinero-val">${dinero === null ? '' : dinero + ' monedas de plata'}</span>
    </div>
    <div class="sub-titulo">Equipamiento (elegí una opción)</div>
    ${DATOS.equipamiento.map((t, i) => `
      <label style="display:flex;gap:8px;align-items:flex-start;margin:6px 0;font-size:.88rem;cursor:pointer">
        <input type="radio" name="equipo" value="${i}" style="width:auto;margin-top:4px" ${estado.equipamiento === i ? 'checked' : ''}>
        <span><b>Opción ${i + 1}.</b> ${t}</span></label>`).join('')}`;
  document.getElementById('btn-dinero').addEventListener('click', () => {
    if (estado.dineroRoll !== null) return;
    estado.dineroRoll = [1,2,3,4].reduce(acc => acc + Math.ceil(Math.random() * 6), 0);
    renderDinero();
    actualizarPendientes();
  });
  cont.querySelectorAll('[name=equipo]').forEach(r => r.addEventListener('change', () => {
    estado.equipamiento = parseInt(r.value);
    actualizarPendientes();
  }));
}

// ── CARACTERÍSTICAS ───────────────────────────────────────────────────────────
function construirCaracteristicas() {
  const cont = document.getElementById('cont-caracts');
  cont.innerHTML = '';
  DATOS?.caracteristicas?.forEach(nombre => {
    const div = document.createElement('div');
    div.className = 'carac-item';
    div.dataset.carac = nombre;
    div.innerHTML = `
      <span class="carac-label">${nombre}</span>
      <div class="carac-controls">
        <button data-dir="-1" data-carac="${nombre}">−</button>
        <span class="carac-val" id="cv_${safeid(nombre)}">2</span>
        <button data-dir="1"  data-carac="${nombre}">+</button>
      </div>`;
    cont.appendChild(div);
  });
}

const caracLegendaria = () => estado.ventajas.includes('carac_legendaria')
  ? DATOS.ventajas.find(v => v.id === 'carac_legendaria').opciones[estado.ventajasOpc.carac_legendaria]?.carac : null;

/** Máximo al crear: 8, 9 las destacadas, 10 la elegida con Característica Legendaria */
function maxCarac(nombre) {
  if (nombre === caracLegendaria()) return 10;
  return (puebloActual.destacadas || []).includes(nombre) ? 9 : 8;
}

function cambiarCaracteristica(nombre, dir) {
  if (!puebloActual) return;
  const tabla     = tablaCarac(nombre, puebloActual);
  const valActual = estado.caracteristicas[nombre] || 2;
  const valNuevo  = valActual + dir;
  const maxVal    = maxCarac(nombre);
  if (valNuevo < minCarac(nombre, puebloActual) || valNuevo > maxVal) return;

  if (dir > 0) {
    const costoActual = tabla[valActual] ?? 0;
    const costoNuevo  = tabla[valNuevo]  ?? 9999; // 9999 si el valor no está en tabla → bloquea
    const diferencia  = costoNuevo - costoActual;
    const disponibles = puebloActual.puntos_carac - puntosCaracGastados(puebloActual);
    if (diferencia > disponibles) return;
  }

  estado.caracteristicas[nombre] = valNuevo;
  renderCaracteristicas();
  actualizarDerivados();
  actualizarChequeos();
  actualizarResumenPuntos(); // los requisitos de ventajas pueden cambiar
}

function renderCaracteristicas() {
  if (!puebloActual) return;
  const total    = puebloActual.puntos_carac;
  const gastados = puntosCaracGastados(puebloActual);
  const resto    = total - gastados;

  DATOS.caracteristicas.forEach(nombre => {
    const val  = estado.caracteristicas[nombre] || 2;
    const dest = (puebloActual.destacadas  || []).includes(nombre);
    const pen  = (puebloActual.penalizadas || []).includes(nombre);
    const item = document.querySelector(`.carac-item[data-carac="${nombre}"]`);
    if (!item) return;

    item.classList.toggle('destacada', dest);
    item.classList.toggle('penalizada', pen);

    const lbl = item.querySelector('.carac-label');
    lbl.innerHTML = nombre
      + (dest ? ' <span class="carac-tag dest">★</span>' : '')
      + (pen  ? ' <span class="carac-tag pen">↓</span>'  : '');

    document.getElementById('cv_' + safeid(nombre)).textContent = val;

    const tabla    = tablaCarac(nombre, puebloActual);
    const maxVal   = maxCarac(nombre);
    const btnMinus = item.querySelector('button[data-dir="-1"]');
    const btnPlus  = item.querySelector('button[data-dir="1"]');
    if (btnMinus) btnMinus.disabled = val <= minCarac(nombre, puebloActual);
    if (btnPlus) {
      const costoActual    = tabla[val]   ?? 0;
      const costoSiguiente = tabla[val+1] ?? 9999;
      const costeSubir     = costoSiguiente - costoActual;
      btnPlus.disabled = val >= maxVal || costeSubir > resto;
    }
  });

  const el = document.getElementById('pts-carac-info');
  if (el) el.innerHTML = `Disponibles: <span class="num ${resto < 0 ? 'danger' : ''}">${resto}</span> / ${total}`;
}

// ── HABILIDADES DEL PUEBLO ───────────────────────────────────────────────────
function construirHabilidadesPueblo() {
  if (!puebloActual) return;
  const cont = document.getElementById('cont-habs-pueblo');
  cont.innerHTML = '';

  puebloActual.habilidades_pueblo.forEach(nombre => {
    const esArma  = nombre === ARMA_PUEBLO || nombre === ARMA_ESCUDO4;
    const formula = esArma ? '— elegí un tipo de arma' : (DATOS.habilidades[nombre] || '');

    const div = document.createElement('div');
    div.className = 'hab-check' + (estado.habilidadesPueblo.includes(nombre) ? ' selected' : '');
    div.dataset.hab = nombre;
    div.innerHTML = `
      <span class="check-box">✓</span>
      <span class="hab-name">${nombre}</span>
      <span class="hab-formula">${formula}</span>`;
    div.addEventListener('click', () => toggleHabPueblo(nombre, div));
    cont.appendChild(div);
  });

  renderViajero(cont);

  // Select de arma según restricciones del pueblo
  document.getElementById('arma-select-wrap').innerHTML = `
    <div class="arma-select" id="arma-select-inner"><label>Tipo de arma:</label>
      <select id="sel-arma"></select></div>`;
  document.getElementById('sel-arma').addEventListener('change', e => {
    estado.armaElegida = e.target.value;
    // Refrescar tabla de habilidades para mostrar el nivel gratis del arma elegida
    marcarEstrellasPueblo();
    actualizarPendientes();
  });
  actualizarSelectArma();
  document.getElementById('info-hab-pueblo').textContent =
    `${estado.habilidadesPueblo.length} / 3 seleccionadas`;
}

/** Ventaja Viajero: una de las 3 principales puede ser de otro pueblo (no para tener dos de armas) */
function renderViajero(cont) {
  if (!estado.ventajas.includes('viajero')) return;
  const propias = puebloActual.habilidades_pueblo;
  const otras = [...new Set(Object.values(DATOS.pueblos).flatMap(p => p.habilidades_pueblo))]
    .filter(h => !propias.includes(h) && ![ARMA_PUEBLO, ARMA_ESCUDO4].includes(h) && !(eligeArma() && ARMAS_TODAS.includes(h)))
    .sort((a, b) => a.localeCompare(b));
  const div = document.createElement('div');
  div.className = 'hab-check' + (estado.habViajero ? ' selected' : '');
  div.innerHTML = `<span class="check-box">✓</span><span class="hab-name">Viajero</span>
    <select id="sel-viajero" style="flex:1;min-width:0"><option value="">— Habilidad de otro pueblo —</option>
      ${otras.map(h => `<option value="${h}" ${h === estado.habViajero ? 'selected' : ''}>${h}</option>`).join('')}</select>`;
  div.querySelector('select').addEventListener('change', e => {
    quitarViajero();
    if (e.target.value && estado.habilidadesPueblo.length < 3) {
      estado.habViajero = e.target.value;
      estado.habilidadesPueblo.push(e.target.value);
    }
    construirHabilidadesPueblo();
    actualizarPendientes();
  });
  cont.appendChild(div);
}

function quitarViajero() {
  estado.habilidadesPueblo = estado.habilidadesPueblo.filter(h => h !== estado.habViajero);
  estado.habViajero = '';
}

const eligeArma = () => [ARMA_PUEBLO, ARMA_ESCUDO4].some(h => estado.habilidadesPueblo.includes(h));

/** Muestra el select de arma si corresponde y descarta un arma que ya no sea válida */
function actualizarSelectArma() {
  const conEscudo = estado.habilidadesPueblo.includes(ARMA_ESCUDO4);
  const tipos = tiposArmaParaPueblo().filter(a => !conEscudo || a !== 'Escudos');
  if (!eligeArma() || !tipos.includes(estado.armaElegida)) estado.armaElegida = '';
  const sel = document.getElementById('sel-arma');
  sel.innerHTML = '<option value="">— Elegí —</option>'
    + tipos.map(a => `<option value="${a}">${a}</option>`).join('');
  sel.value = estado.armaElegida;
  document.getElementById('arma-select-inner').classList.toggle('visible', eligeArma());
}

function tiposArmaParaPueblo() {
  if (!puebloActual) return DATOS.tiposArma;
  if (puebloActual.tipos_arma_disponibles === 'sin_pesadas') return DATOS.tiposArmaSinPesadas;
  if (puebloActual.tipos_arma_disponibles === 'sin_arcos')   return DATOS.tiposArmaSinArcos;
  return DATOS.tiposArma;
}

function toggleHabPueblo(nombre, el) {
  const ya = estado.habilidadesPueblo.includes(nombre);
  if (ya) {
    estado.habilidadesPueblo = estado.habilidadesPueblo.filter(h => h !== nombre);
    el.classList.remove('selected');
  } else {
    // Las dos opciones de arma no pueden elegirse juntas
    const deArmas = [ARMA_PUEBLO, ARMA_ESCUDO4].includes(nombre);
    if (deArmas && (eligeArma() || ARMAS_TODAS.includes(estado.habViajero))) return;
    if (estado.habilidadesPueblo.length >= 3) return;
    estado.habilidadesPueblo.push(nombre);
    el.classList.add('selected');
  }
  actualizarSelectArma();
  document.getElementById('info-hab-pueblo').textContent =
    `${estado.habilidadesPueblo.length} / 3 seleccionadas`;
  actualizarPendientes();
}

// ── HABILIDADES GENERALES ────────────────────────────────────────────────────
function construirHabilidadesGenerales() {
  const tbody = document.querySelector('#tabla-habs tbody');
  if (!tbody) { console.error('No se encontró #tabla-habs tbody — revisá crear.html'); return; }
  tbody.innerHTML = '';

  Object.entries(DATOS.habilidades).forEach(([nombre, formula]) => {
    const esCultura = (DATOS.habilidadesCultura || []).includes(nombre);
    const esIdioma  = IDIOMAS_HAB.includes(nombre);
    const tr = document.createElement('tr');
    tr.dataset.hab = nombre;

    // Especialización: idioma usa select especial, resto usa input texto
    const especCell = esIdioma
      ? `<td><div class="espec-cell"></div><div class="idioma-cell" data-hab="${nombre}"></div></td>`
      : `<td class="espec-cell"></td>`;

    tr.innerHTML = `
      <td class="pueblo-star" id="star_${safeid(nombre)}"></td>
      <td>${nombre}${esCultura ? ' <span class="cultura-dot" title="Habilidad de Conocimiento">📚</span>' : ''}</td>
      ${especCell}
      <td style="text-align:center">
        <span class="nivel-pueblo-base" id="base_${safeid(nombre)}"
          style="display:none;color:var(--gold);font-size:.75rem;margin-right:2px">5+</span>
        <input type="number" min="0" max="8" value="0"
          class="pts-input" data-hab="${nombre}" data-es-cultura="${esCultura}"
          style="width:46px;text-align:center" title="Niveles extra totales (máx. 8)" />
      </td>
      <td class="cultura-split-cell" id="split_${safeid(nombre)}">${esCultura ? '<span style="font-size:.75rem;color:var(--muted)">—</span>' : ''}</td>
      <td style="text-align:center;font-size:.8rem;color:var(--muted)" id="costo_${safeid(nombre)}">—</td>
      <td class="formula-cell">${formula}</td>
      <td class="chequeo-val" id="chq_${safeid(nombre)}">—</td>`;
    tr.querySelector('.pts-input').value = estado.habilidades[nombre] || 0;
    tbody.appendChild(tr);
  });

  if (tbody.dataset.eventos) return;   // la tabla se redibuja, los eventos se conectan una vez
  tbody.dataset.eventos = '1';
  tbody.addEventListener('input', e => {
    if (e.target.classList.contains('pts-input')) {
      const h         = e.target.dataset.hab;
      // Escribiendo a mano se podía pasar el límite (y salía gratis)
      const pedido    = parseInt(e.target.value) || 0;
      const totalExtra= Math.min(maxExtra(h), Math.max(0, pedido));
      if (totalExtra !== pedido) e.target.value = totalExtra;
      estado.habilidades[h] = totalExtra;

      if (e.target.dataset.esCultura === 'true') {
        // Auto-split: primero cultura, luego hab
        estado.cultura[h] = calcularCulturaAuto(h, totalExtra);
      }

      actualizarChequeo(h);
      actualizarCostoHab(h);
      actualizarSplitCultura(h);
      actualizarPtosHab();
      actualizarPtosCultura();
      actualizarExclusiones();
      if (IDIOMAS_HAB.includes(h)) renderIdiomaSelects();
      // Estas dan niveles gratis en otras habilidades (Conoc. Religioso, Teoría, Esquivar…)
      if (h === REZO || MAGIAS.includes(h) || ARMAS_TODAS.includes(h)) marcarEstrellasPueblo();
      // Refrescar MMR si cambian habilidades relevantes
      if (['Magia Blanca','Magia Negra','Magia Arcana','Rezo'].includes(h) ||
          obtenerArmasConMaestria().some(a => a.nombre === h)) {
        actualizarMMRTabs();
      }
    }
  });
}

/** Auto-reparte el total de niveles extra entre cultura (primero) y hab (resto) */
function calcularCulturaAuto(nombre, totalExtra) {
  if (!puebloActual) return 0;
  const puebloBase  = nivelBase(nombre);
  const sabid       = estado.caracteristicas['Sabiduría'] || 0;
  const mods        = calcularModsVentajas();
  const disponibles = calcularPuntosCultura(sabid, puebloActual.cultura_especial)
                    + (mods.pts_cultura || 0);

  // Puntos de cultura gastados en OTRAS habilidades (no la actual)
  const gastadosSinEsta = Object.entries(estado.cultura).reduce((acc, [h, c]) => {
    if (h === nombre || !c) return acc;
    const base = nivelBase(h);
    return acc + Math.max(0, (TABLA_HAB[base + c] ?? 0) - (TABLA_HAB[base] ?? 0));
  }, 0);
  const culturaRestante = disponibles - gastadosSinEsta;

  // Máximo de niveles cubribles con cultura (monotónicamente creciente → podemos hacer loop directo)
  let maxCultura = 0;
  for (let n = 1; n <= totalExtra; n++) {
    const costo = Math.max(0, (TABLA_HAB[puebloBase + n] ?? 0) - (TABLA_HAB[puebloBase] ?? 0));
    if (costo <= culturaRestante) maxCultura = n;
    else break;
  }
  return maxCultura;
}

// ── EXCLUSIONES MAGIA / REZO ──────────────────────────────────────────────────
const REZO   = 'Rezo';

/** Niveles extra que admite una habilidad: tope (8, o 9 con ciertas ventajas) menos la base del pueblo */
function maxExtra(nombre) {
  const mods = calcularModsVentajas();
  let tope = 8;
  if (nombre === REZO) tope = mods.rezo_max;
  else if (MAGIAS.includes(nombre)) tope = Math.min(mods.magia_max, puebloActual?.magia_max ?? Infinity);
  else if (ARMAS_TODAS.includes(nombre)) {
    const otraEn = n => ARMAS_TODAS.some(a => a !== nombre && nivelHab(a) >= n);
    // Maestro de Armas: un solo tipo de arma en 9. Athrian: uno solo en 8 o más.
    if (HAB_COMBATE.includes(nombre) && mods.arma_max === 9 && !otraEn(9)) tope = 9;
    if (puebloActual?.arma_alta_unica && otraEn(8)) tope = 7;
  }
  return Math.max(0, tope - nivelBase(nombre));
}

function actualizarExclusiones() {
  const magiasActivas = MAGIAS.filter(m => nivelHab(m) > 0);
  const rezoActivo    = nivelHab(REZO) > 0;
  const tieneAlgunaMagia = magiasActivas.length > 0;

  MAGIAS.forEach(m => {
    const inp = document.querySelector(`.pts-input[data-hab="${m}"]`);
    const tr  = document.querySelector(`tr[data-hab="${m}"]`);
    if (!inp || !tr) return;

    // Bloquear si ya hay otra magia activa O si hay rezo
    const otraMagiaActiva = magiasActivas.some(a => a !== m) && nivelHab(m) === 0;
    const bloqueadoPorRezo = rezoActivo && nivelHab(m) === 0;
    const bloqueado = otraMagiaActiva || bloqueadoPorRezo;

    inp.disabled = bloqueado;
    tr.classList.toggle('hab-bloqueada', bloqueado);
    if (bloqueado) {
      const razon = bloqueadoPorRezo ? 'No compatible con Rezo' : `Ya elegiste ${magiasActivas[0]}`;
      inp.title = razon;
      tr.title  = razon;
    } else {
      inp.title = 'Niveles extra totales (máx. 8)';
      tr.title  = '';
    }
  });

  // Bloquear Rezo si hay alguna magia activa
  const inpRezo = document.querySelector(`.pts-input[data-hab="${REZO}"]`);
  const trRezo  = document.querySelector(`tr[data-hab="${REZO}"]`);
  if (inpRezo && trRezo) {
    const bloqueado = tieneAlgunaMagia && nivelHab(REZO) === 0;
    inpRezo.disabled = bloqueado;
    trRezo.classList.toggle('hab-bloqueada', bloqueado);
    if (bloqueado) {
      const razon = `No compatible con ${magiasActivas[0]}`;
      inpRezo.title = razon;
      trRezo.title  = razon;
    } else {
      inpRezo.title = 'Niveles extra totales (máx. 8)';
      trRezo.title  = '';
    }
  }
}
/** Un idioma por cada habilidad Idioma (más uno en nivel 4 con Facilidad), sin repetir los del pueblo */
function renderIdiomaSelects() {
  const pd           = DATOS.idiomasPueblo?.[estado.pueblo] || {};
  const sabidos      = [...(pd.nativos || []), ...(pd.conocidos || [])];
  const slots        = slotsIdioma();
  const elegidos     = estado.idiomasElegidos = Object.fromEntries(
    slots.map(s => [s.key, estado.idiomasElegidos?.[s.key] || '']));

  IDIOMAS_HAB.forEach((hab, i) => {
    // Idioma 2 y 3 aparecen recién cuando el anterior tiene nivel
    const fila = document.querySelector(`#tabla-habs tr[data-hab="${hab}"]`);
    const cell = fila?.querySelector('.idioma-cell');
    if (!cell) return;
    fila.style.display = i === 0 || nivelHab(hab) > 0 || nivelHab(IDIOMAS_HAB[i - 1]) > 0 ? '' : 'none';
    const propios = slots.filter(s => s.key === hab || s.key === hab + ' (Facilidad)');
    cell.innerHTML = propios.map(s => {
      const usados = Object.entries(elegidos).filter(([k]) => k !== s.key).map(([, v]) => v);
      return `<select class="idioma-select" data-key="${s.key}" style="font-size:.78rem;padding:2px 4px;margin:1px 0;width:130px">
        <option value="">— Idioma (nv ${s.nivel}) —</option>
        ${DATOS.todosIdiomas.filter(x => !sabidos.includes(x) && !usados.includes(x))
          .map(x => `<option value="${x}" ${elegidos[s.key] === x ? 'selected' : ''}>${x}</option>`).join('')}</select>`;
    }).join('') || `<span style="font-size:.75rem;color:var(--muted);font-style:italic">Ya sabés: ${sabidos.join(', ')}</span>`;
    cell.querySelectorAll('select').forEach(sel => sel.addEventListener('change', () => {
      elegidos[sel.dataset.key] = sel.value;
      renderIdiomaSelects();
      actualizarPendientes();
    }));
  });
}

function actualizarSplitCultura(nombre) {
  const el = document.getElementById('split_' + safeid(nombre));
  if (!el) return;
  const esCultura = (DATOS.habilidadesCultura || []).includes(nombre);
  if (!esCultura) return;
  const total  = estado.habilidades[nombre] || 0;
  const cult   = estado.cultura[nombre]     || 0;
  const hab    = total - cult;
  if (total === 0) { el.innerHTML = '<span style="font-size:.75rem;color:var(--muted)">—</span>'; return; }
  el.innerHTML =
    `<span class="split-c" title="De Cultura">${cult}c</span>` +
    (hab > 0 ? ` <span style="color:var(--muted);font-size:.7rem">+</span> <span class="split-h" title="De Habilidades">${hab}h</span>` : '');
}

function actualizarTodosLosSplits() {
  (DATOS.habilidadesCultura || []).forEach(h => actualizarSplitCultura(h));
}

function actualizarPtosCultura() {
  if (!puebloActual) return;
  const sabid       = estado.caracteristicas['Sabiduría'] || 0;
  const mods        = calcularModsVentajas();
  const disponibles = calcularPuntosCultura(sabid, puebloActual.cultura_especial) + mods.pts_cultura;
  const gastados    = puntosCulturaGastados();
  const resto       = disponibles - gastados;

  let extraStr = mods.pts_cultura > 0 ? ` <span style="color:#9ac49a">(+${mods.pts_cultura} Estudioso)</span>` : '';
  const el = document.getElementById('pts-cultura-info');
  if (el) el.innerHTML =
    `📚 Cultura (Sab ${sabid}): ` +
    `<span class="num ${resto < 0 ? 'danger' : 'text-gold'}">${gastados}</span>` +
    ` / <span class="num">${disponibles}</span>${extraStr}` +
    (resto > 0 ? ` <span style="font-size:.78rem;color:var(--muted)">(${resto} libres)</span>` : '');
}

function actualizarCostoHab(nombre) {
  const cultExtra = estado.cultura[nombre] || 0;
  const habExtra  = Math.max(0, (estado.habilidades[nombre] || 0) - cultExtra);
  const base      = nivelBase(nombre);
  const desde     = base + cultExtra;
  const hasta     = desde + habExtra;
  const costo     = costoTramo(nombre, desde, hasta);
  const el        = document.getElementById('costo_' + safeid(nombre));
  if (el) el.textContent = costo > 0 ? costo + ' pts' : '—';
}

/** Al crear el personaje solo las habilidades principales llevan Especialización (una cada una) */
function renderEspecializaciones() {
  Object.keys(DATOS.habilidades).forEach(nombre => {
    const celda = document.querySelector(`tr[data-hab="${nombre}"] .espec-cell`);
    if (!celda) return;
    const especs = DATOS.especializaciones?.[nombre] || [];
    // Con "arma 4 + escudos 4" hay una única Especialización en armas: va en el arma
    const escudoSinEspec = nombre === 'Escudos' && estado.habilidadesPueblo.includes(ARMA_ESCUDO4);
    if (!basePueblo(nombre) || escudoSinEspec || !especs.length) {
      delete estado.especializaciones[nombre];
      celda.innerHTML = IDIOMAS_HAB.includes(nombre) ? '' : '<span class="text-muted">—</span>';
      return;
    }
    if (!especs.includes(estado.especializaciones[nombre])) delete estado.especializaciones[nombre];
    const val = estado.especializaciones[nombre] || '';
    celda.innerHTML = `<select class="espec-select" style="font-size:.78rem;padding:2px 4px;width:130px">
      <option value="">— Especialización —</option>
      ${especs.map(e => `<option value="${e}" ${val === e ? 'selected' : ''}>${e}</option>`).join('')}</select>`;
    celda.querySelector('select').addEventListener('change', e => {
      estado.especializaciones[nombre] = e.target.value;
      actualizarCostoHab(nombre);   // Talentoso abarata el arma
      actualizarPtosHab();
      if (IDIOMAS_HAB.includes(nombre)) renderIdiomaSelects();
      actualizarPendientes();
    });
  });
}

function actualizarChequeo(nombre) {
  const nivel = nivelHab(nombre);
  const el    = document.getElementById('chq_' + safeid(nombre));
  if (el) el.textContent = nivel > 0 ? chequeoTexto(DATOS.habilidades[nombre], estado.caracteristicas, nivel) : '—';
}

function actualizarChequeos() { Object.keys(DATOS.habilidades).forEach(actualizarChequeo); }

function actualizarPtosHab() {
  if (!puebloActual) return;
  const mods         = calcularModsVentajas();
  const totalBase    = puebloActual.puntos_hab;
  const gastados     = puntosHabBaseGastados();
  const gastadosComb = puntosHabCombateGastados();
  const gastadosLibre= puntosHabLibreGastados();
  const resto        = totalBase - gastados;

  let html = `Pts Habilidades: <span class="num ${resto < 0 ? 'danger' : ''}">${gastados}</span> / <span class="num">${totalBase}</span>`;

  if (mods.pts_hab_combate > 0) {
    const usados = Math.min(gastadosComb, mods.pts_hab_combate);
    html += ` &nbsp;·&nbsp; <span style="color:#aabcd4">⚔ Combate: ${usados}/${mods.pts_hab_combate}</span>`;
  }
  if (mods.pts_hab_libre > 0) {
    const usados = Math.min(gastadosLibre, mods.pts_hab_libre);
    html += ` &nbsp;·&nbsp; <span style="color:#9ac49a">🎯 Libre: ${usados}/${mods.pts_hab_libre}</span>`;
  }

  const el = document.getElementById('pts-hab-info');
  if (el) el.innerHTML = html;
  actualizarPendientes();
}

function marcarEstrellasPueblo() {
  Object.keys(DATOS.habilidades).forEach(nombre => {
    const base   = nivelBase(nombre);
    const starEl = document.getElementById('star_' + safeid(nombre));
    if (starEl) starEl.textContent = basePueblo(nombre) ? '⭐' : '';
    const baseEl = document.getElementById('base_' + safeid(nombre));
    if (baseEl) {
      baseEl.textContent   = base + '+';
      baseEl.style.display = base ? 'inline' : 'none';
      baseEl.title = basePueblo(nombre) === base ? 'Nivel gratis del pueblo' : 'Nivel gratis: la mitad de la habilidad que la otorga';
    }
  });
  renderEspecializaciones();

  actualizarMaxHabilidades();
  // El nivel gratis cambia cuánto cubre la Cultura
  DATOS.habilidadesCultura.forEach(h => {
    if (estado.habilidades[h]) estado.cultura[h] = calcularCulturaAuto(h, estado.habilidades[h]);
  });

  // Actualizar costos, chequeos y splits
  Object.keys(DATOS.habilidades).forEach(h => {
    actualizarCostoHab(h);
    actualizarChequeo(h);
    actualizarSplitCultura(h);
  });
  actualizarPtosHab();
  actualizarTodosLosSplits();
  actualizarPtosCultura();
  actualizarExclusiones();
  renderIdiomaSelects();
}

// ── VENTAJAS Y DEFECTOS ──────────────────────────────────────────────────────
function puntosVentajasDisponibles() {
  const sys   = DATOS.sistemaVentajas;
  const nDef  = vd.defectosElegidos.length;
  const nAzar = vd.defectosElegidos.filter(d => d.azar).length;
  return sys.puntos_base
    + (nDef - nAzar) * sys.puntos_por_defecto_elegido
    + nAzar * sys.puntos_por_defecto_azar;
}
function puntosVentajasGastados() {
  return vd.ventajasElegidas.reduce((acc, v) => acc + v.costoFinal, 0);
}
function costoVentajaParaPueblo(ventaja) {
  const descuento = ventaja.costo - (ventaja.costo_pueblo?.[estado.pueblo] ?? ventaja.costo);
  const opcion    = ventaja.opciones?.[estado.ventajasOpc?.[ventaja.id] || 0];
  return (opcion?.costo ?? ventaja.costo) - descuento;
}

// ── TABS ──────────────────────────────────────────────────────────────────────
function iniciarTabs() {
  document.querySelectorAll('.vd-tab').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.vd-tab').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.vd-panel').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('panel-' + btn.dataset.tab)?.classList.add('active');
    });
  });
  document.getElementById('btn-defecto-azar')?.addEventListener('click', tirarDefectoAzar);
}

function construirVentajasDefectos() {
  iniciarTabs();
  renderVentajas();
  renderDefectos();
}

// ── RENDER VENTAJAS ───────────────────────────────────────────────────────────
function renderVentajas() {
  const cont = document.getElementById('cont-ventajas');
  cont.innerHTML = '';

  DATOS.ventajas.forEach(ventaja => {
    const costo     = costoVentajaParaPueblo(ventaja);
    const costoBase = ventaja.costo;
    const descuento = ventaja.costo_pueblo?.[estado.pueblo] < costoBase;
    const noPuede   = ventajaNoPuede(ventaja);

    const div = document.createElement('div');
    const elegida = vd.ventajasElegidas.some(v => v.id === ventaja.id);
    div.className = 'vd-item' + (elegida ? ' selected-v' : noPuede ? ' bloqueado' : '');
    div.dataset.id    = ventaja.id;
    div.dataset.costo = costo;

    div.innerHTML = `
      <div class="vd-item-header">
        <div class="vd-item-name">${ventaja.nombre}</div>
        <div class="vd-item-costo">
          ${costo} pts${descuento ? `<span class="costo-base">${costoBase}</span>` : ''}
        </div>
      </div>`;

    div.addEventListener('click', () => toggleVentaja(ventaja.id, div));
    adjuntarTooltip(div, buildTooltipVentaja(ventaja));
    if (elegida && ventaja.opciones) div.appendChild(selectOpcion(ventaja, costoBase - (ventaja.costo_pueblo?.[estado.pueblo] ?? costoBase)));
    cont.appendChild(div);
  });

  actualizarResumenPuntos();
}

/** Select para las ventajas que tienen versiones (distinto costo o una característica a elegir) */
function selectOpcion(ventaja, descuento) {
  const actual  = estado.ventajasOpc[ventaja.id];
  const deCarac = !!ventaja.opciones[0].carac;
  const sel = document.createElement('select');
  sel.className = 'opcion-ventaja';
  sel.style.cssText = 'margin-top:6px;width:100%;font-size:.78rem;padding:3px 5px';
  sel.innerHTML = (deCarac ? '<option value="">— Elegí la característica —</option>' : '')
    + ventaja.opciones.map((o, i) => `<option value="${i}">${deCarac ? o.efecto : `${o.costo - descuento} pts · ${o.efecto}`}</option>`).join('');
  sel.value = actual ?? (deCarac ? '' : 0);
  sel.addEventListener('click', e => e.stopPropagation());
  sel.addEventListener('change', () => {
    const elegida = vd.ventajasElegidas.find(v => v.id === ventaja.id);
    const otras   = puntosVentajasGastados() - elegida.costoFinal;
    if (sel.value === '') delete estado.ventajasOpc[ventaja.id];
    else estado.ventajasOpc[ventaja.id] = parseInt(sel.value);
    if (otras + costoVentajaParaPueblo(ventaja) > puntosVentajasDisponibles()) {
      alert('No te alcanzan los puntos de ventaja para esa opción.');
      if (actual === undefined) delete estado.ventajasOpc[ventaja.id]; else estado.ventajasOpc[ventaja.id] = actual;
    }
    elegida.costoFinal = costoVentajaParaPueblo(ventaja);
    refrescarPorVentajas();
  });
  return sel;
}

/** Actualiza todo lo que depende de las ventajas elegidas */
function refrescarPorVentajas() {
  // Si ya no tiene Característica Legendaria, vuelve al máximo normal
  DATOS.caracteristicas.forEach(c => {
    estado.caracteristicas[c] = Math.min(maxCarac(c), estado.caracteristicas[c] || 2);
  });
  if (!estado.ventajas.includes('viajero')) quitarViajero();
  renderCaracteristicas();
  renderVentajas();
  construirHabilidadesPueblo();
  actualizarDerivados();
  actualizarPtosHab();
  actualizarPtosCultura();
  actualizarFeInput();
  actualizarMaxHabilidades();
  renderEfectosVentajas();
  renderDinero();
  actualizarPendientes();
}

// ── RENDER DEFECTOS ───────────────────────────────────────────────────────────
function renderDefectos() {
  const cont = document.getElementById('cont-defectos');
  cont.innerHTML = '';

  DATOS.defectos.forEach(defecto => {
    const div = document.createElement('div');
    const elegido = vd.defectosElegidos.find(d => d.id === defecto.id);
    div.className = 'vd-item' + (elegido ? ' selected-d' : '');
    div.dataset.id = defecto.id;

    div.innerHTML = `
      <div class="vd-item-header">
        <div class="vd-item-name">${defecto.nombre}</div>
        <div class="vd-item-d20">d20: ${defecto.d20}</div>
      </div>`;

    div.addEventListener('click', () => toggleDefecto(defecto.id, false, div));
    adjuntarTooltip(div, buildTooltipDefecto(defecto));
    cont.appendChild(div);
    if (elegido?.azar) marcarAzar(div);
  });

  // Solo se puede tener un defecto al azar
  const btn = document.getElementById('btn-defecto-azar');
  if (btn && vd.defectosElegidos.some(d => d.azar)) { btn.disabled = true; btn.title = 'Ya tenés un defecto al azar'; }
}

function marcarAzar(el) {
  const tag = document.createElement('span');
  tag.className = 'azar-tag';
  tag.style.cssText = 'color:var(--gold);font-size:.7rem;margin-left:6px;font-family:Cinzel,serif';
  tag.textContent = '[azar]';
  el.querySelector('.vd-item-name').appendChild(tag);
}

// ── RESUMEN DE PUNTOS ─────────────────────────────────────────────────────────
function actualizarResumenPuntos() {
  const disponibles = puntosVentajasDisponibles();
  const gastados    = puntosVentajasGastados();
  const resto       = disponibles - gastados;
  const ok          = resto >= 0;

  // Barra principal
  const barEl = document.getElementById('vd-puntos-resumen');
  if (barEl) {
    barEl.innerHTML =
      `<span class="pts-gast">${gastados}</span> / <span class="pts-disp">${disponibles}</span> puntos de ventaja`
      + `<span style="margin-left:10px;font-size:.8rem" class="${ok ? 'pts-ok' : 'pts-warn'}">`
      + (ok ? `(${resto} disponibles)` : `(¡excedido por ${-resto}!)`) + `</span>`;
  }

  // Detalle de defectos
  const detEl = document.getElementById('vd-puntos-detalle');
  if (detEl && vd.defectosElegidos.length) {
    const partes = vd.defectosElegidos.map(d => {
      const def = DATOS.defectos.find(x => x.id === d.id);
      return `${def?.nombre}${d.azar ? ' <em>(azar +8)</em>' : ' (+4)'}`;
    });
    detEl.innerHTML = 'Defectos: ' + partes.join(' · ');
  } else if (detEl) {
    detEl.innerHTML = '';
  }

  // Contadores de tabs
  const tcV = document.getElementById('tab-count-v');
  const tcD = document.getElementById('tab-count-d');
  if (tcV) tcV.textContent = vd.ventajasElegidas.length;
  if (tcD) tcD.textContent = vd.defectosElegidos.length;

  // Bloquear/desbloquear ventajas
  document.querySelectorAll('#cont-ventajas .vd-item').forEach(el => {
    const id          = el.dataset.id;
    const costo       = parseInt(el.dataset.costo);
    const yaElegida   = vd.ventajasElegidas.some(v => v.id === id);
    const ventaja     = DATOS.ventajas.find(v => v.id === id);
    const noPuede     = ventajaNoPuede(ventaja);
    const incompatible= ventajaIncompatible(ventaja);
    const puedePagar  = yaElegida || (gastados + costo <= disponibles);

    el.classList.toggle('bloqueado',    !yaElegida && (noPuede || !puedePagar));
    el.classList.toggle('incompatible', !yaElegida && incompatible);
  });
}

// ── CHECKS DE REQUISITOS ──────────────────────────────────────────────────────
function ventajaNoPuede(ventaja) {
  if (!puebloActual) return false;
  for (const req of (ventaja.requisitos || [])) {
    if (req.tipo === 'pueblo_no_puede' && req.pueblos.includes(estado.pueblo)) return true;
    if (req.tipo === 'carac_min') {
      const val = estado.caracteristicas[req.carac] || 0;
      if (val < req.valor) return true;
    }
    if (req.tipo === 'habilidad_min') {
      // habilidades[] ya incluye los niveles pagados con Cultura
      if (nivelHab(req.habilidad) < req.valor) return true;
    }
  }
  return false;
}

function ventajaIncompatible(ventaja) {
  for (const req of (ventaja.requisitos || [])) {
    if (req.tipo === 'incompatible_con' && vd.ventajasElegidas.some(v => v.id === req.ventaja_id)) return true;
    if (req.tipo === 'incompatible_defecto' && vd.defectosElegidos.some(d => d.id === req.defecto_id)) return true;
  }
  return false;
}

// ── TOGGLES ───────────────────────────────────────────────────────────────────
function toggleDefecto(id, esAzar, el) {
  const idx = vd.defectosElegidos.findIndex(d => d.id === id);
  if (idx >= 0) {
    vd.defectosElegidos.splice(idx, 1);
    el?.classList.remove('selected-d');
    // quitar tag [azar] si existía
    const tag = el?.querySelector('.azar-tag');
    tag?.remove();
  } else {
    if (vd.defectosElegidos.length >= 2) { alert('Ya elegiste el máximo de 2 defectos.'); return; }
    vd.defectosElegidos.push({ id, azar: esAzar });
    el?.classList.add('selected-d');
  }
  estado.defectos = vd.defectosElegidos.map(d => d.id);
  estado.defectosAzar = vd.defectosElegidos.filter(d => d.azar).map(d => d.id);
  actualizarResumenPuntos();
  actualizarPendientes();
}

function toggleVentaja(id, el) {
  if (el.classList.contains('bloqueado')) return;    // no se puede, pero tooltip sigue
  if (el.classList.contains('incompatible')) return; // idem
  const ventaja    = DATOS.ventajas.find(v => v.id === id);
  const costoFinal = costoVentajaParaPueblo(ventaja);
  const idx        = vd.ventajasElegidas.findIndex(v => v.id === id);

  if (idx >= 0) {
    vd.ventajasElegidas.splice(idx, 1);
    delete estado.ventajasOpc[id];
  } else {
    const gastados = puntosVentajasGastados();
    if (gastados + costoFinal > puntosVentajasDisponibles()) return;
    vd.ventajasElegidas.push({ id, costoFinal });
  }
  estado.ventajas = vd.ventajasElegidas.map(v => v.id);
  refrescarPorVentajas();
  if (idx < 0) notificarEfectoVentaja(id); // recién elegida
}

function notificarEfectoVentaja(id) {
  const EFECTOS = {
    magia_sangre: {
      msg: '✦ <b>Magia en la Sangre</b>: ahora podés tener Fe = 1.<br>¿Querés ajustarla?',
      accion: () => { const inp = document.getElementById('inp-fe'); if (inp) { inp.min=1; if(parseInt(inp.value)>1){ inp.value=1; estado.fe=1; actualizarDerivados(); } } irAPaso(0); }
    },
    bendecido_dioses: {
      msg: '✦ <b>Bendecido por los Dioses</b>: podés tener Fe hasta 5 y Rezo hasta nivel 9.<br>¿Querés ajustar Fe?',
      accion: () => irAPaso(0)
    },
    gigante: {
      msg: '💪 <b>Gigante</b>: +4 PV calculados en los derivados. Recordá que necesitás Fuerza mínima 8.',
      accion: null
    },
    maestro_armas: {
      msg: '⚔ <b>Maestro de Armas</b>: +3 pts de combate y podés llevar un arma a nivel 9.<br>¿Querés ir a habilidades?',
      accion: () => irAPaso(3)
    },
    talentoso: {
      msg: '🎯 <b>Talentoso/a</b>: +4 pts de Habilidades (no-Sab, no-combate).<br>¿Querés ir a habilidades?',
      accion: () => irAPaso(3)
    },
    viajero: {
      msg: '🧭 <b>Viajero</b>: una de tus 3 habilidades principales puede ser de otro pueblo.<br>¿Querés elegirla?',
      accion: () => irAPaso(2)
    },
    estudioso: {
      msg: '📚 <b>Estudioso</b>: +4 Puntos de Cultura adicionales.<br>¿Querés ir a habilidades?',
      accion: () => irAPaso(3)
    },
  };
  const ef = EFECTOS[id];
  if (ef) mostrarToastVentaja(ef.msg, ef.accion);
}

let _toastTimeout = null;
function mostrarToastVentaja(msg, accion) {
  document.getElementById('ventaja-toast')?.remove();
  clearTimeout(_toastTimeout);
  const t = document.createElement('div');
  t.id = 'ventaja-toast'; t.className = 'ventaja-toast';
  t.innerHTML = `
    <div class="vt-msg">${msg}</div>
    <div class="vt-btns">
      ${accion ? '<button class="btn btn-outline btn-sm" id="vt-ir">Ir ahora →</button>' : ''}
      <button class="btn btn-sm vt-ok">OK</button>
    </div>`;
  document.body.appendChild(t);
  requestAnimationFrame(() => t.classList.add('visible'));
  const cerrar = () => { t.classList.remove('visible'); _toastTimeout = setTimeout(() => t.remove(), 300); };
  t.querySelector('.vt-ok').addEventListener('click', cerrar);
  t.querySelector('#vt-ir')?.addEventListener('click', () => { cerrar(); accion(); });
  _toastTimeout = setTimeout(cerrar, 8000);
}

function tirarDefectoAzar() {
  if (vd.defectosElegidos.length >= 2) { alert('Ya elegiste el máximo de 2 defectos.'); return; }

  // Repite la tirada si sale uno ya elegido, o un 20 teniendo ya un defecto elegido
  const tirarUno = () => {
    for (;;) {
      const n = Math.ceil(Math.random() * 20);
      const d = DATOS.defectos.find(x => x.d20 === n);
      if (!d && !vd.defectosElegidos.length) return null;
      if (d && !vd.defectosElegidos.some(x => x.id === d.id)) return d;
    }
  };

  const defecto = tirarUno();
  if (!defecto) {
    alert('Salió 20: elegí un defecto de la lista y volvé a tirar.');
    return;
  }
  if (confirm(`🎲 Resultado: "${defecto.nombre}"\n\n${defecto.descripcion}\n\n`
      + 'OK = aceptar   ·   Cancelar = tirar otra vez (el segundo resultado es obligatorio)')) {
    _confirmarDefectoAzar(defecto);
    return;
  }
  let defecto2;
  do { defecto2 = tirarUno(); } while (!defecto2);
  alert(`🎲 Segunda tirada: "${defecto2.nombre}"\n\n${defecto2.descripcion}`);
  _confirmarDefectoAzar(defecto2);
}

function _confirmarDefectoAzar(defecto) {
  vd.defectosElegidos.push({ id: defecto.id, azar: true });
  estado.defectos = vd.defectosElegidos.map(d => d.id);
  estado.defectosAzar = vd.defectosElegidos.filter(d => d.azar).map(d => d.id);

  const el = document.querySelector(`#cont-defectos .vd-item[data-id="${defecto.id}"]`);
  if (el) {
    el.classList.add('selected-d');
    marcarAzar(el);
  }

  // Deshabilitar el botón: solo se puede tener un defecto al azar
  const btn = document.getElementById('btn-defecto-azar');
  if (btn) { btn.disabled = true; btn.title = 'Ya tenés un defecto al azar'; }

  actualizarResumenPuntos();
  actualizarPendientes();
}

// ── TOOLTIPS ──────────────────────────────────────────────────────────────────
let tooltipTimeout = null;
const tooltip = () => {
  let tt = document.getElementById('sm-global-tooltip');
  if (!tt) { tt = document.createElement('div'); tt.id = 'sm-global-tooltip'; document.body.appendChild(tt); }
  return tt;
};

function ocultarTooltip() {
  clearTimeout(tooltipTimeout);
  tooltip().style.opacity = '0';
}

function adjuntarTooltip(el, htmlContent) {
  const mostrar = (e) => {
    clearTimeout(tooltipTimeout);
    const tt = tooltip(); if (!tt) return;
    tt.innerHTML = htmlContent;
    tt.style.cssText = 'position:fixed;z-index:99999;pointer-events:none;display:block;width:max-content;max-width:360px;background:#1a1610;border:1px solid #c9a84c55;border-radius:8px;padding:12px 14px;box-shadow:0 8px 32px rgba(0,0,0,.7);font-size:.82rem;line-height:1.45;color:#e8dcc8;opacity:1;';
    posicionarTooltip(e);
  };
  el.addEventListener('mouseenter', mostrar);
  // Con el teclado (Tab) aparece debajo del botón
  el.addEventListener('focus', () => {
    if (!el.matches(':focus-visible')) return;
    const r = el.getBoundingClientRect();
    mostrar({ clientX: r.left, clientY: r.bottom });
  });
  el.addEventListener('blur', ocultarTooltip);
  el.addEventListener('mousemove', posicionarTooltip);
  el.addEventListener('mouseleave', () => {
    tooltipTimeout = setTimeout(() => { const tt=tooltip(); if(tt) tt.style.opacity='0'; }, 80);
  });
}

function posicionarTooltip(e) {
  const tt = tooltip(); if (!tt || tt.style.opacity === '0') return;
  const margin = 12;
  const W = window.innerWidth, H = window.innerHeight;
  const tW = tt.offsetWidth || 340, tH = tt.offsetHeight || 200;
  let x = e.clientX + margin;
  let y = e.clientY + margin;
  if (x + tW > W - 8) x = e.clientX - tW - margin;
  if (y + tH > H - 8) y = e.clientY - tH - margin;
  tt.style.left = Math.max(4, x) + 'px';
  tt.style.top  = Math.max(4, y) + 'px';
}

function buildTooltipVentaja(ventaja) {
  const costo      = costoVentajaParaPueblo(ventaja);
  const costoBase  = ventaja.costo;
  const descuento  = ventaja.costo_pueblo?.[estado.pueblo] < costoBase;
  const noPuede    = ventajaNoPuede(ventaja);
  const requisitos = ventaja.requisitos || [];

  // Calcular requisitos incumplidos para mostrar arriba si hay bloqueo
  const incumplidos = requisitos.filter(r => {
    if (r.tipo === 'carac_min') return (estado.caracteristicas[r.carac] || 0) < r.valor;
    if (r.tipo === 'habilidad_min') {
      return nivelHab(r.habilidad) < r.valor;
    }
    if (r.tipo === 'pueblo_no_puede') return r.pueblos.includes(estado.pueblo);
    return false;
  });

  let html = `<div class="tt-nombre">${ventaja.nombre}`;
  if (descuento) html += ` <span style="color:var(--gold);font-size:.8rem">(${costo} pts para ${estado.pueblo})</span>`;
  html += `</div>`;

  // Bloque de "qué te falta" si no se puede elegir
  if (incumplidos.length) {
    html += `<div style="background:rgba(158,59,42,.18);border:1px solid rgba(158,59,42,.5);border-radius:5px;padding:7px 9px;margin-bottom:8px">`;
    html += `<div style="font-family:'Cinzel',serif;font-size:.7rem;letter-spacing:.06em;color:#d97c6a;margin-bottom:5px">⛔ REQUISITOS NO CUMPLIDOS</div>`;
    incumplidos.forEach(r => {
      if (r.tipo === 'carac_min') {
        const actual = estado.caracteristicas[r.carac] || 0;
        html += `<div style="font-size:.8rem;color:#e8a090">✗ ${r.carac} mínimo ${r.valor} <span style="color:var(--muted)">(tenés ${actual}, falta ${r.valor - actual})</span></div>`;
      } else if (r.tipo === 'habilidad_min') {
        html += `<div style="font-size:.8rem;color:#e8a090">✗ ${r.habilidad} nivel ${r.valor}+</div>`;
      } else if (r.tipo === 'pueblo_no_puede') {
        html += `<div style="font-size:.8rem;color:#e8a090">✗ No disponible para ${estado.pueblo}</div>`;
      }
    });
    html += `</div>`;
  }

  html += `<div class="tt-desc">${ventaja.descripcion}</div>`;
  if (ventaja.opciones && !ventaja.opciones[0].carac) {
    html += `<div class="tt-section">Opciones</div>`
      + ventaja.opciones.map(o => `<div style="font-size:.8rem">${o.costo - (costoBase - (ventaja.costo_pueblo?.[estado.pueblo] ?? costoBase))} pts · ${o.efecto}</div>`).join('');
  }

  if (requisitos.length) {
    html += `<div class="tt-section">Requisitos</div><div class="tt-req-list">`;
    for (const r of requisitos) {
      if (r.tipo === 'carac_min') {
        const val = estado.caracteristicas[r.carac] || 0;
        const ok  = val >= r.valor;
        html += `<div class="tt-req ${ok ? 'ok' : 'warn'}">
          <span class="tt-req-icon">${ok ? '✓' : '✗'}</span>
          <span>${r.carac} mínimo ${r.valor} (actual: ${val || '—'})</span>
        </div>`;
      } else if (r.tipo === 'carac_min_elegida') {
        html += `<div class="tt-req info"><span class="tt-req-icon">ℹ</span><span>${r.nota}</span></div>`;
      } else if (r.tipo === 'habilidad_min') {
        const niv = nivelHab(r.habilidad);
        const ok  = niv >= r.valor;
        html += `<div class="tt-req ${ok ? 'ok' : 'warn'}">
          <span class="tt-req-icon">${ok ? '✓' : '✗'}</span>
          <span>${r.habilidad} nivel ${r.valor}+ (actual: ${niv || '—'})</span>
        </div>`;
      } else if (r.tipo === 'pueblo_no_puede') {
        const excl = r.pueblos.join(', ');
        html += `<div class="tt-req warn"><span class="tt-req-icon">✗</span><span>No disponible para: ${excl}</span></div>`;
      } else if (r.tipo === 'incompatible_con') {
        html += `<div class="tt-req incompat"><span class="tt-req-icon">⚡</span><span>Incompatible con: ${r.nombre}</span></div>`;
      } else if (r.tipo === 'incompatible_defecto') {
        html += `<div class="tt-req incompat"><span class="tt-req-icon">⚡</span><span>Incompatible con: ${r.nombre}</span></div>`;
      } else if (r.tipo === 'unica') {
        html += `<div class="tt-req info"><span class="tt-req-icon">⚠</span><span>${r.nota}</span></div>`;
      }
    }
    html += `</div>`;
  }

  const descuentosPueblo = Object.entries(ventaja.costo_pueblo || {})
    .map(([p, c]) => `${p}: ${c} pts`).join(', ');
  if (descuentosPueblo && !descuento) {
    html += `<div class="tt-descuento">💰 Precio reducido para: ${descuentosPueblo}</div>`;
  }

  return html;
}

function buildTooltipDefecto(defecto) {
  return `
    <div class="tt-nombre">${defecto.nombre} <span style="color:var(--muted);font-size:.75rem">· d20: ${defecto.d20}</span></div>
    <div class="tt-desc">${defecto.descripcion}</div>
    <div class="tt-descuento" style="background:rgba(158,59,42,.12);border-color:rgba(158,59,42,.4);color:#d97c6a">
      ⚠ Elegido: +4 pts de ventaja · Al azar: +8 pts de ventaja
    </div>`;
}

// ── DERIVADOS ─────────────────────────────────────────────────────────────────
// ── MODIFICADORES POR VENTAJAS ────────────────────────────────────────────────
const HAB_COMBATE = [
  'Arcos y Ballestas','Armas Arrojadizas','Armas de Asta',
  'Armas de Filo de una Mano','Armas Pesadas de una Mano','Armas Pesadas de dos Manos',
  'Escudos',
];
const ARMAS_TODAS = [...HAB_COMBATE, 'Combate sin Armas'];
const HAB_NO_ELEGIBLES_TALENTOSO = [
  ...HAB_COMBATE, 'Combate sin Armas', 'Esquivar', 'Asesinar/Noquear', 'Medicina',
  'Magia Arcana','Magia Blanca','Magia Negra','Rezo',
  // habilidades de cultura (usan Sabiduría)
  'Conocimiento sobre Animales','Conocimiento Criaturas Fantásticas',
  'Conocimiento Religioso','Conocimiento sobre Dragones',
  'Hierbas y Pociones','Historias y Leyendas','Idioma','Idioma 2','Idioma 3',
  'Leer y Escribir','Teoría de la Magia',
];

function puntosHabCombateGastados() {
  return HAB_COMBATE.reduce((acc, h) => {
    const totalExtra = estado.habilidades[h] || 0;
    const cultExtra  = estado.cultura[h]     || 0;
    const base       = nivelBase(h);
    return acc + costoTramo(h, base + cultExtra, base + totalExtra);
  }, 0);
}

/** Puntos que salen del total del pueblo: los de Maestro de Armas y Talentoso se usan primero */
function puntosHabBaseGastados() {
  const mods = calcularModsVentajas();
  return puntosHabGastados()
    - Math.min(mods.pts_hab_combate, puntosHabCombateGastados())
    - Math.min(mods.pts_hab_libre,   puntosHabLibreGastados());
}

function puntosHabLibreGastados() {
  return Object.entries(estado.habilidades).reduce((acc, [h, totalExtra]) => {
    if (!totalExtra) return acc;
    if (HAB_NO_ELEGIBLES_TALENTOSO.includes(h)) return acc;
    const cultExtra = estado.cultura[h] || 0;
    const base      = nivelBase(h);
    const desde     = base + cultExtra;
    const hasta     = base + totalExtra;
    return acc + Math.max(0, (TABLA_HAB[hasta]??0) - (TABLA_HAB[desde]??0));
  }, 0);
}

function renderEfectosVentajas() {
  const el = document.getElementById('efectos-ventajas');
  if (!el) return;
  const mods  = calcularModsVentajas();
  const ids   = new Set(vd.ventajasElegidas.map(v => v.id));
  const items = [];

  if (ids.has('magia_sangre'))       items.push(`⚗ Fe mín 1 · Magia hasta nivel 9 · +${mods.esencia_bonus} Esencia Mágica · +2 Conocimiento`);
  if (ids.has('bendecido_dioses'))   items.push('✦ Fe máx 5 · Rezo hasta nivel 9');
  if (ids.has('gigante'))            items.push('💪 +4 Puntos de Vida');
  if (ids.has('maestro_armas'))      items.push('⚔ +3 pts para combate · un arma hasta nivel 9');
  if (ids.has('talentoso'))          items.push('🎯 +4 pts (no-Sab, no-combate)');
  if (ids.has('estudioso'))          items.push('📚 +4 Puntos de Cultura');
  if (caracLegendaria())             items.push(`★ ${caracLegendaria()} puede llegar a 10`);
  if (ids.has('reflejos_combate'))   items.push('⚡ +1 Reacción');
  if (ids.has('resistencia_guerrero')) items.push('🛡 +1 VC1 · +2 VC2 en todas las localizaciones');

  if (!items.length) {
    el.style.display = 'none';
    return;
  }
  el.style.display = 'block';
  el.innerHTML = `
    <div class="efectos-title">✦ Efectos activos de ventajas</div>
    ${items.map(i => `<div class="efecto-item">${i}</div>`).join('')}`;
}

function actualizarFeInput() {
  const inp = document.getElementById('inp-fe');
  if (!inp) return;
  const mods = calcularModsVentajas();

  // Lo normal es 2; Magia en la Sangre permite 1, salvo que el pueblo tenga un mínimo propio
  const feMin = Math.max(mods.fe_min, puebloActual?.fe_min ?? 1);
  const feMax = mods.fe_max;

  inp.min = feMin;
  inp.max = feMax;
  // Clampear valor actual
  const actual = parseInt(inp.value) || 3;
  const clamped = Math.min(feMax, Math.max(feMin, actual));
  if (clamped !== actual) { inp.value = clamped; estado.fe = clamped; }

  // Actualizar label del paso 1
  const lbl = document.querySelector('label[for="inp-fe"]');
  if (lbl) lbl.textContent = `Fe (${feMin}–${feMax})`;
}

function actualizarMaxHabilidades() {
  document.querySelectorAll('.pts-input').forEach(inp => {
    const h   = inp.dataset.hab;
    const max = maxExtra(h);
    inp.max = max;
    if ((estado.habilidades[h] || 0) > max) {
      inp.value = max;
      estado.habilidades[h] = max;
      if (inp.dataset.esCultura === 'true') estado.cultura[h] = calcularCulturaAuto(h, max);
    }
  });
}

function actualizarDerivados() {
  if (!puebloActual) return;
  const mods = calcularModsVentajas();
  const d    = calcularDerivados(puebloActual, mods);

  const pvStr = estado.pvRoll
    ? `${d.pv} (${d.pvBase}+${estado.pvRoll}${d.pvExtra ? '+' + d.pvExtra : ''}${mods.pv_bonus ? ', +' + mods.pv_bonus + ' Gigante' : ''}; máx. ${d.pvMax + mods.pv_bonus})`
    : `${d.pvBase} + tirada`;
  setDeriv('der-pv',       pvStr);
  setDeriv('der-reaccion', d.reaccion || '—');
  setDeriv('der-psangre',  estado.pvRoll ? d.psangre : `${d.pvBase} + tirada`);   // iguales a los PV
  setDeriv('der-esencia',  d.esencia  || 0);
  setDeriv('der-defmagia', d.defMagia ? `+${d.defMagia}${estado.fe >= 4 ? ' · arm. I' : ''}` : '—');
  setDeriv('der-re',       d.re);
  setDeriv('der-rezo',     d.ptosRezo || '—');
  setDeriv('der-pvmax',    d.pvMax    || '—');

  actualizarPtosCultura();
  actualizarFeInput();
  actualizarPendientes();
}

function setDeriv(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = val;
}

// ── NAVEGACIÓN ────────────────────────────────────────────────────────────────
function conectarEventos() {
  document.getElementById('sel-pueblo').addEventListener('change', () => onPuebloChange());
  document.getElementById('inp-nombre').addEventListener('input', e => { estado.nombre = e.target.value; });
  document.getElementById('btn-nombre-azar')?.addEventListener('click', () => {
    if (!estado.pueblo) { alert('Elegí un pueblo primero'); return; }
    generarNombre();
  });
  document.getElementById('inp-fe').addEventListener('change', e => {
    estado.fe = parseInt(e.target.value) || 3;
    actualizarDerivados();
    renderReligion();
  });

  const btnPV = document.getElementById('btn-tirar-pv');
  if (btnPV) {
    // Si ya tiró (pvRoll no es null), bloquear y mostrar resultado
    if (estado.pvRoll !== null) {
      btnPV.disabled = true;
      btnPV.textContent = 'Tirada realizada';
      const resEl = document.getElementById('pv-resultado');
      if (resEl) { resEl.textContent = estado.pvRoll; resEl.style.color = 'var(--gold-glow)'; }
    }
    btnPV.addEventListener('click', () => {
      if (estado.pvRoll !== null) return; // ya tiró
      const dado = () => Math.ceil(Math.random() * 6);
      const suma = dado() + dado() + dado();
      if (puebloActual?.dado_pv_extra && estado.pvExtra === null) estado.pvExtra = dado();
      estado.pvRoll = suma;
      const resEl = document.getElementById('pv-resultado');
      if (resEl) { resEl.textContent = suma; resEl.style.color = 'var(--gold-glow)'; }
      btnPV.disabled = true;
      btnPV.textContent = 'Tirada realizada';
      actualizarDerivados();
    });
  }

  document.getElementById('btn-toggle-pendientes')?.addEventListener('click', () => {
    document.getElementById('panel-pendientes')?.classList.toggle('minimizado');
  });

  document.querySelectorAll('[data-goto]').forEach(btn => {
    btn.addEventListener('click', () => irAPaso(parseInt(btn.dataset.goto)));
  });
  document.querySelectorAll('.step-btn').forEach((btn, i) => {
    btn.addEventListener('click', () => irAPaso(i));
  });

  document.getElementById('btn-finalizar')?.addEventListener('click', finalizarPersonaje);
  document.getElementById('btn-subir').addEventListener('click', irASubir);
  document.getElementById('btn-exportar')?.addEventListener('click', exportarJSON);

  document.getElementById('cont-caracts')?.addEventListener('click', e => {
    const btn = e.target.closest('button[data-dir]');
    if (!btn || !puebloActual) return;
    cambiarCaracteristica(btn.dataset.carac, parseInt(btn.dataset.dir));
  });
}

function irAPaso(n) {
  if (n > 0 && !estado.pueblo) { alert('Primero seleccioná un pueblo.'); return; }
  pasoActual = n;
  document.querySelectorAll('.step-panel').forEach((p, i) => p.classList.toggle('active', i === n));
  document.querySelectorAll('.step-btn').forEach((b, i) => {
    b.classList.toggle('active', i === n);
    b.classList.toggle('done', i < n);
  });
  if (n === 1) actualizarDerivados();   // Rezo y ventajas pueden haber cambiado
  if (n === 3) {
    marcarEstrellasPueblo(); actualizarChequeos(); actualizarPtosHab();
    actualizarTodosLosSplits(); actualizarPtosCultura();
    actualizarMaxHabilidades(); actualizarExclusiones();
    renderEfectosVentajas();
  }
  if (n === 4) { renderVentajas(); renderDefectos(); actualizarResumenPuntos(); renderEfectosVentajas(); }
  if (n === 5) { actualizarMMRTabs(); }
}

function finalizarPersonaje() {
  if (!estado.nombre) { alert('Ingresá el nombre del personaje.'); return; }
  if (!estado.pueblo) { alert('Seleccioná un pueblo.'); return; }
  actualizarMMRTabs();   // descarta bendiciones que ya no correspondan
  guardarEnLista();
  guardar();
  window.location.href = '/hoja';
}

/** Pasa a la pantalla de subida de nivel. El nivel 1 queda fijo, así que antes tiene que estar completo */
function irASubir() {
  actualizarMMRTabs();
  const items  = actualizarPendientes();
  const texto  = i => '• ' + new DOMParser().parseFromString(i.texto, 'text/html').body.textContent;
  const faltan = items.filter(i => i.tipo === 'error' || i.bloquea).map(texto);
  if (!estado.nombre) faltan.unshift('• Falta el nombre');
  if (faltan.length) { alert('Antes de subir de nivel hay que completar el nivel 1:\n' + faltan.join('\n')); return; }
  if (items.length && !confirm('Te queda esto en el nivel 1, y después de subir no se puede cambiar (salvo deshaciendo la subida):\n'
    + items.map(texto).join('\n') + '\n\n¿Seguimos igual?')) return;
  guardarEnLista();
  guardar();
  window.location.href = '/subir';
}

// ── PANEL DE PENDIENTES ───────────────────────────────────────────────────────
function actualizarPendientes() {
  const lista   = document.getElementById('pendientes-lista');
  const badge   = document.getElementById('pendientes-badge');
  const panel   = document.getElementById('panel-pendientes');
  if (!lista || !badge || !panel) return;

  const items = [];
  const mods  = puebloActual ? calcularModsVentajas() : {};

  // ── 1. Pueblo ──
  if (!estado.pueblo) {
    items.push({ tipo:'error', icon:'🏰', texto:'Elegí un pueblo para empezar', paso: 0 });
  }

  if (puebloActual) {
    // ── 2. Habilidades de pueblo ──
    const n = estado.habilidadesPueblo.length;
    if (n < 3) items.push({ tipo:'warn', icon:'⭐', texto: `Habilidades de pueblo: <b>${n}/3</b> elegidas`, paso: 2, bloquea: true });

    // Arma no elegida
    if (eligeArma() && !estado.armaElegida) {
      items.push({ tipo:'warn', icon:'⚔', texto:'No elegiste el <b>tipo de arma</b> del pueblo', paso: 2, bloquea: true });
    }

    // ── 3. Características ──
    const ptsCarac   = puebloActual.puntos_carac;
    const gastCarac  = puntosCaracGastados(puebloActual);
    const sobrCarac  = ptsCarac - gastCarac;
    if (sobrCarac > 0) items.push({ tipo:'warn', icon:'💪', texto:`Características: <b>${sobrCarac} pts sin gastar</b>`, paso: 1 });

    // ── 4. Habilidades base ──
    const gastHab  = puntosHabBaseGastados();
    const sobrHab  = puebloActual.puntos_hab - gastHab;
    if (sobrHab > 0) items.push({ tipo:'warn', icon:'📖', texto:`Habilidades: <b>${sobrHab} pts sin gastar</b>`, paso: 3 });

    // ── 5. Pts de combate (Maestro de Armas) ──
    if (mods.pts_hab_combate > 0) {
      const gastComb = puntosHabCombateGastados();
      const sobrComb = mods.pts_hab_combate - gastComb;
      if (sobrComb > 0) items.push({ tipo:'warn', icon:'⚔', texto:`Maestro de Armas: <b>${sobrComb} pts de combate sin gastar</b>`, paso: 3 });
    }

    // ── 6. Pts libres (Talentoso) ──
    if (mods.pts_hab_libre > 0) {
      const gastLibre = puntosHabLibreGastados();
      const sobrLibre = mods.pts_hab_libre - gastLibre;
      if (sobrLibre > 0) items.push({ tipo:'warn', icon:'🎯', texto:`Talentoso: <b>${sobrLibre} pts sin gastar</b> (no-Sab, no-combate)`, paso: 3 });
    }

    // ── 7. Cultura ──
    const sabid     = estado.caracteristicas['Sabiduría'] || 0;
    const dispCult  = calcularPuntosCultura(sabid, puebloActual.cultura_especial) + (mods.pts_cultura || 0);
    const gastCult  = puntosCulturaGastados();
    const sobrCult  = dispCult - gastCult;
    if (sobrCult > 0 && dispCult > 0) items.push({ tipo:'warn', icon:'📚', texto:`Cultura: <b>${sobrCult} pts sin gastar</b>`, paso: 3 });

    // ── 8. Puntos de ventaja ──
    const dispVent  = puntosVentajasDisponibles();
    const gastVent  = puntosVentajasGastados();
    const sobrVent  = dispVent - gastVent;
    // Solo avisar si hay puntos extra generados por defectos sin gastar,
    // o si eligieron ventajas y les sobran (no avisar los 2pts base si no eligieron nada)
    const tieneDefectos = vd.defectosElegidos.length > 0;
    const tieneVentajas = vd.ventajasElegidas.length > 0;
    if (sobrVent > 0 && (tieneDefectos || tieneVentajas)) {
      items.push({ tipo:'warn', icon:'✦', texto:`Ventajas: <b>${sobrVent} pts sin gastar</b>`, paso: 4 });
    }

    // ── Puntos de Vida, Especializaciones y Fe ──
    if (estado.pvRoll === null) items.push({ tipo:'warn', icon:'🎲', texto:'No tiraste los <b>Puntos de Vida</b>', paso: 1, bloquea: true });
    if (estado.dineroRoll === null)   items.push({ tipo:'warn', icon:'💰', texto:'No tiraste el <b>dinero inicial</b>', paso: 1 });
    if (estado.equipamiento === null) items.push({ tipo:'warn', icon:'🎒', texto:'No elegiste el <b>equipamiento inicial</b>', paso: 1 });
    if (estado.ventajas.includes('carac_legendaria')) {
      const c = caracLegendaria();
      if (!c) items.push({ tipo:'warn', icon:'★', texto:'Característica Legendaria: falta <b>elegir cuál</b>', paso: 4 });
      else if (estado.caracteristicas[c] < 7) items.push({ tipo:'error', icon:'⚠', texto:`Característica Legendaria: <b>${c}</b> necesita 7 o más`, paso: 1 });
    }
    if (estado.ventajas.includes('viajero') && !estado.habViajero) items.push({ tipo:'warn', icon:'🧭', texto:'Viajero: falta elegir la <b>habilidad de otro pueblo</b>', paso: 2 });
    const sinEspec = Object.keys(DATOS.especializaciones).filter(h => basePueblo(h) && !estado.especializaciones[h]
      && !(h === 'Escudos' && estado.habilidadesPueblo.includes(ARMA_ESCUDO4)));
    if (sinEspec.length) items.push({ tipo:'warn', icon:'⭐', texto:`Especialización sin elegir: <b>${sinEspec.join(', ')}</b>`, paso: 3 });
    if (nivelHab(REZO) > 0 && estado.fe < 4) items.push({ tipo:'error', icon:'⚠', texto:'Rezo solo tiene efecto con <b>Fe 4 o 5</b>', paso: 0 });
    if (MAGIAS.some(m => nivelHab(m) > 0)) {
      if (estado.fe > 3)        items.push({ tipo:'error', icon:'⚠', texto:'Para usar Magia hace falta <b>Fe 3 o menos</b>', paso: 0 });
      else if (estado.fe === 3) items.push({ tipo:'warn',  icon:'⚠', texto:'Con <b>Fe 3</b> solo podés usar hechizos de nivel 1 y 2', paso: 0 });
    }
    const rezoEspec = estado.especializaciones[REZO];
    if (rezoEspec === 'Sed de Combate' && estado.dios && !['Blodgur','Ors','Hugrr'].includes(estado.dios)) {
      items.push({ tipo:'error', icon:'⚠', texto:'<b>Sed de Combate</b> es solo para Blodgur, Ors y Hugrr', paso: 3 });
    }

    // ── Canciones ──
    const faltanCanc = maxCanciones() - estado.canciones.length;
    if (faltanCanc > 0) items.push({ tipo:'warn', icon:'🎵', texto:`Música: faltan elegir <b>${faltanCanc} canción(es)</b>`, paso: 5 });

    // ── Religión ──
    if (estado.fe >= 3 && !estado.religion) items.push({ tipo:'warn', icon:'🙏', texto:'Con Fe 3 o más hay que elegir una <b>religión</b>', paso: 0 });
    else if (nivelHab(REZO) > 0 && estado.religion && !estado.dios) items.push({ tipo:'warn', icon:'🙏', texto:'Rezo: falta elegir el <b>dios principal</b>', paso: 0 });

    // ── Rezo: bendiciones ──
    if (nivelHab(REZO) >= 5) {
      const faltan = maxBendiciones() - (estado.bendiciones || []).length;
      if (estado.religion && faltan > 0) items.push({ tipo:'warn', icon:'🙏', texto:`Rezo: faltan elegir <b>${faltan} bendición(es)</b>`, paso: 5 });
    }

    // ── idiomas sin elegir ──
    const sinIdioma = slotsIdioma().filter(s => !estado.idiomasElegidos?.[s.key]).length;
    if (sinIdioma) items.push({ tipo:'warn', icon:'🗣', texto:`Idioma: faltan elegir <b>${sinIdioma} idioma(s)</b>`, paso: 3 });
    if (sobrCarac < 0) items.push({ tipo:'error', icon:'⚠', texto:`Características excedidas por <b>${-sobrCarac} pts</b>`, paso: 1 });
    if ((puebloActual.puntos_hab - gastHab) < 0) items.push({ tipo:'error', icon:'⚠', texto:`Habilidades excedidas por <b>${gastHab - puebloActual.puntos_hab} pts</b>`, paso: 3 });
    if (gastVent > dispVent) items.push({ tipo:'error', icon:'⚠', texto:`Ventajas excedidas por <b>${gastVent - dispVent} pts</b>`, paso: 4 });
  }

  // Renderizar
  lista.innerHTML = items.length
    ? items.map(item => `
        <li class="pendiente-item ${item.tipo}">
          <span class="pendiente-icon">${item.icon}</span>
          <span class="pendiente-texto">${item.texto}</span>
          <button class="pendiente-ir" data-paso="${item.paso}">ir →</button>
        </li>`).join('')
    : `<li class="pendiente-item ok"><span class="pendiente-icon">✓</span><span class="pendiente-texto">Todo en orden, podés finalizar.</span></li>`;

  badge.textContent = items.filter(i => i.tipo !== 'ok').length;
  panel.classList.toggle('sin-items', items.length === 0);

  // Botones "ir →"
  lista.querySelectorAll('.pendiente-ir').forEach(btn => {
    btn.addEventListener('click', () => irAPaso(parseInt(btn.dataset.paso)));
  });
  return items;
}
function safeid(str) { return str.replace(/[^a-zA-Z0-9]/g, '_'); }

// ── MAGIA / MAESTRÍAS / REZO ──────────────────────────────────────────────────
// Estado local
const mmr = {
  tipoMagia:        null,    // 'blanca' | 'negra' | 'arcana'
  hechizosElegidos: [],      // [{ nombre, nivel, em }]
  maestriasElegidas: {},     // { nombreArma: [{ nombre, costo }] }
};

function iniciarMMR() {
  // Tabs
  document.querySelectorAll('.mmr-tab').forEach(btn => {
    btn.addEventListener('click', () => {
      if (btn.disabled) return;
      document.querySelectorAll('.mmr-tab').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.mmr-panel').forEach(p => p.style.display = 'none');
      btn.classList.add('active');
      document.getElementById('panel-' + btn.dataset.mmr).style.display = 'block';
    });
  });
}

function actualizarMMRTabs() {
  if (!DATOS || !puebloActual) return;

  // ── Magia ──
  const tieneBlanca = nivelHab('Magia Blanca') > 0;
  const tieneNegra  = nivelHab('Magia Negra')  > 0;
  const tieneArcana = nivelHab('Magia Arcana') > 0;
  const tieneAlgunaMagia = tieneBlanca || tieneNegra || tieneArcana;
  const tabMagia = document.getElementById('tab-magia');
  const whyMagia = document.getElementById('tab-magia-why');

  if (tieneAlgunaMagia) {
    tabMagia.disabled = false;
    whyMagia.textContent = '';
    renderMagia();
  } else {
    tabMagia.disabled = true;
    whyMagia.textContent = 'necesitás puntos en Magia';
    mmr.tipoMagia = null; mmr.hechizosElegidos = []; estado.hechizos = [];
    estado.claseMago = null; estado.hechizoClase = null;
  }

  // ── Maestrías ──
  const armasConMaestria = obtenerArmasConMaestria();
  Object.keys(mmr.maestriasElegidas).forEach(a => {
    if (!armasConMaestria.some(x => x.nombre === a)) delete mmr.maestriasElegidas[a];
  });
  const tabMaestrias = document.getElementById('tab-maestrias');
  const whyMaestrias = document.getElementById('tab-maestrias-why');

  if (armasConMaestria.length > 0) {
    tabMaestrias.disabled = false;
    whyMaestrias.textContent = '';
    renderMaestrias(armasConMaestria);
  } else {
    tabMaestrias.disabled = true;
    whyMaestrias.textContent = 'necesitás un arma en nivel 7+';
  }

  // ── Rezo ──
  const tieneRezo = nivelHab('Rezo') >= 5;
  const tabRezo = document.getElementById('tab-rezo');
  const whyRezo = document.getElementById('tab-rezo-why');
  tabRezo.disabled = !tieneRezo;
  whyRezo.textContent = tieneRezo ? '' : 'necesitás Rezo nivel 5+';
  renderRezo();

  // ── Canciones ──
  const tieneMusica = maxCanciones() > 0;
  document.getElementById('tab-canciones').disabled = !tieneMusica;
  document.getElementById('tab-canciones-why').textContent = tieneMusica ? '' : 'necesitás Música nivel 3+';
  renderCanciones();

  // Activar primer tab disponible
  const anyActive = document.querySelector('.mmr-tab.active:not([disabled])');
  if (!anyActive) {
    const first = document.querySelector('.mmr-tab:not([disabled])');
    if (first) first.click();
    else document.querySelectorAll('.mmr-panel').forEach(p => p.style.display = 'none');
  }
}

function obtenerArmasConMaestria() {
  const armas = [];
  const ARMAS_COMBAT = ['Arcos y Ballestas','Armas Arrojadizas','Armas de Asta',
    'Armas de Filo de una Mano','Armas Pesadas de una Mano','Armas Pesadas de dos Manos',
    'Combate sin Armas','Escudos'];

  ARMAS_COMBAT.forEach(h => {
    const nivel = nivelHab(h);
    if (nivel >= 7) armas.push({ nombre: h, nivel });
  });
  return armas;
}

// ── RENDER MAGIA ──────────────────────────────────────────────────────────────
const hechizosAbiertos = new Set();   // textos desplegados (la lista se redibuja al elegir)

/** Texto completo del manual, con EM y dificultad cuando dependen del caso */
function textoHechizo(h) {
  return [h.em_texto && `EM: ${h.em_texto}.`, h.dificultad_texto && `Dificultad: ${h.dificultad_texto}.`, h.preparacion && `Preparación: ${h.preparacion}.`, ...h.texto.split('\n')]
    .filter(Boolean).map(p => `<p>${p}</p>`).join('');
}

/** Agrega el botón que despliega el texto debajo del hechizo */
function agregarTexto(div, hechizo) {
  const clave = mmr.tipoMagia + hechizo.nombre;
  const btn   = document.createElement('button');
  btn.type = 'button';
  btn.className = 'ver-texto';
  const texto = document.createElement('div');
  texto.className = 'hechizo-texto';
  texto.innerHTML = textoHechizo(hechizo);
  const pintar = () => {
    const abierto = hechizosAbiertos.has(clave);
    texto.hidden = !abierto;
    btn.textContent = abierto ? 'Ocultar' : 'Leer';
    btn.setAttribute('aria-expanded', abierto);
  };
  btn.addEventListener('click', e => {
    e.stopPropagation();
    hechizosAbiertos.has(clave) ? hechizosAbiertos.delete(clave) : hechizosAbiertos.add(clave);
    pintar();
  });
  pintar();
  div.appendChild(btn);
  div.after(texto);
}

const COSTO_CLASE = 3;   // Puntos de Conocimiento
const listaHechizos = tipo => DATOS['hechizos' + capitalize(tipo || 'blanca')] || [];
const claseActual   = () => DATOS.clasesMago.find(c => c.id === estado.claseMago);

/** Hechizos que la clase de mago da sin gastar Puntos de Conocimiento */
function hechizosDeClase() {
  const clase = claseActual();
  if (!clase) return [];
  const nombres = [...(clase.gratis?.[mmr.tipoMagia] || [])];
  if (clase.elegir?.[mmr.tipoMagia]?.includes(estado.hechizoClase)) nombres.push(estado.hechizoClase);
  return nombres.map(n => [...(clase.propios || []), ...listaHechizos(mmr.tipoMagia)].find(h => h.nombre === n))
    .filter(Boolean).map(h => ({ ...fichaHechizo(h), gratis: true }));
}

function fichaHechizo(h) {
  return { nombre: h.nombre, nivel: h.nivel, em: h.em, disimulo: h.disimulo, tipo: mmr.tipoMagia, dificultad: dificultadDe(h) };
}

function renderMagia() {
  const cont = document.getElementById('cont-magia');
  if (!cont) return;
  cont.innerHTML = '';

  // Solo se puede tener un tipo de magia
  const tipo = ['blanca', 'negra', 'arcana'].find(t => nivelHab('Magia ' + capitalize(t)) > 0);
  if (tipo !== mmr.tipoMagia) {
    mmr.tipoMagia = tipo;
    mmr.hechizosElegidos = [];
    estado.claseMago = estado.hechizoClase = null;
  }
  const nivelMagia = nivelHab('Magia ' + capitalize(tipo));
  if (nivelMagia < 5) estado.claseMago = estado.hechizoClase = null;

  const gratis = hechizosDeClase();
  mmr.hechizosElegidos = mmr.hechizosElegidos
    .filter(h => !gratis.some(g => g.nombre === h.nombre))
    .map(h => fichaHechizo(listaHechizos(tipo).find(x => x.nombre === h.nombre)));
  estado.hechizos = [...gratis, ...mmr.hechizosElegidos];

  const costoDe  = nv => DATOS.costoHechizo?.[tipo]?.[nv] || nv;
  const ptsTotal = (DATOS.tablaCon?.[nivelMagia] || 0) + calcularModsVentajas().pts_conocimiento;
  const ptsGast  = mmr.hechizosElegidos.reduce((acc, h) => acc + costoDe(h.nivel), 0) + (estado.claseMago ? COSTO_CLASE : 0);
  const ptsResto = ptsTotal - ptsGast;

  const infoEl = document.getElementById('pts-conocimiento-info');
  if (infoEl) infoEl.innerHTML =
    `Puntos de Conocimiento (Magia ${capitalize(tipo)} nv ${nivelMagia}): ` +
    `<span class="num ${ptsResto < 0 ? 'danger' : 'text-gold'}">${ptsGast}</span> / <span class="num">${ptsTotal}</span>` +
    (ptsResto > 0 ? ` <span style="color:var(--muted);font-size:.78rem">(${ptsResto} libres)</span>` : '');

  const refrescar = () => { renderMagia(); actualizarDerivados(); };

  // ── Clase de mago (opcional, una sola, desde Magia 5) ──
  const cab = document.createElement('div');
  cab.className = 'hechizos-nivel-header';
  cab.innerHTML = `Clase de mago <span class="costo-nivel">${nivelMagia < 5 ? 'desde Magia nivel 5' : `opcional · ${COSTO_CLASE} pts`}</span>`;
  cont.appendChild(cab);
  if (nivelMagia >= 5) {
    const selDiv = document.createElement('div');
    selDiv.className = 'tipo-magia-sel';
    DATOS.clasesMago.filter(c => c.tipos.includes(tipo)).forEach(c => {
      const activa = c.id === estado.claseMago;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'tipo-magia-btn clase-mago' + (activa ? ' active' : '');
      btn.dataset.id = c.id;
      btn.textContent = c.nombre;
      btn.disabled = !activa && !estado.claseMago && ptsResto < COSTO_CLASE;
      btn.addEventListener('click', () => {
        estado.claseMago = activa ? null : c.id;
        estado.hechizoClase = null;
        refrescar();
      });
      adjuntarTooltip(btn, `<div class="tt-nombre">${c.nombre}</div><div class="tt-desc">${c.descripcion}</div>`);
      selDiv.appendChild(btn);
    });
    cont.appendChild(selDiv);
    const clase = claseActual();
    if (clase) {
      const p = document.createElement('p');
      p.className = 'text-muted';
      p.style.cssText = 'font-style:italic;margin-bottom:8px';
      p.textContent = clase.descripcion + (gratis.length ? ` Hechizos gratis: ${gratis.map(g => g.nombre).join(', ')}.` : '');
      cont.appendChild(p);
      const ops = clase.elegir?.[tipo];
      if (ops) {
        const sel = document.createElement('select');
        sel.id = 'sel-hechizo-clase';
        sel.style.cssText = 'margin-bottom:10px;max-width:280px';
        sel.innerHTML = '<option value="">— Elegí tu hechizo gratis —</option>'
          + ops.map(o => `<option value="${o}" ${o === estado.hechizoClase ? 'selected' : ''}>${o}</option>`).join('');
        sel.addEventListener('change', () => { estado.hechizoClase = sel.value || null; refrescar(); });
        cont.appendChild(sel);
      }
    }
  }

  // Hechizos que solo existen por la clase (no están en la lista general)
  (claseActual()?.propios || []).filter(h => gratis.some(g => g.nombre === h.nombre)).forEach(h => {
    const div = document.createElement('div');
    div.className = 'hechizo-item selected';
    div.innerHTML = `<span class="hechizo-nombre">${h.nombre}</span><span class="hechizo-em">EM: ${h.em}</span>
      <span class="hechizo-dif">Dif: ${h.dificultad}</span><span class="hechizo-dis">Dis: ${h.disimulo}</span>
      <span class="hechizo-costo-pts">gratis</span>`;
    cont.appendChild(div);
    agregarTexto(div, h);
  });

  // ── Hechizos por nivel (máx. 5 al crear) ──
  for (let nv = 1; nv <= Math.min(5, nivelMagia); nv++) {
    const hechizosNivel = listaHechizos(tipo).filter(h => h.nivel === nv);
    if (!hechizosNivel.length) continue;
    const costo  = costoDe(nv);
    const feMax  = nv <= 2 ? 3 : 2;
    const sinFe  = estado.fe > feMax;
    const header = document.createElement('div');
    header.className = 'hechizos-nivel-header';
    header.innerHTML = `Nivel ${nv} <span class="costo-nivel">${costo} pts c/u${sinFe ? ` · necesita Fe ${feMax} o menos` : ''}</span>`;
    cont.appendChild(header);

    hechizosNivel.forEach(hechizo => {
      const esGratis  = gratis.some(h => h.nombre === hechizo.nombre);
      const elegido   = esGratis || mmr.hechizosElegidos.some(h => h.nombre === hechizo.nombre);
      const req       = requisitoArcano(hechizo);
      const bloqueado = !elegido && (costo > ptsResto || sinFe || req.imposible);

      const div = document.createElement('div');
      div.className = 'hechizo-item' + (elegido ? ' selected' : '') + (bloqueado ? ' bloqueado' : '');
      div.dataset.nombre = hechizo.nombre;
      div.innerHTML = `
        <span class="hechizo-nombre">${hechizo.nombre}${req.texto ? `<small style="display:block;color:var(--${req.imposible ? 'danger' : 'muted'})">${req.texto}</small>` : ''}</span>
        <span class="hechizo-em">EM: ${hechizo.em}</span>
        <span class="hechizo-dif" title="Dificultad">Dif: ${fichaHechizo(hechizo).dificultad}</span>
        <span class="hechizo-dis" title="Disimulo: ${hechizo.disimulo}">Dis: ${hechizo.disimulo}</span>
        <span class="hechizo-costo-pts">${esGratis ? 'gratis' : costo + ' pts'}</span>`;
      div.addEventListener('click', () => {
        if (bloqueado || esGratis) return;
        mmr.hechizosElegidos = elegido
          ? mmr.hechizosElegidos.filter(h => h.nombre !== hechizo.nombre)
          : [...mmr.hechizosElegidos, hechizo];
        renderMagia();
        actualizarPendientes();
      });
      cont.appendChild(div);
      agregarTexto(div, hechizo);
    });
  }
}

// ── RENDER CANCIONES ─────────────────────────────────────────────────────────
const maxCanciones = () => DATOS.cancionesPorNivel?.[nivelHab('Música')] || 0;

function renderCanciones() {
  const cont  = document.getElementById('panel-canciones');
  const nivel = nivelHab('Música');
  const max   = maxCanciones();
  estado.canciones = (estado.canciones || [])
    .filter(n => DATOS.canciones.some(c => c.nombre === n && c.minimo <= nivel)).slice(0, max);
  cont.innerHTML = `<div class="pts-resumen">Canciones (Música nv ${nivel}):
    <span class="num text-gold">${estado.canciones.length}</span> / <span class="num">${max}</span></div>`;
  DATOS.canciones.forEach(c => {
    const elegida   = estado.canciones.includes(c.nombre);
    const bloqueada = !elegida && (c.minimo > nivel || estado.canciones.length >= max);
    const div = document.createElement('div');
    div.className = 'maestria-item' + (elegida ? ' selected' : '') + (bloqueada ? ' bloqueado' : '');
    div.innerHTML = `
      <div style="flex:1">
        <div class="maestria-nombre">${c.nombre}</div>
        <div class="maestria-carac" style="line-height:1.4;margin-top:2px">${c.descripcion}</div>
      </div>
      <span class="maestria-carac">${c.como}</span>
      <span class="maestria-costo" style="white-space:nowrap">Música ${c.minimo}+</span>`;
    div.addEventListener('click', () => {
      if (bloqueada) return;
      estado.canciones = elegida ? estado.canciones.filter(n => n !== c.nombre) : [...estado.canciones, c.nombre];
      renderCanciones();
      actualizarPendientes();
    });
    cont.appendChild(div);
  });
}

// ── RENDER MAESTRÍAS ─────────────────────────────────────────────────────────
function renderMaestrias(armasConMaestria) {
  const cont = document.getElementById('cont-maestrias');
  if (!cont) return;
  cont.innerHTML = '';

  armasConMaestria.forEach(({ nombre: arma, nivel }) => {
    const ptsTotales = DATOS.tablaMaestrias?.[nivel] || 0;
    const maxCant    = DATOS.maxMaestrias?.[nivel]   || 0;
    // La Especialización Dedicado da una maestría extra de 3 puntos
    const dedicado   = estado.especializaciones[arma] === 'Dedicado';
    const entra      = l => l.length <= maxCant && l.reduce((a, m) => a + m.costo, 0) <= ptsTotales;
    const cabe       = l => entra(l) || (dedicado && l.some((m, i) => m.costo === 3 && entra(l.filter((_, j) => j !== i))));
    const elegidas   = mmr.maestriasElegidas[arma] || [];
    while (!cabe(elegidas)) elegidas.pop();   // si bajó el nivel del arma
    const ptsGast    = elegidas.reduce((a, m) => a + m.costo, 0);

    // Header del arma
    const armaHeader = document.createElement('div');
    armaHeader.style.cssText = 'margin:12px 0 8px;';
    armaHeader.innerHTML = `
      <div class="hechizos-nivel-header">
        ${arma} — nivel ${nivel}
        <span class="costo-nivel">${elegidas.length}/${maxCant} maestrías · ${ptsGast}/${ptsTotales} pts${dedicado ? ' · Dedicado: +1 de 3 pts' : ''}</span>
      </div>`;
    cont.appendChild(armaHeader);

    // Info si no puede tener maestrías aún
    if (nivel < 7) {
      const info = document.createElement('p');
      info.className = 'text-muted';
      info.style.fontStyle = 'italic';
      info.textContent = `Necesitás nivel 7+ para tener maestrías (nivel actual: ${nivel}).`;
      cont.appendChild(info);
      return;
    }

    // Maestrías disponibles para este tipo de arma
    const maestriasDisp = DATOS.maestrias.filter(m => m.armas.includes(arma));

    maestriasDisp.forEach(maestria => {
      const elMaestria  = elegidas.find(m => m.nombre === maestria.nombre);
      const yaElegida   = !!elMaestria;
      const puedePagar  = yaElegida || cabe([...elegidas, maestria]);

      const div = document.createElement('div');
      div.className = 'maestria-item' + (yaElegida ? ' selected' : '') + (!puedePagar ? ' bloqueado' : '');
      div.innerHTML = `
        <span class="maestria-tipo" style="color:${maestria.tipo.startsWith('ataque')?'#5aad6a':'#7ec8e3'}">${maestria.tipo}</span>
        <span class="maestria-nombre">${maestria.nombre}</span>
        <span class="maestria-carac">${maestria.carac}</span>
        <span class="maestria-costo">${maestria.costo} pts</span>`;
      div.addEventListener('click', () => {
        if (!puedePagar && !yaElegida) return;
        if (yaElegida) {
          mmr.maestriasElegidas[arma] = elegidas.filter(m => m.nombre !== maestria.nombre);
        } else {
          if (!mmr.maestriasElegidas[arma]) mmr.maestriasElegidas[arma] = [];
          mmr.maestriasElegidas[arma].push({ nombre: maestria.nombre, costo: maestria.costo, tipo: maestria.tipo });
        }
        estado.maestrias = mmr.maestriasElegidas;
        renderMaestrias(obtenerArmasConMaestria());
        actualizarPendientes();
      });
      adjuntarTooltip(div, `<div class="tt-nombre">${maestria.nombre}</div><div class="tt-desc">${maestria.desc}</div>
        <div class="tt-section">Realizable con</div><div style="font-size:.78rem">${maestria.con}</div>
        <div class="tt-section">Combina con</div><div style="font-size:.78rem">${maestria.combinaciones}</div>`);
      cont.appendChild(div);
    });
  });
}

// ── RENDER REZO ──────────────────────────────────────────────────────────────
function maxBendiciones() {
  const base = DATOS.bendicionesPorNivel?.[nivelHab(REZO)] || 0;
  return base ? base + calcularModsVentajas().bendiciones_extra : 0;
}

/** Entran hasta el máximo, más una de protección si la Especialización de Rezo la otorga */
function cabenBendiciones(ids) {
  const max = maxBendiciones();
  const prot = estado.especializaciones[REZO] === 'Protección contra la Oscuridad'
    && ids.some(id => BEND_PROTECCION.includes(DATOS.bendiciones.find(b => b.id === id).nombre));
  return ids.length <= max + (prot ? 1 : 0);
}
const BEND_PROTECCION = ['Protección contra la Magia', 'Protección contra la Oscuridad'];

function renderRezo() {
  const cont = document.getElementById('panel-rezo');
  if (!cont) return;
  cont.innerHTML = '';

  // Sin Rezo 5+ no hay bendiciones
  if (nivelHab(REZO) < 5) { estado.bendiciones = []; return; }

  const info = DATOS.religiones[estado.religion];
  if (!info || !estado.dios) {
    cont.innerHTML = `<p class="text-muted" style="font-style:italic;margin-bottom:8px">Elegí tu ${info ? 'dios principal' : 'religión'} en el paso 1 para ver las bendiciones.</p>`;
    const btn = document.createElement('button');
    btn.className = 'btn btn-outline btn-sm';
    btn.textContent = 'Ir al paso 1';
    btn.addEventListener('click', () => irAPaso(0));
    cont.appendChild(btn);
    return;
  }

  // Dios principal primero; los demás de su religión con -2 a la tirada
  const deLaReligion = DATOS.bendiciones.filter(b => b.religion === estado.religion);
  const penal  = calcularModsVentajas().otros_dioses_gratis ? 'sin penalizador' : '-2 a la tirada de Rezo';
  const grupos = [[estado.dios, 'dios principal', deLaReligion.filter(b => b.dios === estado.dios)],
    ...info.dioses.filter(d => d !== estado.dios).map(d => [d, penal, deLaReligion.filter(b => b.dios === d)])];
  if (estado.especializaciones[REZO] === 'Protección contra la Oscuridad') {
    grupos.splice(1, 0, ['Por tu Especialización', 'una extra', BEND_PROTECCION
      .filter(n => !deLaReligion.some(b => b.nombre === n))
      .map(n => DATOS.bendiciones.find(b => b.nombre === n))]);
  }

  // Si cambió la religión o bajó el nivel de Rezo, descartar las que sobran
  const visibles = grupos.flatMap(g => g[2]).map(b => b.id);
  estado.bendiciones = estado.bendiciones.filter(id => visibles.includes(id));
  while (!cabenBendiciones(estado.bendiciones)) estado.bendiciones.pop();

  const resumen = document.createElement('div');
  resumen.className = 'pts-resumen';
  resumen.innerHTML = `Bendiciones (${estado.dios}, Rezo nv ${nivelHab(REZO)}): `
    + `<span class="num text-gold">${estado.bendiciones.length}</span> / <span class="num">${maxBendiciones()}</span>`;
  cont.appendChild(resumen);

  const elegidasNombres = estado.bendiciones.map(id => DATOS.bendiciones.find(b => b.id === id).nombre);
  grupos.forEach(([titulo, nota, lista]) => {
    if (!lista.length) return;
    const header = document.createElement('div');
    header.className = 'hechizos-nivel-header';
    header.innerHTML = `${titulo} <span class="costo-nivel">${nota}</span>`;
    cont.appendChild(header);

    lista.forEach(b => {
      const elegida   = estado.bendiciones.includes(b.id);
      const bloqueada = !elegida && (elegidasNombres.includes(b.nombre) || !cabenBendiciones([...estado.bendiciones, b.id]));
      const div = document.createElement('div');
      div.className = 'maestria-item' + (elegida ? ' selected' : '') + (bloqueada ? ' bloqueado' : '');
      div.dataset.id = b.id;
      div.innerHTML = `
        <div style="flex:1">
          <div class="maestria-nombre">${b.nombre}</div>
          <div class="maestria-carac${elegida ? '' : ' texto-corto'}" style="line-height:1.4;margin-top:2px">${b.descripcion}</div>
          <div class="maestria-carac" style="margin-top:2px"><b>Duración:</b> ${b.duracion} · <b>Preparación:</b> ${b.preparacion}</div>
        </div>
        <span class="maestria-costo" style="white-space:nowrap">${/^\d/.test(b.costo_rezo) ? b.costo_rezo + ' PR' : 'PR: ver'}</span>`;
      div.addEventListener('click', () => {
        if (bloqueada) return;
        estado.bendiciones = elegida
          ? estado.bendiciones.filter(id => id !== b.id)
          : [...estado.bendiciones, b.id];
        renderRezo();
        actualizarPendientes();
      });
      adjuntarTooltip(div, `<div class="tt-nombre">${b.nombre}</div><div class="tt-desc">${b.descripcion}</div>
        <div class="tt-section">Objetivo</div><div style="font-size:.78rem">${b.objetivo}</div>`);
      cont.appendChild(div);
    });
  });
}

function capitalize(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

// ── GENERADOR DE NOMBRES ──────────────────────────────────────────────────────
const NOMBRES_PUEBLO = {
  "Antiriano": {
    "m": ["Arnald","Arthom","Brad","Dan","Derric","Eldum","Finn","Frederick","Gerard","Haven","Hugh","Liam","Rath","Thomas","Tolmen","Wilkins"],
    "f": ["Aleeka","Alissa","Anne","Elizabeth","Emmelia","Evelyn","Fedith","Kareena","Nilmaneth","Ophelia","Triana"]
  },
  "Athrian": {
    "m": ["Anton","Athran","Beirenen","Davroth","Jarielan","Lightsunen","Malduin","Tolman"],
    "f": ["Annete","Loriene","Meryana","Vaalthea","Xiamara"]
  },
  "Ceotano": {
    "m": ["Avain","Bedwyr","Brennon","Bran","Colman","Conn","Conrey","Cormath","Ennthis","Regan"],
    "f": ["Aife","Bliene","Ciara","Erieth","Gwenvivar","Nevine","Siobhan"]
  },
  "Gemilanés": {
    "m": ["Gudven","Horten","Luanthen","Olfen","Umilorn","Varyarth"],
    "f": ["Adelha","Afridh","Hanna","Jofradh","Katherinen","Maelen","Runa"]
  },
  "Gragdaraz": {
    "m": ["Felwin Dar' Am","Jaggerdan","Maudeer","Narvan","Oubin","Q'Arth","Qu' Danem","Souldomen","Xae Arth","Xartain"],
    "f": ["Agletha","Kaueena","Neenyah","Ninneth","Onia","Soulmeia","Xintara","Zevetah"]
  },
  "Haerviliano": {
    "m": ["Arnolth","Arthom","Bertrand","Drenard","Eldum","Gerard","Gouldfrey","Haven","Jaques","John","Liam","Marcus","Rath","Richard","Thomas","Willian","Wilkins"],
    "f": ["Alith","Cecile","Elizabeth","Evelyn","Grisla","Myelle"]
  },
  "Montañés": {
    "m": ["Brom","Cromen","Drom","Dulfeir","Heidrunn","Holfain","Hugher","Torhill","Tornek"],
    "f": ["Dagma","Darhan","Dartan","Kula","Omath","Thora","Yngvil"]
  },
  "Ninniel": {
    "m": ["Arron","Bildeth","Finn","Herning","Hops","Ianen","Pots","Pylks","Winard","Whisks"],
    "f": ["Angiele","Brigthe","Froya","Hanna","Jen","Minna","Tila","Tilla","Vina","Whirs"]
  },
  "Snoteikano": {
    "m": ["Bjormen","Blodenson","Dagmer","Einar","Holtrain","Ragmar","Sigfroid"],
    "f": ["Aerya","Alesta","Allegra","Fridan","Inga","Thora","Veiditha"]
  },
};

function generarNombre() {
  const pueblo = estado.pueblo;
  if (!pueblo || !NOMBRES_PUEBLO[pueblo]) return;
  const genero = Math.random() < 0.5 ? 'm' : 'f';
  const lista  = NOMBRES_PUEBLO[pueblo][genero];
  const nombre = lista[Math.floor(Math.random() * lista.length)];
  const inp    = document.getElementById('inp-nombre');
  if (inp) {
    inp.value    = nombre;
    estado.nombre = nombre;
    // Animación breve
    inp.style.transition = 'background .2s';
    inp.style.background = 'rgba(201,168,76,.15)';
    setTimeout(() => { inp.style.background = ''; }, 400);
  }
}
