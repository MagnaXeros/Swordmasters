// crear.js — lógica del wizard de creación de personaje
import { cargarDatos } from './api.js';
import { estado, guardar, exportarJSON, calcularBase, calcularDerivados,
         tablaCarac, costePts, puntosCaracGastados,
         costeHab, puntosHabGastados, calcularPuntosCultura,
         puntosCulturaGastados, TABLA_HAB } from './estado.js';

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
    conectarEventos();
    irAPaso(0);
  } catch (e) {
    alert('Error al cargar los datos: ' + e.message);
  }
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
  puebloActual  = DATOS.pueblos[nombre];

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

  // Inicializar características en 2
  DATOS.caracteristicas.forEach(c => { estado.caracteristicas[c] = 2; });

  // Render
  renderCaracteristicas();
  actualizarPtosHab();
  construirHabilidadesPueblo();
  actualizarDerivados();
  renderVentajas();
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
          <div class="pueblo-stat-val">${especial.find(e => e.includes('Fe mínima')) ? especial.find(e => e.includes('Fe mínima')).match(/\d/)?.[0] ?? '1' : '1'}</div>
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
        <div class="pueblo-hab-titulo">Habilidades del pueblo (elegís 3) — todas en nivel 5</div>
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

function cambiarCaracteristica(nombre, dir) {
  if (!puebloActual) return;
  const tabla     = tablaCarac(nombre, puebloActual);
  const valActual = estado.caracteristicas[nombre] || 2;
  const dest      = (puebloActual.destacadas  || []).includes(nombre);
  const pen       = (puebloActual.penalizadas || []).includes(nombre);
  const valNuevo  = valActual + dir;

  // Destacadas: max 9 — Resto: max 8 — Mínimo 2 para todas
  const maxVal = dest ? 9 : 8;
  if (valNuevo < 2 || valNuevo > maxVal) return;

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
    const maxVal   = dest ? 9 : 8;
    const btnMinus = item.querySelector('button[data-dir="-1"]');
    const btnPlus  = item.querySelector('button[data-dir="1"]');
    if (btnMinus) btnMinus.disabled = val <= 2;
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
    const esArma  = nombre === 'Tipo de Arma a Elegir';
    const formula = esArma ? '— elegí un tipo de arma' : (DATOS.habilidades[nombre] || '');

    const div = document.createElement('div');
    div.className = 'hab-check';
    div.dataset.hab = nombre;
    div.innerHTML = `
      <span class="check-box">✓</span>
      <span class="hab-name">${nombre}</span>
      <span class="hab-formula">${formula}</span>`;
    div.addEventListener('click', () => toggleHabPueblo(nombre, div));
    cont.appendChild(div);
  });

  // Select de arma según restricciones del pueblo
  const armaDiv = document.getElementById('arma-select-wrap');
  armaDiv.innerHTML = '';
  if (puebloActual.habilidades_pueblo.includes('Tipo de Arma a Elegir')) {
    const tiposDisp = tiposArmaParaPueblo();
    const wrap = document.createElement('div');
    wrap.className = 'arma-select';
    wrap.id = 'arma-select-inner';
    wrap.innerHTML = `<label>Tipo de arma:</label>
      <select id="sel-arma">
        <option value="">— Elegí —</option>
        ${tiposDisp.map(a => `<option value="${a}">${a}</option>`).join('')}
      </select>`;
    armaDiv.appendChild(wrap);
    document.getElementById('sel-arma').addEventListener('change', e => {
      estado.armaElegida = e.target.value;
      // Refrescar tabla de habilidades para mostrar nivel 5 del arma elegida
      marcarEstrellasPueblo();
      actualizarPendientes();
    });
  }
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
    if (estado.habilidadesPueblo.length >= 3) return;
    estado.habilidadesPueblo.push(nombre);
    el.classList.add('selected');
  }
  const armaInner = document.getElementById('arma-select-inner');
  if (armaInner) {
    armaInner.classList.toggle('visible', estado.habilidadesPueblo.includes('Tipo de Arma a Elegir'));
  }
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
    const esIdioma  = nombre === 'Idioma';
    const tr = document.createElement('tr');
    tr.dataset.hab = nombre;

    // Especialización: idioma usa select especial, resto usa input texto
    const especCell = esIdioma
      ? `<td id="idioma-select-cell">
           <span style="font-size:.75rem;color:var(--muted);font-style:italic">Asignás puntos → elegís idioma</span>
         </td>`
      : `<td><input type="text" class="espec-input" placeholder="—" data-hab="${nombre}"
             style="width:110px;padding:3px 6px;font-size:.82rem;" /></td>`;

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
    tbody.appendChild(tr);
  });

  tbody.addEventListener('input', e => {
    if (e.target.classList.contains('pts-input')) {
      const h         = e.target.dataset.hab;
      const totalExtra= parseInt(e.target.value) || 0;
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
      if (h === 'Idioma') renderIdiomaSelects();
      // Refrescar MMR si cambian habilidades relevantes
      if (['Magia Blanca','Magia Negra','Magia Arcana','Rezo'].includes(h) ||
          obtenerArmasConMaestria().some(a => a.nombre === h)) {
        actualizarMMRTabs();
      }
    }
    if (e.target.classList.contains('espec-input')) {
      estado.especializaciones[e.target.dataset.hab] = e.target.value;
    }
  });
}

