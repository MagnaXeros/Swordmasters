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

  DATOS.caracteristicas.forEach(c => { estado.caracteristicas[c] = 2; });

  renderCaracteristicas();
  construirHabilidadesPueblo();
  actualizarDerivados();
  renderVentajas(); // costos pueden variar por pueblo

  estado.habilidadesPueblo = [];
  estado.armaElegida = '';
  estado.habilidades = {};
  estado.cultura = {};

  // Mostrar ficha completa del pueblo
  const infoCard = document.getElementById('info-pueblo-card');
  const infoCont = document.getElementById('info-pueblo-contenido');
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

    </div>`;

  infoCard.style.display = 'block';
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
}

// ── HABILIDADES GENERALES ────────────────────────────────────────────────────
function construirHabilidadesGenerales() {
  const tbody = document.querySelector('#tabla-habs tbody');
  tbody.innerHTML = '';

  Object.entries(DATOS.habilidades).forEach(([nombre, formula]) => {
    const esCultura = (DATOS.habilidadesCultura || []).includes(nombre);
    const tr = document.createElement('tr');
    tr.dataset.hab = nombre;
    tr.innerHTML = `
      <td class="pueblo-star" id="star_${safeid(nombre)}"></td>
      <td class="${esCultura ? 'hab-cultura-mark' : ''}">${nombre}${esCultura ? ' <span class="cultura-dot" title="Habilidad de Cultura">📚</span>' : ''}</td>
      <td><input type="text" class="espec-input" placeholder="—" data-hab="${nombre}"
          style="width:110px;padding:3px 6px;font-size:.82rem;" /></td>
      <td style="text-align:center">
        <span class="nivel-pueblo-base" id="base_${safeid(nombre)}" style="display:none;color:var(--gold);font-size:.78rem;margin-right:3px" title="Nivel base de pueblo">5+</span>
        <input type="number" min="0" max="8" value="0"
          class="pts-input" data-hab="${nombre}" style="width:46px;text-align:center" title="Nivel extra (puntos de hab)" />
      </td>
      <td style="text-align:center;font-size:.8rem;color:var(--muted)" class="costo-hab-cell" id="costo_${safeid(nombre)}">—</td>
      <td class="formula-cell">${formula}</td>
      <td class="chequeo-val" id="chq_${safeid(nombre)}">—</td>`;
    tbody.appendChild(tr);
  });

  tbody.addEventListener('input', e => {
    if (e.target.classList.contains('pts-input')) {
      const h = e.target.dataset.hab;
      estado.habilidades[h] = parseInt(e.target.value) || 0;
      actualizarChequeo(h);
      actualizarCostoHab(h);
      actualizarPtosHab();
    }
    if (e.target.classList.contains('espec-input')) {
      estado.especializaciones[e.target.dataset.hab] = e.target.value;
    }
  });

  // Añadir sección de Puntos de Cultura al final del paso 3
  construirSeccionCultura();
}

function construirSeccionCultura() {
  const cont = document.getElementById('cont-cultura');
  if (!cont) return;
  cont.innerHTML = '';

  const habsCultura = DATOS.habilidadesCultura || [];
  const tabla = document.createElement('table');
  tabla.className = 'tabla-cultura';
  tabla.innerHTML = `
    <thead><tr>
      <th>Habilidad de Conocimiento</th>
      <th style="width:90px;text-align:center">Nivel (pts hab)</th>
      <th style="width:90px;text-align:center">Extra (cultura)</th>
      <th style="width:80px;text-align:center">Total</th>
      <th style="width:120px">Chequeo</th>
    </tr></thead>
    <tbody id="tbody-cultura"></tbody>`;
  cont.appendChild(tabla);

  const tbody = tabla.querySelector('tbody');
  habsCultura.forEach(nombre => {
    const formula = DATOS.habilidades[nombre] || '—';
    const tr = document.createElement('tr');
    tr.dataset.hab = nombre;
    tr.innerHTML = `
      <td>${nombre}</td>
      <td style="text-align:center">
        <span class="nivel-hab-ref" id="href_${safeid(nombre)}">0</span>
      </td>
      <td style="text-align:center">
        <input type="number" min="0" max="11" value="0"
          class="cultura-input" data-hab="${nombre}" style="width:46px;text-align:center" />
      </td>
      <td style="text-align:center;font-weight:700;font-family:'Cinzel',serif" id="ctotal_${safeid(nombre)}">0</td>
      <td class="chequeo-val" id="cchq_${safeid(nombre)}">—</td>`;
    tbody.appendChild(tr);
  });

  tbody.addEventListener('input', e => {
    if (e.target.classList.contains('cultura-input')) {
      const h = e.target.dataset.hab;
      estado.cultura[h] = parseInt(e.target.value) || 0;
      actualizarTotalCultura(h);
      actualizarPtosCultura();
    }
  });
}

function actualizarTotalCultura(nombre) {
  const nivelHab     = (estado.habilidadesPueblo.includes(nombre) ? 5 : 0) + (estado.habilidades[nombre] || 0);
  const nivelCultura = estado.cultura[nombre] || 0;
  const total        = nivelHab + nivelCultura;
  const formula      = DATOS.habilidades[nombre] || '';
  const base         = calcularBase(formula, estado.caracteristicas);

  const elRef = document.getElementById('href_' + safeid(nombre));
  if (elRef) elRef.textContent = nivelHab || '0';

  const elTotal = document.getElementById('ctotal_' + safeid(nombre));
  if (elTotal) elTotal.textContent = total || '0';

  const elChq = document.getElementById('cchq_' + safeid(nombre));
  if (elChq) elChq.textContent = total > 0 ? base + total : '—';
}

function actualizarTodosLosNivelesCultura() {
  (DATOS.habilidadesCultura || []).forEach(h => actualizarTotalCultura(h));
}

function actualizarPtosCultura() {
  if (!puebloActual) return;
  const sabid = estado.caracteristicas['Sabiduría'] || 0;
  const disponibles = calcularPuntosCultura(sabid, puebloActual.cultura_especial);
  const gastados    = puntosCulturaGastados();
  const resto       = disponibles - gastados;
  const el = document.getElementById('pts-cultura-info');
  if (el) el.innerHTML = `Pts de Cultura: <span class="num ${resto < 0 ? 'danger' : 'text-gold'}">${gastados}</span> / <span class="num">${disponibles}</span> (Sab ${sabid})`;

  // Bloquear inputs si se excede
  document.querySelectorAll('.cultura-input').forEach(inp => {
    const h    = inp.dataset.hab;
    const val  = parseInt(inp.value) || 0;
    const pago = (TABLA_HAB[val] ?? 0);
    const otrosPagados = gastados - pago;
    inp.style.borderColor = (otrosPagados + pago > disponibles) ? 'var(--danger)' : '';
  });
}

function actualizarCostoHab(nombre) {
  const nivel  = estado.habilidades[nombre] || 0;
  const base   = estado.habilidadesPueblo.includes(nombre) ? 5 : 0;
  const total  = base + nivel;
  const costo  = Math.max(0, (TABLA_HAB[total] ?? 0) - (TABLA_HAB[base] ?? 0));
  const el     = document.getElementById('costo_' + safeid(nombre));
  if (el) el.textContent = costo > 0 ? costo + ' pts' : '—';
  // Actualizar chequeo también
  const chqEl = document.getElementById('chq_' + safeid(nombre));
  if (chqEl) {
    const formula = DATOS.habilidades[nombre];
    const baseStats = calcularBase(formula, estado.caracteristicas);
    chqEl.textContent = total > 0 ? baseStats + total : '—';
  }
}

function actualizarChequeo(nombre) {
  const formula  = DATOS.habilidades[nombre];
  const base     = calcularBase(formula, estado.caracteristicas);
  const baseNivel= estado.habilidadesPueblo.includes(nombre) ? 5 : 0;
  const extra    = estado.habilidades[nombre] || 0;
  const total    = baseNivel + extra;
  const el       = document.getElementById('chq_' + safeid(nombre));
  if (el) el.textContent = total > 0 ? base + total : '—';
}

function actualizarChequeos() { Object.keys(DATOS.habilidades).forEach(actualizarChequeo); }

function actualizarPtosHab() {
  if (!puebloActual) return;
  const total    = puebloActual.puntos_hab;
  const gastados = puntosHabGastados(estado.habilidadesPueblo);
  const resto    = total - gastados;
  const el = document.getElementById('pts-hab-info');
  if (el) el.innerHTML = `Pts de Habilidades: <span class="num ${resto < 0 ? 'danger' : ''}">${gastados}</span> / <span class="num">${total}</span>`;
}

function marcarEstrellasPueblo() {
  document.querySelectorAll('.pueblo-star').forEach(el => { el.textContent = ''; });
  document.querySelectorAll('.nivel-pueblo-base').forEach(el => { el.style.display = 'none'; });

  estado.habilidadesPueblo.forEach(nombre => {
    // Estrella en tabla general
    const starEl = document.getElementById('star_' + safeid(nombre));
    if (starEl) starEl.textContent = '⭐';
    // Mostrar indicador "5+" de base
    const baseEl = document.getElementById('base_' + safeid(nombre));
    if (baseEl) baseEl.style.display = 'inline';
    // Nivel mínimo del input = 0 extra (pero chequeo = 5 + extra)
    const inp = document.querySelector(`.pts-input[data-hab="${nombre}"]`);
    if (inp) {
      inp.title = 'Puntos extra sobre el nivel 5 base (gratis por pueblo)';
    }
  });

  // Actualizar costos y chequeos de todos
  Object.keys(DATOS.habilidades).forEach(h => {
    actualizarCostoHab(h);
    actualizarChequeo(h);
  });
  actualizarPtosHab();
  actualizarTodosLosNivelesCultura();
  actualizarPtosCultura();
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
  if (el.classList.contains('bloqueado') || el.classList.contains('incompatible')) return;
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
}

function tirarDefectoAzar() {
  if (vd.defectosElegidos.length >= 2) { alert('Ya elegiste el máximo de 2 defectos.'); return; }
  const tirada  = Math.ceil(Math.random() * 20);
  const defecto = DATOS.defectos.find(d => d.d20 === tirada);

  if (tirada === 20 || !defecto) {
    alert(`Tiraste ${tirada} — Resultado especial: elegís un defecto manualmente Y tirás de nuevo. El máximo de puntos sigue siendo 14.`);
    return;
  }
  if (vd.defectosElegidos.find(d => d.id === defecto.id)) {
    alert(`Tiraste ${tirada} (${defecto.nombre}), pero ya lo tenés. Tirando de nuevo…`);
    tirarDefectoAzar(); return;
  }

  const ok = confirm(`🎲 Tiraste ${tirada}: "${defecto.nombre}"\n\n${defecto.descripcion}\n\n¿Aceptar? (otorga +8 pts en lugar de +4)`);
  if (!ok) return;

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
  actualizarResumenPuntos();
}

// ── TOOLTIPS ──────────────────────────────────────────────────────────────────
let tooltipTimeout = null;
const tooltip = () => document.getElementById('vd-tooltip');

function adjuntarTooltip(el, htmlContent) {
  el.addEventListener('mouseenter', (e) => {
    clearTimeout(tooltipTimeout);
    const tt = tooltip(); if (!tt) return;
    tt.innerHTML = htmlContent;
    posicionarTooltip(e);
    tt.classList.add('visible');
  });
  el.addEventListener('mousemove', posicionarTooltip);
  el.addEventListener('mouseleave', () => {
    tooltipTimeout = setTimeout(() => tooltip()?.classList.remove('visible'), 80);
  });
}

function posicionarTooltip(e) {
  const tt = tooltip(); if (!tt || !tt.classList.contains('visible')) return;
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
  const costo     = costoVentajaParaPueblo(ventaja);
  const costoBase = ventaja.costo;
  const descuento = costo < costoBase;
  const noPuede   = ventajaNoPuede(ventaja);
  const requisitos = ventaja.requisitos || [];

  // Descuentos disponibles
  const descuentosPueblo = Object.entries(ventaja.costo_pueblo || {})
    .map(([p, c]) => `${p}: ${c} pts`)
    .join(', ');

  let html = `<div class="tt-nombre">${ventaja.nombre}`;
  if (descuento) html += ` <span style="color:var(--gold);font-size:.8rem">(${costo} pts para ${estado.pueblo})</span>`;
  html += `</div>`;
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
        html += `<div class="tt-req info"><span class="tt-req-icon">📖</span><span>${r.habilidad} ${r.valor}+</span></div>`;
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

  if (descuentosPueblo && !descuento) {
    html += `<div class="tt-descuento">💰 Precio reducido para: ${descuentosPueblo}</div>`;
  }
  if (noPuede) {
    html += `<div class="tt-nopuede">⛔ Tu pueblo no puede elegir esta ventaja</div>`;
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
function actualizarDerivados() {
  if (!puebloActual) return;
  const d = calcularDerivados(puebloActual);
  const pvTotal = estado.pvRoll
    ? `${d.pv} (${d.pvBase} + ${estado.pvRoll})`
    : `${d.pvBase} + tirada`;
  setDeriv('der-pv',        pvTotal);
  setDeriv('der-reaccion',  d.reaccion || '—');
  setDeriv('der-psangre',   d.psangre  || '—');
  setDeriv('der-esencia',   d.esencia);
  setDeriv('der-defmagia',  d.defMagia || '—');
  setDeriv('der-rezo',      d.ptosRezo || '—');
  setDeriv('der-pvmax',     d.pvMax    || '—');

  // Actualizar pts de cultura cuando cambia Sabiduría
  actualizarPtosCultura();
}

function setDeriv(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = val;
}

document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('btn-tirar-pv')?.addEventListener('click', () => {
    const dado = () => Math.ceil(Math.random() * 6);
    estado.pvRoll = dado() + dado() + dado();
    document.getElementById('pv-resultado').textContent = estado.pvRoll;
    actualizarDerivados();
  });
});

// ── NAVEGACIÓN ────────────────────────────────────────────────────────────────
function conectarEventos() {
  document.getElementById('sel-pueblo').addEventListener('change', onPuebloChange);
  document.getElementById('inp-nombre').addEventListener('input', e => { estado.nombre = e.target.value; });
  document.getElementById('inp-fe').addEventListener('change', e => {
    estado.fe = parseInt(e.target.value) || 3;
    actualizarDerivados();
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
  if (n === 3) { marcarEstrellasPueblo(); actualizarChequeos(); actualizarPtosHab(); actualizarTodosLosNivelesCultura(); actualizarPtosCultura(); }
  if (n === 4) { renderVentajas(); renderDefectos(); actualizarResumenPuntos(); }
}

function finalizarPersonaje() {
  if (!estado.nombre) { alert('Ingresá el nombre del personaje.'); return; }
  if (!estado.pueblo) { alert('Seleccioná un pueblo.'); return; }
  guardar();
  window.location.href = '/hoja';
}

// ── UTILS ─────────────────────────────────────────────────────────────────────
function safeid(str) { return str.replace(/[^a-zA-Z0-9]/g, '_'); }
