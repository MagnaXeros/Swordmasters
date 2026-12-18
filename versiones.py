"""Registro de versiones. La primera de la lista es la actual; se muestra en /versiones."""

PROXIMA = {
    "titulo": "Próxima versión",
    "cambios": [
        "Personajes veteranos.",
        "Niveles 6 en adelante, con las Habilidades Especiales de cada pueblo.",
    ],
}

VERSIONES = [
    {
        "version": "2.4.2", "fecha": "18/12/2026",
        "titulo": "Anexo más corto",
        "cambios": [
            "La experiencia (en qué se gastó cada subida de nivel) se ve en el navegador, pero ya no sale en el PDF.",
            "Otros datos ya no repite la religión ni la clase de mago, que están en la hoja.",
        ],
    },
    {
        "version": "2.4.1", "fecha": "18/12/2026",
        "titulo": "Especializaciones en la hoja",
        "cambios": [
            "La Especialización de cada arma aparece en la hoja, en el primer renglón debajo del arma (antes no se mostraba en ningún lado).",
            "El anexo tiene una sección Especializaciones con lo que hace cada una, según el manual de agosto de 2023.",
        ],
    },
    {
        "version": "2.4", "fecha": "15/12/2026",
        "titulo": "Subida de nivel (2 a 5)",
        "cambios": [
            "Con el nivel 1 completo se puede subir de nivel, de a uno o directo al que pida el director (para one-shots), con los Puntos de Experiencia y los topes del manual.",
            "La hoja muestra el nivel, y el anexo, en qué se gastó la experiencia. La última subida se puede deshacer.",
            "Las armas con la Especialización Talentoso ahora cuestan lo que dice el manual (Tabla 2).",
        ],
    },
    {
        "version": "2.3", "fecha": "15/12/2026",
        "titulo": "Guardar y volver a abrir personajes",
        "cambios": [
            "Mis personajes: los personajes quedan guardados en el navegador para seguirlos después.",
            "Abrir PDF o JSON: el PDF de la hoja lleva los datos adentro y se puede volver a cargar en el creador.",
        ],
    },
    {
        "version": "2.2.1", "fecha": "15/12/2026",
        "titulo": "Tiradas más claras",
        "cambios": [
            "Los botones dicen qué se tira (vida o dinero) y por qué algunos pueblos suman 1d6 a la vida.",
        ],
    },
    {
        "version": "2.2", "fecha": "15/12/2026",
        "titulo": "Religiones y dioses explicados",
        "cambios": [
            "La religión y el dios principal se eligen con botones; al pasar el mouse se ve quién es cada uno, qué piensan de la magia y qué bendiciones da.",
        ],
    },
    {
        "version": "2.1", "fecha": "15/12/2026",
        "titulo": "Hoja de personaje oficial",
        "cambios": [
            "La hoja usa las dos páginas del manual, con los datos en cada renglón y las dos figuras para elegir.",
            "Anexo con los textos de ventajas, maestrías, hechizos, bendiciones y canciones; se puede imprimir sin él.",
        ],
    },
    {
        "version": "2.0", "fecha": "15/12/2026",
        "titulo": "Adaptación al manual de agosto de 2023",
        "cambios": [
            "Textos completos de todos los hechizos de nivel 1 a 5, en el creador y en la hoja.",
            "Maestrías, bendiciones (separadas por dios), hechizos, ventajas, defectos y especializaciones corregidos según el manual.",
            "Valores Críticos, Puntos de Sangrado, Puntos de Rezo y defensa contra magia recalculados.",
            "Mínimos y máximos de características, Fe y Magia según el pueblo.",
            "Rezo, Magia y las armas dan la mitad de su nivel en las habilidades relacionadas.",
            "Nuevo: religión y dios principal, clases de mago, canciones, dinero y equipamiento inicial.",
            "Nuevo: ventaja Viajero, ventajas con distintos costos y Característica Legendaria.",
            "Al volver de la hoja al creador ya no se pierde el personaje.",
        ],
    },
    {
        "version": "1.0", "fecha": "11/09/2026",
        "titulo": "Primera versión",
        "cambios": [
            "Creación de personaje en 6 pasos y hoja imprimible.",
            "Dificultad y disimulo en los hechizos.",
        ],
    },
]
