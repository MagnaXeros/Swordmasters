// guardados.js — personajes guardados en este navegador, y lectura de personajes desde un PDF o un JSON
import { estado, guardar, borrarGuardado } from './estado.js';

const CLAVE = 'sm_personajes';   // en localStorage: [{ id, fecha, datos }]

// ── LISTA DE PERSONAJES ───────────────────────────────────────────────────────
export function listaGuardados() {
  try { return JSON.parse(localStorage.getItem(CLAVE)) || []; }
  catch { return []; }
}

/** Guarda el personaje actual: actualiza el suyo si ya estaba en la lista. Devuelve false si el navegador no deja */
export function guardarEnLista() {
  const lista = listaGuardados();
  if (!estado.id) estado.id = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
  const datos = JSON.parse(JSON.stringify(estado));
  const nuevo = { id: estado.id, fecha: new Date().toISOString(), datos };
  try {
    localStorage.setItem(CLAVE, JSON.stringify([nuevo, ...lista.filter(p => p.id !== estado.id)]));
    return true;
  } catch { return false; }
}

export function borrarDeLista(id) {
  localStorage.setItem(CLAVE, JSON.stringify(listaGuardados().filter(p => p.id !== id)));
  if (estado.id === id) estado.id = null;
}

/** ¿El personaje en pantalla tiene algo que no está en la lista? */
export function haySinGuardar() {
  if (!estado.pueblo && !estado.nombre) return false;
  const suyo = listaGuardados().find(p => p.id === estado.id);
  return !suyo || JSON.stringify(suyo.datos) !== JSON.stringify(estado);
}

/** Reemplaza el personaje en pantalla (null = empezar uno nuevo) */
export function abrirPersonaje(datos) {
  if (datos) guardar(datos); else borrarGuardado();
  window.location.href = '/';   // el creador, que deriva a /subir si ya pasó del nivel 1
}

// ── CÓDIGO QUE VIAJA EN EL PDF ────────────────────────────────────────────────
// El personaje comprimido con gzip (que además detecta si el código llegó roto) y pasado a texto
export async function codificar(datos) {
  const gz = new Blob([JSON.stringify(datos)]).stream().pipeThrough(new CompressionStream('gzip'));
  const bytes = new Uint8Array(await new Response(gz).arrayBuffer());
  return `SMPJ[${btoa(String.fromCharCode(...bytes))}]SMPJ`;
}

async function decodificar(texto) {
  const codigo = texto.replace(/\s/g, '').match(/SMPJ\[([A-Za-z0-9+/=]+)\]SMPJ/)?.[1];
  if (!codigo) throw new Error('Este PDF no trae los datos del personaje. Tiene que ser una hoja generada desde la versión 2.3, guardada con "Guardar como PDF" (no escaneada).');
  const bytes = Uint8Array.from(atob(codigo), c => c.charCodeAt(0));
  const json  = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  return new Response(json).text();
}

async function textoDelPDF(archivo) {
  const pdfjs = await import('./pdfjs/pdf.min.js');   // pesa: se baja solo si hace falta
  pdfjs.GlobalWorkerOptions.workerSrc = new URL('./pdfjs/pdf.worker.min.js', import.meta.url).href;
  const pdf = await pdfjs.getDocument({ data: await archivo.arrayBuffer(), isEvalSupported: false }).promise;
  let texto = '';
  for (let n = 1; n <= pdf.numPages; n++) {
    const pagina = await (await pdf.getPage(n)).getTextContent();
    texto += pagina.items.map(i => i.str).join('');
  }
  return texto;
}

/** Lee un personaje de un PDF de la hoja o de un JSON exportado */
export async function leerArchivo(archivo, DATOS) {
  const esPDF = archivo.type === 'application/pdf' || /\.pdf$/i.test(archivo.name);
  let datos;
  try {
    datos = JSON.parse(esPDF ? await decodificar(await textoDelPDF(archivo)) : await archivo.text());
  } catch (e) {
    throw new Error(/^Este PDF/.test(e.message) ? e.message : 'No se pudo leer el archivo: está dañado o no es un personaje de Swordmasters.');
  }
  return revisar(datos, DATOS);
}

