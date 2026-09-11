// hoja.js — renderiza la hoja de personaje desde sessionStorage
import { cargar, estado, exportarJSON, calcularBase, calcularDerivados } from './estado.js';
import { cargarDatos } from './api.js';

document.addEventListener('DOMContentLoaded', async () => {
  const ok = cargar();
  if (!ok) {
    document.getElementById('hoja-error').style.display = 'block';
    return;
  }

  const DATOS = await cargarDatos();
  const pueblo = DATOS.pueblos[estado.pueblo] || {};

  // ── IDENTIDAD ──
  set('p-nombre', estado.nombre || '—');
  set('p-pueblo', estado.pueblo || '—');
  set('p-fe',     estado.fe     || '—');
  set('p-fecha',  new Date().toLocaleDateString('es-UY'));
  set('p-id',     Math.random().toString(36).slice(2, 8).toUpperCase());

  // ── CARACTERÍSTICAS ──
  const CHARS = ['Fuerza','Agilidad','Percepción','Apariencia','Inteligencia','Sabiduría','Coraje'];
  CHARS.forEach(c => {
    const val = estado.caracteristicas[c] || 0;
    set('c_' + safeid(c), val);

    const tag  = document.getElementById('tag_' + safeid(c));
    if (!tag) return;
    const dest = (pueblo.destacadas  || []).includes(c);
    const pen  = (pueblo.penalizadas || []).includes(c);
    tag.textContent = dest ? '★ destacada' : pen ? '↓ penalizada' : '';
    tag.style.color = dest ? '#5aad6a' : pen ? '#d97c6a' : '';
  });

  // ── DERIVADOS ──
  const d = calcularDerivados(pueblo);
  set('d-pv',       d.pv       || '—');
  set('d-reaccion', d.reaccion || '—');
  set('d-psangre',  d.psangre  || '—');
  set('d-esencia',  d.esencia  || 0);
  set('d-defmagia', d.defMagia || 0);
  set('d-fe',       estado.fe  || '—');
  set('d-rezo',     d.ptosRezo || '—');

  // Valores críticos
  set('vc-cabeza',  d.vc.cabeza.vc1  + ' / ' + d.vc.cabeza.vc2);
  set('vc-pecho',   d.vc.pecho.vc1   + ' / ' + d.vc.pecho.vc2);
  set('vc-brazos',  d.vc.brazos.vc1  + ' / ' + d.vc.brazos.vc2);
  set('vc-piernas', d.vc.piernas.vc1 + ' / ' + d.vc.piernas.vc2);

  // ── HABILIDADES ──
  const tbody = document.querySelector('#tbl-habs tbody');
  const habsPuebloSet = new Set(estado.habilidadesPueblo);

  const todasConPts = Object.entries(DATOS.habilidades)
    .filter(([n]) => habsPuebloSet.has(n) || (estado.habilidades[n] || 0) > 0)
    .sort(([a], [b]) => {
      const pa = habsPuebloSet.has(a) ? 0 : 1;
      const pb = habsPuebloSet.has(b) ? 0 : 1;
      return pa - pb || a.localeCompare(b);
    });

  todasConPts.forEach(([nombre, formula]) => {
    const pts   = estado.habilidades[nombre] || 0;
    const base  = calcularBase(formula, estado.caracteristicas);
    const chq   = (pts > 0 || habsPuebloSet.has(nombre)) ? base + pts : '—';
    const espec = estado.especializaciones?.[nombre] || '—';
    const star  = habsPuebloSet.has(nombre) ? '⭐' : '';

    let nombreMostrado = nombre;
    if (nombre === 'Tipo de Arma a Elegir' && estado.armaElegida) {
      nombreMostrado = estado.armaElegida;
    }

    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td style="text-align:center">${star}</td>
      <td>${nombreMostrado}</td>
      <td style="font-style:italic;color:#999;font-size:11px">${espec}</td>
      <td style="text-align:center;font-weight:700">${pts}</td>
      <td style="font-style:italic;color:#999;font-size:10px">${formula}</td>
      <td style="text-align:center;font-weight:700;font-family:'Cinzel',serif">${chq}</td>`;
    tbody.appendChild(tr);
  });

  // ── VENTAJAS / DEFECTOS ──
  const ulV = document.getElementById('p-ventajas');
  const ulD = document.getElementById('p-defectos');

  (estado.ventajas || []).forEach(id => {
    const v = (DATOS.ventajas || []).find(x => x.id === id);
    if (v) { const li = document.createElement('li'); li.textContent = v.nombre; ulV.appendChild(li); }
  });
  (estado.defectos || []).forEach(id => {
    const def = (DATOS.defectos || []).find(x => x.id === id);
    if (def) { const li = document.createElement('li'); li.textContent = def.nombre; ulD.appendChild(li); }
  });

  // ── BOTONES ──
  document.getElementById('btn-volver')?.addEventListener('click',   () => history.back());
  document.getElementById('btn-imprimir')?.addEventListener('click', () => window.print());
  document.getElementById('btn-exportar')?.addEventListener('click', exportarJSON);
});

function set(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = val;
}

function safeid(str) {
  return str.replace(/[^a-zA-Z0-9]/g, '_');
}