/** Auto-reparte el total de niveles extra entre cultura (primero) y hab (resto) */
function calcularCulturaAuto(nombre, totalExtra) {
  if (!puebloActual) return 0;
  const puebloBase  = estado.habilidadesPueblo.includes(nombre) ? 5 : 0;
  const sabid       = estado.caracteristicas['Sabiduría'] || 0;
  const mods        = calcularModsVentajas();
  const disponibles = calcularPuntosCultura(sabid, puebloActual.cultura_especial)
                    + (mods.pts_cultura || 0);

  // Puntos de cultura gastados en OTRAS habilidades (no la actual)
  const gastadosSinEsta = Object.entries(estado.cultura).reduce((acc, [h, c]) => {
    if (h === nombre || !c) return acc;
    const base = estado.habilidadesPueblo.includes(h) ? 5 : 0;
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
const MAGIAS = ['Magia Arcana', 'Magia Blanca', 'Magia Negra'];
const REZO   = 'Rezo';

function nivelHab(nombre) {
  const base = estado.habilidadesPueblo.includes(nombre) ? 5 : 0;
  return base + (estado.habilidades[nombre] || 0);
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
/** Genera los selects de idioma: uno por nivel asignado, excluyendo los del pueblo */
function renderIdiomaSelects() {
  const cell = document.getElementById('idioma-select-cell');
  if (!cell) return;

  // Guard: si app.py no fue actualizado todavía
  if (!DATOS.todosIdiomas || !DATOS.idiomasPueblo) {
    cell.innerHTML = `<span style="font-size:.75rem;color:var(--danger)">⚠ Actualizá app.py para habilitar idiomas</span>`;
    return;
  }

  const puebloData    = DATOS.idiomasPueblo?.[estado.pueblo] || {};
  const idiomasPueblo = [...(puebloData.nativos||[]), ...(puebloData.conocidos||[])];
  const disponibles   = (DATOS.todosIdiomas || []).filter(i => !idiomasPueblo.includes(i));

  const totalNivel = (estado.habilidadesPueblo.includes('Idioma') ? 5 : 0)
                   + (estado.habilidades['Idioma'] || 0);

  if (totalNivel === 0) {
    cell.innerHTML = `<span style="font-size:.75rem;color:var(--muted);font-style:italic">Asignás puntos → elegís idioma</span>`;
    estado.idiomasElegidos = {};
    return;
  }

  // 1 idioma nuevo por cada 3 niveles (mínimo 1)
  const cantSlots = Math.max(1, Math.floor(totalNivel / 3));
  if (!estado.idiomasElegidos) estado.idiomasElegidos = {};
  const elegidos = estado.idiomasElegidos;

  let html = `<div class="idioma-selects">`;
  for (let i = 0; i < cantSlots; i++) {
    const key = `idioma_${i}`;
    const val = elegidos[key] || '';
    html += `<select class="idioma-select" data-key="${key}"
        style="font-size:.78rem;padding:2px 4px;margin:1px 0;width:130px">
      <option value="">— Idioma ${i+1} —</option>
      ${disponibles.map(id => `<option value="${id}" ${val===id?'selected':''}>${id}</option>`).join('')}
    </select>`;
  }
  html += `</div>`;
  if (idiomasPueblo.length) {
    html += `<div style="font-size:.7rem;color:var(--muted);margin-top:3px">
      Ya sabés: ${idiomasPueblo.map(i=>`<span style="color:var(--gold-dim)">${i}</span>`).join(', ')}
    </div>`;
  }
  cell.innerHTML = html;

  cell.querySelectorAll('.idioma-select').forEach(sel => {
    sel.addEventListener('change', () => {
      const otros = Object.entries(elegidos)
        .filter(([k]) => k !== sel.dataset.key).map(([,v]) => v);
      if (sel.value && otros.includes(sel.value)) {
        alert(`Ya elegiste ${sel.value} en otro slot.`);
        sel.value = elegidos[sel.dataset.key] || '';
        return;
      }
      elegidos[sel.dataset.key] = sel.value;
      estado.idiomasElegidos = elegidos;
      actualizarPendientes();
    });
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
  const base      = estado.habilidadesPueblo.includes(nombre) ? 5 : 0;
  const desde     = base + cultExtra;
  const hasta     = desde + habExtra;
  const costo     = Math.max(0, (TABLA_HAB[hasta] ?? 0) - (TABLA_HAB[desde] ?? 0));
  const el        = document.getElementById('costo_' + safeid(nombre));
  if (el) el.textContent = costo > 0 ? costo + ' pts' : '—';
}

/** Muestra un select de especialización para habilidades de pueblo que lo tengan */
function renderEspecSelect(nombre) {
  const especs = DATOS.especializaciones?.[nombre];
  if (!especs?.length) return;

  // Buscar la celda de especialización en la fila de esta habilidad
  const tr = document.querySelector(`tr[data-hab="${nombre}"]`);
  if (!tr) return;
  const especTd = tr.querySelector('.espec-input')?.closest('td');
  if (!especTd) return;

  // Si ya tiene un select, no recrear
  if (especTd.querySelector('.espec-select')) return;

  const val = estado.especializaciones[nombre] || '';
  const sel = document.createElement('select');
  sel.className = 'espec-select';
  sel.style.cssText = 'font-size:.78rem;padding:2px 4px;width:130px';
  sel.innerHTML = `<option value="">— Especialización —</option>`
    + especs.map(e => `<option value="${e}" ${val===e?'selected':''}>${e}</option>`).join('');
  sel.addEventListener('change', () => {
    estado.especializaciones[nombre] = sel.value;
  });

  // Reemplazar el input de texto por el select
  const inp = especTd.querySelector('.espec-input');
  if (inp) inp.replaceWith(sel);
  else especTd.appendChild(sel);
}

function actualizarChequeo(nombre) {
  const formula    = DATOS.habilidades[nombre];
  const baseStats  = calcularBase(formula, estado.caracteristicas);
  const esArmaPueblo = estado.habilidadesPueblo.includes('Tipo de Arma a Elegir')
                    && nombre === estado.armaElegida;
  const puebloBase = (estado.habilidadesPueblo.includes(nombre) || esArmaPueblo) ? 5 : 0;
  const totalExtra = estado.habilidades[nombre] || 0;
  const total      = puebloBase + totalExtra;
  const el         = document.getElementById('chq_' + safeid(nombre));
  if (el) el.textContent = total > 0 ? baseStats + total : '—';
}

function actualizarChequeos() { Object.keys(DATOS.habilidades).forEach(actualizarChequeo); }

function actualizarPtosHab() {
  if (!puebloActual) return;
  const mods         = calcularModsVentajas();
  const totalBase    = puebloActual.puntos_hab;
  const gastados     = puntosHabGastados(estado.habilidadesPueblo);
  const gastadosComb = puntosHabCombateGastados();
  const gastadosLibre= puntosHabLibreGastados();
  const resto        = totalBase - gastados;

  let html = `Pts Habilidades: <span class="num ${resto < 0 ? 'danger' : ''}">${gastados}</span> / <span class="num">${totalBase}</span>`;

  if (mods.pts_hab_combate > 0) {
    const restoComb = mods.pts_hab_combate - gastadosComb;
    html += ` &nbsp;·&nbsp; <span style="color:#aabcd4">⚔ Combate: <span class="${restoComb < 0 ? 'danger' : ''}">${gastadosComb}</span>/${mods.pts_hab_combate}</span>`;
  }
  if (mods.pts_hab_libre > 0) {
    const restoLibre = mods.pts_hab_libre - gastadosLibre;
    html += ` &nbsp;·&nbsp; <span style="color:#9ac49a">🎯 Libre: <span class="${restoLibre < 0 ? 'danger' : ''}">${gastadosLibre}</span>/${mods.pts_hab_libre}</span>`;
  }

  const el = document.getElementById('pts-hab-info');
  if (el) el.innerHTML = html;
  actualizarPendientes();
}

function marcarEstrellasPueblo() {
  document.querySelectorAll('.pueblo-star').forEach(el => { el.textContent = ''; });
  document.querySelectorAll('.nivel-pueblo-base').forEach(el => { el.style.display = 'none'; });
  document.querySelectorAll('.pts-input').forEach(inp => {
    inp.max   = 8;
    inp.title = 'Niveles extra totales (máx. 8)';
  });

  // Lista efectiva: reemplaza 'Tipo de Arma a Elegir' por el arma real elegida
  const habsEfectivas = estado.habilidadesPueblo.map(h =>
    h === 'Tipo de Arma a Elegir' && estado.armaElegida ? estado.armaElegida : h
  );

  habsEfectivas.forEach(nombre => {
    const starEl = document.getElementById('star_' + safeid(nombre));
    if (starEl) starEl.textContent = '⭐';
    const baseEl = document.getElementById('base_' + safeid(nombre));
    if (baseEl) baseEl.style.display = 'inline';
    const inp = document.querySelector(`.pts-input[data-hab="${nombre}"]`);
    if (inp) {
      inp.max   = 3;
      inp.title = 'Niveles extra sobre el 5 de base (máx. 3 → total 8)';
      if ((parseInt(inp.value) || 0) > 3) { inp.value = 3; estado.habilidades[nombre] = 3; }
    }
    // Mostrar select de especialización si corresponde
    renderEspecSelect(nombre);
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
  if (!puebloActual) return ventaja.costo;
  return ventaja.costo_pueblo?.[estado.pueblo] ?? ventaja.costo;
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
    const descuento = costo < costoBase;
    const noPuede   = ventajaNoPuede(ventaja);

    const div = document.createElement('div');
    div.className = 'vd-item' + (noPuede ? ' bloqueado' : '');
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
    cont.appendChild(div);
  });

  actualizarResumenPuntos();
}

// ── RENDER DEFECTOS ───────────────────────────────────────────────────────────
function renderDefectos() {
  const cont = document.getElementById('cont-defectos');
  cont.innerHTML = '';

  DATOS.defectos.forEach(defecto => {
    const div = document.createElement('div');
    div.className = 'vd-item';
    div.dataset.id = defecto.id;

    div.innerHTML = `
      <div class="vd-item-header">
        <div class="vd-item-name">${defecto.nombre}</div>
        <div class="vd-item-d20">d20: ${defecto.d20}</div>
      </div>`;

    div.addEventListener('click', () => toggleDefecto(defecto.id, false, div));
    adjuntarTooltip(div, buildTooltipDefecto(defecto));
    cont.appendChild(div);
  });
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
      const puebloBase  = estado.habilidadesPueblo.includes(req.habilidad) ? 5 : 0;
      const extra       = estado.habilidades[req.habilidad] || 0;
      const cultExtra   = estado.cultura[req.habilidad] || 0;
      const nivelTotal  = puebloBase + extra + cultExtra;
      if (nivelTotal < req.valor) return true;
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
  actualizarResumenPuntos();
}

function toggleVentaja(id, el) {
  if (el.classList.contains('bloqueado')) return;    // no se puede, pero tooltip sigue
  if (el.classList.contains('incompatible')) return; // idem
  const ventaja    = DATOS.ventajas.find(v => v.id === id);
  const costoFinal = costoVentajaParaPueblo(ventaja);
  const idx        = vd.ventajasElegidas.findIndex(v => v.id === id);

  if (idx >= 0) {
    vd.ventajasElegidas.splice(idx, 1);
    el?.classList.remove('selected-v');
  } else {
    const gastados = puntosVentajasGastados();
    if (gastados + costoFinal > puntosVentajasDisponibles()) return;
    vd.ventajasElegidas.push({ id, costoFinal });
    el?.classList.add('selected-v');
  }
  estado.ventajas = vd.ventajasElegidas.map(v => v.id);
  actualizarResumenPuntos();
  // Refrescar todo lo que depende de ventajas
  actualizarDerivados();
  actualizarPtosHab();
  actualizarPtosCultura();
  actualizarFeInput();
  actualizarMaxHabilidades();
  renderEfectosVentajas();
  actualizarPendientes();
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

let _rerollAzarUsado = false;

function tirarDefectoAzar() {
  if (vd.defectosElegidos.length >= 2) { alert('Ya elegiste el máximo de 2 defectos.'); return; }

  const tirarUno = () => {
    const n = Math.ceil(Math.random() * 20);
    return DATOS.defectos.find(d => d.d20 === n) || null;
  };

  const defecto = tirarUno();
  if (!defecto) {
    alert('Resultado especial (20): elegí un defecto manualmente de la lista.');
    return;
  }
  if (vd.defectosElegidos.find(d => d.id === defecto.id)) {
    alert(`Tiraste "${defecto.nombre}", pero ya lo tenés elegido. Elegí otro manualmente.`);
    return;
  }

  const puedeRetirar = !_rerollAzarUsado;
  const msg = `🎲 Resultado: "${defecto.nombre}"\n\n${defecto.descripcion}\n\n` +
    (puedeRetirar
      ? 'OK = aceptar   ·   Cancelar = tirar una vez más (sin vuelta atrás)'
      : 'Es tu última tirada. OK = aceptar   ·   Cancelar = no agregar defecto al azar');

  if (confirm(msg)) {
    _confirmarDefectoAzar(defecto);
  } else if (puedeRetirar) {
    _rerollAzarUsado = true;
    const defecto2 = tirarUno();
    if (!defecto2) {
      alert('Resultado especial (20): elegí un defecto manualmente.');
      return;
    }
    if (confirm(`🎲 Segunda tirada (última): "${defecto2.nombre}"\n\n${defecto2.descripcion}\n\nOK = aceptar   ·   Cancelar = no agregar defecto al azar`)) {
      _confirmarDefectoAzar(defecto2);
    }
  }
}

function _confirmarDefectoAzar(defecto) {
  if (vd.defectosElegidos.find(d => d.id === defecto.id)) {
    alert(`"${defecto.nombre}" ya lo tenés elegido. No se agregó.`); return;
  }
  vd.defectosElegidos.push({ id: defecto.id, azar: true });
  estado.defectos = vd.defectosElegidos.map(d => d.id);

  const el = document.querySelector(`#cont-defectos .vd-item[data-id="${defecto.id}"]`);
  if (el) {
    el.classList.add('selected-d');
    const tag = document.createElement('span');
    tag.className = 'azar-tag';
    tag.style.cssText = 'color:var(--gold);font-size:.7rem;margin-left:6px;font-family:Cinzel,serif';
    tag.textContent = '[azar]';
    el.querySelector('.vd-item-name').appendChild(tag);
  }

  // Deshabilitar el botón: solo se puede tener un defecto al azar
  const btn = document.getElementById('btn-defecto-azar');
  if (btn) { btn.disabled = true; btn.title = 'Ya tenés un defecto al azar'; }

  actualizarResumenPuntos();
}

// ── TOOLTIPS ──────────────────────────────────────────────────────────────────
let tooltipTimeout = null;
const tooltip = () => {
  let tt = document.getElementById('sm-global-tooltip');
  if (!tt) { tt = document.createElement('div'); tt.id = 'sm-global-tooltip'; document.body.appendChild(tt); }
  return tt;
};

function adjuntarTooltip(el, htmlContent) {
  el.addEventListener('mouseenter', (e) => {
    clearTimeout(tooltipTimeout);
    const tt = tooltip(); if (!tt) return;
    tt.innerHTML = htmlContent;
    tt.style.cssText = 'position:fixed;z-index:99999;pointer-events:none;display:block;width:max-content;max-width:360px;background:#1a1610;border:1px solid #c9a84c55;border-radius:8px;padding:12px 14px;box-shadow:0 8px 32px rgba(0,0,0,.7);font-size:.82rem;line-height:1.45;color:#e8dcc8;opacity:1;';
    posicionarTooltip(e);
  });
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
  const descuento  = costo < costoBase;
  const noPuede    = ventajaNoPuede(ventaja);
  const requisitos = ventaja.requisitos || [];

  // Calcular requisitos incumplidos para mostrar arriba si hay bloqueo
  const incumplidos = requisitos.filter(r => {
    if (r.tipo === 'carac_min') return (estado.caracteristicas[r.carac] || 0) < r.valor;
    if (r.tipo === 'habilidad_min') {
      const pb = estado.habilidadesPueblo.includes(r.habilidad) ? 5 : 0;
      return pb + (estado.habilidades[r.habilidad]||0) + (estado.cultura[r.habilidad]||0) < r.valor;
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
        const pb  = estado.habilidadesPueblo.includes(r.habilidad) ? 5 : 0;
        const niv = pb + (estado.habilidades[r.habilidad]||0) + (estado.cultura[r.habilidad]||0);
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
const HAB_NO_ELEGIBLES_TALENTOSO = [
  ...HAB_COMBATE, 'Combate sin Armas', 'Esquivar', 'Asesinar/Noquear',
  'Magia Arcana','Magia Blanca','Magia Negra','Rezo',
  // habilidades de cultura (usan Sabiduría)
  'Conocimiento sobre Animales','Conocimiento Criaturas Fantásticas',
  'Conocimiento Religioso','Conocimiento sobre Dragones',
  'Hierbas y Pociones','Historias y Leyendas','Idioma',
  'Leer y Escribir','Teoría de la Magia',
];

function calcularModsVentajas() {
  const ids = new Set(vd.ventajasElegidas.map(v => v.id));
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
    rezo_max:         8,
    magia_max:        8,
    arma_max:         8,
  };

  if (ids.has('magia_sangre')) {
    mods.fe_min     = 1;
    mods.magia_max  = 9;
    mods.esencia_bonus += 2;  // 4pts = +2; con 5pts = +4 (simplificamos a +2 base)
  }
  if (ids.has('bendecido_dioses')) {
    mods.fe_max   = 5;
    mods.rezo_max = 9;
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

function puntosHabCombateGastados() {
  return HAB_COMBATE.reduce((acc, h) => {
    const totalExtra = estado.habilidades[h] || 0;
    const cultExtra  = estado.cultura[h]     || 0;
    const habExtra   = Math.max(0, totalExtra - cultExtra);
    const base       = estado.habilidadesPueblo.includes(h) ? 5 : 0;
    const desde      = base + cultExtra;
    const hasta      = base + totalExtra;
    return acc + Math.max(0, (TABLA_HAB[hasta]??0) - (TABLA_HAB[desde]??0));
  }, 0);
}

function puntosHabLibreGastados() {
  return Object.entries(estado.habilidades).reduce((acc, [h, totalExtra]) => {
    if (!totalExtra) return acc;
    if (HAB_NO_ELEGIBLES_TALENTOSO.includes(h)) return acc;
    const cultExtra = estado.cultura[h] || 0;
    const base      = estado.habilidadesPueblo.includes(h) ? 5 : 0;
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

  if (ids.has('magia_sangre'))       items.push('⚗ Fe mín 1 · Magia hasta nivel 9 · +2 Esencia Mágica');
  if (ids.has('bendecido_dioses'))   items.push('✦ Fe máx 5 · Rezo hasta nivel 9');
  if (ids.has('gigante'))            items.push('💪 +4 Puntos de Vida');
  if (ids.has('maestro_armas'))      items.push('⚔ +3 pts para combate · un arma hasta nivel 9');
  if (ids.has('talentoso'))          items.push('🎯 +4 pts (no-Sab, no-combate)');
  if (ids.has('estudioso'))          items.push('📚 +4 Puntos de Cultura');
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

  // Mínimo por pueblo (algunos tienen Fe mínima 2 o 3)
  const especial    = puebloActual?.especial || [];
  const feMInPueblo = especial.find(e => e.includes('Fe mínima')) ?
    parseInt(especial.find(e => e.includes('Fe mínima')).match(/\d/)?.[0] ?? '2') : 2;

  const ids = new Set(vd.ventajasElegidas.map(v => v.id));
  const feMin = ids.has('magia_sangre') ? 1 : feMInPueblo;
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
  const mods = calcularModsVentajas();

  // Habilidades de pueblo efectivas (incluyendo arma elegida)
  const habsEfectivas = new Set(estado.habilidadesPueblo.map(h =>
    h === 'Tipo de Arma a Elegir' && estado.armaElegida ? estado.armaElegida : h
  ));

  // Rezo y Magias
  ['Rezo'].forEach(h => {
    const inp = document.querySelector(`.pts-input[data-hab="${h}"]`);
    if (!inp) return;
    if (habsEfectivas.has(h)) { inp.max = 3; return; }
    inp.max = mods.rezo_max;
  });
  ['Magia Arcana','Magia Blanca','Magia Negra'].forEach(h => {
    const inp = document.querySelector(`.pts-input[data-hab="${h}"]`);
    if (inp) inp.max = mods.magia_max;
  });
  // Armas: Maestro de Armas sube el max a 9, pero NO para el arma de pueblo (ya está en 3 extra)
  HAB_COMBATE.forEach(h => {
    const inp = document.querySelector(`.pts-input[data-hab="${h}"]`);
    if (!inp) return;
    if (habsEfectivas.has(h)) return;  // arma de pueblo: max 3 extra, no tocar
    inp.max = mods.arma_max;
  });
}

function actualizarDerivados() {
  if (!puebloActual) return;
  const mods = calcularModsVentajas();
  const d    = calcularDerivados(puebloActual, mods);

  const pvStr = estado.pvRoll
    ? `${d.pv}${mods.pv_bonus ? ' (+'+mods.pv_bonus+' Gigante)' : ''} (${d.pvBase}+${estado.pvRoll})`
    : `${d.pvBase} + tirada`;
  setDeriv('der-pv',       pvStr);
  setDeriv('der-reaccion', d.reaccion || '—');
  setDeriv('der-psangre',  d.psangre  || '—');
  setDeriv('der-esencia',  d.esencia  || 0);
  setDeriv('der-defmagia', d.defMagia || '—');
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
  document.getElementById('sel-pueblo').addEventListener('change', onPuebloChange);
  document.getElementById('inp-nombre').addEventListener('input', e => { estado.nombre = e.target.value; });
  document.getElementById('btn-nombre-azar')?.addEventListener('click', () => {
    if (!estado.pueblo) { alert('Elegí un pueblo primero'); return; }
    generarNombre();
  });
  document.getElementById('inp-fe').addEventListener('change', e => {
    estado.fe = parseInt(e.target.value) || 3;
    actualizarDerivados();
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
    btnPV.addEventListener('click', function onPrimeraTirada() {
      if (estado.pvRoll !== null) return; // ya tiró
      const dado = () => Math.ceil(Math.random() * 6);
      const suma = dado() + dado() + dado();
      const resEl = document.getElementById('pv-resultado');
      if (suma < 10) {
        // Resultado bajo — ofrecer re-tirada
        estado.pvRoll = suma;
        if (resEl) { resEl.textContent = suma + ' (< 10)'; resEl.style.color = 'var(--danger)'; }
        btnPV.textContent = '🎲 Re-tirar (última vez)';
        btnPV.style.borderColor = 'var(--gold)';
        actualizarDerivados();
        btnPV.removeEventListener('click', onPrimeraTirada);
        btnPV.addEventListener('click', function onRetirada() {
          const suma2 = dado() + dado() + dado();
          estado.pvRoll = suma2;
          if (resEl) { resEl.textContent = suma2; resEl.style.color = 'var(--gold-glow)'; }
          btnPV.disabled = true;
          btnPV.textContent = 'Tirada realizada';
          actualizarDerivados();
          actualizarPendientes();
          btnPV.removeEventListener('click', onRetirada);
        }, { once: true });
      } else {
        // Resultado OK — bloquear
        estado.pvRoll = suma;
        if (resEl) { resEl.textContent = suma; resEl.style.color = 'var(--gold-glow)'; }
        btnPV.disabled = true;
        btnPV.textContent = 'Tirada realizada';
        actualizarDerivados();
        actualizarPendientes();
        btnPV.removeEventListener('click', onPrimeraTirada);
      }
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
  guardar();
  window.location.href = '/hoja';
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
    if (n < 3) items.push({ tipo:'warn', icon:'⭐', texto: `Habilidades de pueblo: <b>${n}/3</b> elegidas`, paso: 2 });

    // Arma no elegida
    if (estado.habilidadesPueblo.includes('Tipo de Arma a Elegir') && !estado.armaElegida) {
      items.push({ tipo:'warn', icon:'⚔', texto:'No elegiste el <b>tipo de arma</b> del pueblo', paso: 2 });
    }

    // ── 3. Características ──
    const ptsCarac   = puebloActual.puntos_carac;
    const gastCarac  = puntosCaracGastados(puebloActual);
    const sobrCarac  = ptsCarac - gastCarac;
    if (sobrCarac > 0) items.push({ tipo:'warn', icon:'💪', texto:`Características: <b>${sobrCarac} pts sin gastar</b>`, paso: 1 });

    // ── 4. Habilidades base ──
    const gastHab  = puntosHabGastados(estado.habilidadesPueblo);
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

    // ── idiomas sin elegir ──
    if ((estado.habilidades['Idioma'] || 0) > 0 || estado.habilidadesPueblo.includes('Idioma')) {
      const totalNivel = (estado.habilidadesPueblo.includes('Idioma') ? 5 : 0) + (estado.habilidades['Idioma'] || 0);
      const cantSlots  = Math.max(1, Math.floor(totalNivel / 3));
      const elegidos   = Object.values(estado.idiomasElegidos || {}).filter(Boolean);
      if (elegidos.length < cantSlots) {
        items.push({ tipo:'warn', icon:'🗣', texto:`Idioma: faltan elegir <b>${cantSlots - elegidos.length} idioma(s)</b>`, paso: 3 });
      }
    }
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
  }

  // ── Maestrías ──
  const armasConMaestria = obtenerArmasConMaestria();
  const tabMaestrias = document.getElementById('tab-maestrias');
  const whyMaestrias = document.getElementById('tab-maestrias-why');

  if (armasConMaestria.length > 0) {
    tabMaestrias.disabled = false;
    whyMaestrias.textContent = '';
    renderMaestrias(armasConMaestria);
  } else {
    tabMaestrias.disabled = true;
    whyMaestrias.textContent = 'necesitás un arma de pueblo nivel 7+';
  }

  // ── Rezo ──
  const tieneRezo = nivelHab('Rezo') >= 5;
  const tabRezo = document.getElementById('tab-rezo');
  const whyRezo = document.getElementById('tab-rezo-why');
  tabRezo.disabled = !tieneRezo;
  whyRezo.textContent = tieneRezo ? '' : 'necesitás Rezo nivel 5+';

  // Activar primer tab disponible
  const anyActive = document.querySelector('.mmr-tab.active:not([disabled])');
  if (!anyActive) {
    const first = document.querySelector('.mmr-tab:not([disabled])');
    first?.click();
  }
}

function obtenerArmasConMaestria() {
  const armas = [];
  const ARMAS_COMBAT = ['Arcos y Ballestas','Armas Arrojadizas','Armas de Asta',
    'Armas de Filo de una Mano','Armas Pesadas de una Mano','Armas Pesadas de dos Manos',
    'Combate sin Armas','Escudos'];

  // Arma elegida del pueblo
  if (estado.armaElegida) {
    const nivel = 5 + (estado.habilidades[estado.armaElegida] || 0);
    if (nivel >= 7) armas.push({ nombre: estado.armaElegida, nivel });
  }
  // Armas con puntos propios
  ARMAS_COMBAT.forEach(h => {
    const nivel = (estado.habilidades[h] || 0);
    if (nivel >= 7 && !armas.find(a => a.nombre === h)) armas.push({ nombre: h, nivel });
  });
  return armas;
}

// ── RENDER MAGIA ──────────────────────────────────────────────────────────────
function renderMagia() {
  const cont = document.getElementById('cont-magia');
  if (!cont) return;
  cont.innerHTML = '';

  // Detectar qué tipo tiene activo
  const tieneBlanca = nivelHab('Magia Blanca') > 0;
  const tieneNegra  = nivelHab('Magia Negra')  > 0;
  const tieneArcana = nivelHab('Magia Arcana') > 0;

  // Si no hay tipo elegido todavía, fijarlo
  if (!mmr.tipoMagia) {
    if (tieneBlanca)      mmr.tipoMagia = 'blanca';
    else if (tieneNegra)  mmr.tipoMagia = 'negra';
    else if (tieneArcana) mmr.tipoMagia = 'arcana';
  }

  // Selector de tipo (solo si tiene una)
  const selDiv = document.createElement('div');
  selDiv.className = 'tipo-magia-sel';
  [
    { key:'blanca', label:'Magia Blanca', tiene: tieneBlanca },
    { key:'negra',  label:'Magia Negra',  tiene: tieneNegra  },
    { key:'arcana', label:'Magia Arcana', tiene: tieneArcana },
  ].forEach(({ key, label, tiene }) => {
    const btn = document.createElement('button');
    btn.className = 'tipo-magia-btn' + (mmr.tipoMagia === key ? ' active' : '');
    btn.textContent = label;
    if (!tiene) { btn.disabled = true; btn.style.opacity = '.3'; }
    btn.addEventListener('click', () => {
      mmr.tipoMagia = key;
      mmr.hechizosElegidos = [];
      renderMagia();
    });
    selDiv.appendChild(btn);
  });
  cont.appendChild(selDiv);

  if (!mmr.tipoMagia) return;

  // Puntos de conocimiento
  const nivelMagia = nivelHab('Magia ' + capitalize(mmr.tipoMagia));
  const ptsTotal   = DATOS.tablaCon?.[nivelMagia] || 0;
  const ptsGast    = mmr.hechizosElegidos.reduce((acc, h) => {
    return acc + (DATOS.costoHechizo?.[mmr.tipoMagia]?.[h.nivel] || 0);
  }, 0);
  const ptsResto   = ptsTotal - ptsGast;

  const infoEl = document.getElementById('pts-conocimiento-info');
  if (infoEl) infoEl.innerHTML =
    `Puntos de Conocimiento (Magia ${capitalize(mmr.tipoMagia)} nv ${nivelMagia}): ` +
    `<span class="num ${ptsResto < 0 ? 'danger' : 'text-gold'}">${ptsGast}</span> / <span class="num">${ptsTotal}</span>` +
    (ptsResto > 0 ? ` <span style="color:var(--muted);font-size:.78rem">(${ptsResto} libres)</span>` : '');

  // Lista de hechizos por nivel (máx nv 5 al crear)
  const listaDatos = {
    blanca: DATOS.hechizosBlanca, negra: DATOS.hechizosNegra, arcana: DATOS.hechizosArcana
  }[mmr.tipoMagia] || [];

  const maxNivel = Math.floor(nivelMagia / 2) || 1; // nivel de hechizo accesible ≈ nv magia / 2, mín 1
  const nivelMax = Math.min(5, nivelMagia);  // máximo absoluto: 5 al crear

  for (let nv = 1; nv <= nivelMax; nv++) {
    const hechizosNivel = listaDatos.filter(h => h.nivel === nv);
    if (!hechizosNivel.length) continue;

    const costoPorNivel = DATOS.costoHechizo?.[mmr.tipoMagia]?.[nv] || nv;
    const header = document.createElement('div');
    header.className = 'hechizos-nivel-header';
    header.innerHTML = `Nivel ${nv} <span class="costo-nivel">${costoPorNivel} pts c/u</span>`;
    cont.appendChild(header);

    hechizosNivel.forEach(hechizo => {
      const elegido   = mmr.hechizosElegidos.some(h => h.nombre === hechizo.nombre && h.nivel === nv);
      const puedePagar= elegido || (ptsGast + costoPorNivel <= ptsTotal);

      const div = document.createElement('div');
      div.className = 'hechizo-item' + (elegido ? ' selected' : '') + (!puedePagar ? ' bloqueado' : '');
      div.innerHTML = `
        <span class="hechizo-nombre">${hechizo.nombre}</span>
        <span class="hechizo-em">EM: ${hechizo.em}</span>
        <span class="hechizo-dif" title="Dificultad">Dif: ${hechizo.dificultad ?? '-'}</span>
        <span class="hechizo-dis" title="Disimulo">Dis: ${hechizo.disimulo ?? '-'}</span>
        <span class="hechizo-costo-pts">${costoPorNivel} pts</span>`;
      div.addEventListener('click', () => {
        if (!puedePagar && !elegido) return;
        if (elegido) {
          mmr.hechizosElegidos = mmr.hechizosElegidos.filter(h => !(h.nombre === hechizo.nombre && h.nivel === nv));
        } else {
          mmr.hechizosElegidos.push({ nombre: hechizo.nombre, nivel: nv, em: hechizo.em, dificultad: hechizo.dificultad, disimulo: hechizo.disimulo, tipo: mmr.tipoMagia });
        }
        estado.hechizos = mmr.hechizosElegidos;
        renderMagia();
        actualizarPendientes();
      });
      cont.appendChild(div);
    });
  }
}

// ── RENDER MAESTRÍAS ─────────────────────────────────────────────────────────
function renderMaestrias(armasConMaestria) {
  const cont = document.getElementById('cont-maestrias');
  if (!cont) return;
  cont.innerHTML = '';

  armasConMaestria.forEach(({ nombre: arma, nivel }) => {
    const ptsTotales = DATOS.tablaMaestrias?.[nivel] || 0;
    const maxCant    = DATOS.maxMaestrias?.[nivel]   || 0;
    const elegidas   = mmr.maestriasElegidas[arma] || [];
    const ptsGast    = elegidas.reduce((a, m) => a + m.costo, 0);
    const ptsResto   = ptsTotales - ptsGast;

    // Header del arma
    const armaHeader = document.createElement('div');
    armaHeader.style.cssText = 'margin:12px 0 8px;';
    armaHeader.innerHTML = `
      <div class="hechizos-nivel-header">
        ${arma} — nivel ${nivel}
        <span class="costo-nivel">${elegidas.length}/${maxCant} maestrías · ${ptsGast}/${ptsTotales} pts</span>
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

    const tabs = document.createElement('div');
    tabs.style.cssText = 'display:flex;gap:6px;margin-bottom:8px;flex-wrap:wrap';
    tabs.innerHTML = `
      <span class="tipo-magia-btn active" style="cursor:default;font-size:.72rem">Todas</span>
      <span class="tipo-magia-btn" style="cursor:default;font-size:.72rem;color:#5aad6a;border-color:rgba(90,173,106,.3)">Ataque</span>
      <span class="tipo-magia-btn" style="cursor:default;font-size:.72rem;color:#7ec8e3;border-color:rgba(126,200,227,.3)">Defensa</span>`;
    cont.appendChild(tabs);

    maestriasDisp.forEach(maestria => {
      const elMaestria  = elegidas.find(m => m.nombre === maestria.nombre);
      const yaElegida   = !!elMaestria;
      const puedePagar  = yaElegida || (ptsGast + maestria.costo <= ptsTotales && elegidas.length < maxCant);

      const div = document.createElement('div');
      div.className = 'maestria-item' + (yaElegida ? ' selected' : '') + (!puedePagar ? ' bloqueado' : '');
      div.innerHTML = `
        <span class="maestria-tipo" style="color:${maestria.tipo==='ataque'?'#5aad6a':'#7ec8e3'}">${maestria.tipo}</span>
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