/** Se queda solo con los campos conocidos y del tipo esperado: el archivo puede venir de cualquier lado */
function revisar(datos, DATOS) {
  if (!datos || typeof datos !== 'object' || !Object.hasOwn(DATOS.pueblos, datos.pueblo)) {
    throw new Error('El archivo no es un personaje de Swordmasters.');
  }
  const limpiar = v => typeof v === 'string' ? v.replace(/[<>"&`]/g, '')
    : Array.isArray(v) ? v.map(limpiar)
    : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [limpiar(k), limpiar(x)])) : v;
  const tipo = v => Array.isArray(v) ? 'lista' : v === null ? 'null' : typeof v;
  const inicial = ESTADO_INICIAL, limpio = {};
  Object.keys(inicial).forEach(k => {
    const vale = datos[k] !== undefined
      && (inicial[k] === null ? ['null', 'number', 'string'].includes(tipo(datos[k])) : tipo(datos[k]) === tipo(inicial[k]));
    limpio[k] = vale ? limpiar(datos[k]) : inicial[k];
  });
  const tope = Math.max(...Object.keys(DATOS.niveles).map(Number));
  if (!Number.isInteger(limpio.nivel) || limpio.nivel < 1 || limpio.nivel > tope) limpio.nivel = 1;
  limpio.id = null;   // entra como personaje nuevo: no pisa ninguno de la lista
  return limpio;
}
const ESTADO_INICIAL = JSON.parse(JSON.stringify(estado));   // este módulo se carga antes de tocar el estado

// ── BARRA DEL CREADOR ─────────────────────────────────────────────────────────
/** sinGuardar: cómo saber si hay cambios que se perderían (en la subida de nivel son otros) */
export function iniciarGuardados(DATOS, sinGuardar = haySinGuardar) {
  const $ = id => document.getElementById(id);
  const aviso = (texto, error = false) => {
    $('guardados-aviso').textContent = texto;
    $('guardados-aviso').classList.toggle('error', error);
  };
  const seguir = () => !sinGuardar() || confirm('El personaje en pantalla tiene cambios sin guardar y se van a perder. ¿Seguimos?');

  const dibujar = () => {
    const lista = listaGuardados();
    $('btn-mis-personajes').textContent = `Mis personajes (${lista.length})`;
    const ul = $('lista-guardados');
    ul.replaceChildren(...lista.map(p => {
      const li = document.createElement('li');
      const info = document.createElement('span');
      const nombre = document.createElement('b');
      nombre.textContent = p.datos.nombre || 'Sin nombre';
      info.append(nombre, ` · ${p.datos.pueblo || 'sin pueblo'} · nivel ${p.datos.nivel || 1} · ${new Date(p.fecha).toLocaleDateString('es-UY')}${p.id === estado.id ? ' · en pantalla' : ''}`);
      li.append(info,
        boton('Abrir', () => { if (seguir()) abrirPersonaje(p.datos); }),
        boton('Borrar', () => {
          if (!confirm(`¿Borrar a ${p.datos.nombre || 'este personaje'}? No se puede deshacer.`)) return;
          borrarDeLista(p.id);
          dibujar();
        }));
      return li;
    }));
    if (!lista.length) ul.textContent = 'Todavía no hay ninguno. Se guardan con "Guardar" o al ver la hoja.';
  };
  const boton = (texto, accion) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'btn btn-outline btn-sm'; b.textContent = texto;
    b.addEventListener('click', accion);
    return b;
  };

  $('btn-guardar')?.addEventListener('click', () => {
    if (!estado.pueblo) { aviso('Primero elegí un pueblo.', true); return; }
    const bien = guardarEnLista();
    aviso(bien ? `${estado.nombre || 'Personaje'} guardado.` : 'El navegador no permitió guardar.', !bien);
    dibujar();
  });
  $('btn-mis-personajes').addEventListener('click', e => {
    const abierto = $('guardados-panel').toggleAttribute('hidden');
    e.currentTarget.setAttribute('aria-expanded', !abierto);
    dibujar();
  });
  $('btn-nuevo').addEventListener('click', () => { if (seguir()) abrirPersonaje(null); });
  $('btn-abrir-archivo').addEventListener('click', () => $('inp-archivo').click());
  $('inp-archivo').addEventListener('change', async e => {
    const archivo = e.target.files[0];
    e.target.value = '';   // permite volver a elegir el mismo
    if (!archivo) return;
    aviso('Leyendo…');
    try {
      const datos = await leerArchivo(archivo, DATOS);
      aviso('');
      if (seguir()) abrirPersonaje(datos);
    } catch (err) { aviso(err.message, true); }
  });
  dibujar();
}
