// api.js — única función de acceso al backend
let _cache = null;

export async function cargarDatos() {
  if (_cache) return _cache;
  const res = await fetch('/api/datos');
  if (!res.ok) throw new Error('Error al cargar datos del juego');
  _cache = await res.json();
  return _cache;
}
