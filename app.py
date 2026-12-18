import os
from flask import Flask, render_template, jsonify
from datos_manual import (
    MAESTRIAS, CANCIONES, CANCIONES_POR_NIVEL, RELIGIONES, RELIGIONES_INFO, DIOSES_INFO, RELIGIONES_PUEBLO, BENDICIONES,
    HECHIZOS_BLANCA, HECHIZOS_NEGRA, HECHIZOS_ARCANA, CLASES_MAGO, ESPECIALIZACIONES_INFO,
)
from versiones import PROXIMA, VERSIONES

app = Flask(__name__)

# ── DATOS DEL JUEGO ────────────────────────────────────────────────────────────

CARACTERISTICAS = [
    "Fuerza", "Agilidad", "Percepción", "Apariencia",
    "Inteligencia", "Sabiduría", "Coraje"
]

TIPOS_ARMA = [
    "Arcos y Ballestas",
    "Armas Arrojadizas",
    "Armas de Asta",
    "Armas de Filo de una Mano",
    "Armas Pesadas de una Mano",
    "Armas Pesadas de dos Manos",
    "Combate sin Armas",
    "Escudos",
]

TIPOS_ARMA_SIN_PESADAS = [
    "Arcos y Ballestas",
    "Armas Arrojadizas",
    "Armas de Asta",
    "Armas de Filo de una Mano",
    "Combate sin Armas",
    "Escudos",
]

TIPOS_ARMA_SIN_ARCOS = [
    "Armas Arrojadizas",
    "Armas de Asta",
    "Armas de Filo de una Mano",
    "Armas Pesadas de una Mano",
    "Armas Pesadas de dos Manos",
    "Combate sin Armas",
    "Escudos",
]

HABILIDADES = {
    # Combate
    "Arcos y Ballestas":              "Agilidad / Percepción",
    "Armas Arrojadizas":              "Agilidad / Percepción",
    "Armas de Asta":                  "Agilidad",
    "Armas de Filo de una Mano":      "Agilidad",
    "Armas Pesadas de una Mano":      "Fuerza / Agilidad",
    "Armas Pesadas de dos Manos":     "Fuerza / Agilidad",
    "Combate sin Armas":              "Agilidad",
    "Escudos":                        "Agilidad",
    "Esquivar":                       "Agilidad",
    "Asesinar/Noquear":               "Agilidad / Fuerza",
    # Físicas
    "Atletismo":                      "Agilidad / Fuerza",
    "Discreción":                     "Agilidad",
    "Forzar Mecanismo":               "Agilidad",
    "Manualidades":                   "Agilidad",
    "Montar":                         "Agilidad",
    "Robar":                          "Agilidad",
    # Intelectuales
    "Cetrería":                       "Inteligencia",
    "Cocinar":                        "Inteligencia",
    "Comercio":                       "Inteligencia",
    "Conocimiento Marcial":           "Inteligencia / Sabiduría",
    "Emboscar":                       "Inteligencia / Percepción",
    "Herrería":                       "Inteligencia",
    "Idioma":                         "Inteligencia",
    "Idioma 2":                       "Inteligencia",
    "Idioma 3":                       "Inteligencia",
    "Juego":                          "Inteligencia",
    "Magia Arcana":                   "(Inteligencia + Sabiduría)/2",
    "Magia Blanca":                   "(Inteligencia + Sabiduría)/2",
    "Magia Negra":                    "(Inteligencia + Sabiduría)/2",
    "Navegar":                        "Inteligencia / Agilidad",
    "Psicología":                     "Inteligencia",
    "Refugios Seguros (calles)":      "Inteligencia",
    "Supervivencia":                  "Inteligencia / Percepción",
    "Trampas":                        "Inteligencia / Percepción",
    "Voz de Comando":                 "Inteligencia / Apariencia",
    # Sabiduría
    "Conocimiento sobre Animales":       "Sabiduría / Inteligencia",
    "Conocimiento Criaturas Fantásticas":"Sabiduría",
    "Conocimiento sobre Dragones":       "Sabiduría",
    "Conocimiento Religioso":            "Sabiduría",
    "Hierbas y Pociones":                "Sabiduría / Inteligencia",
    "Historias y Leyendas":              "Sabiduría / Apariencia",
    "Leer y Escribir":                   "Sabiduría",
    "Medicina":                          "Sabiduría / Inteligencia",
    "Rezo":                              "(Sabiduría + Coraje)/2",
    "Teoría de la Magia":                "Sabiduría",
    # Sociales
    "Elocuencia":  "Apariencia / Inteligencia",
    "Etiqueta":    "Apariencia",
    "Música":      "Apariencia",
    "Teatro":      "Apariencia",
    # Coraje
    "Grito de Guerra": "Coraje",
    "Intimidar":       "Coraje",
}

PUEBLOS = {
    "Antiriano": {
        "puntos_carac": 38,
        "puntos_hab":   32,
        "destacadas":   ["Agilidad", "Coraje"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Conocimiento Religioso",
            "Juego",
            "Navegar",
            "Refugios Seguros (calles)",
            "Rezo",
        ],
        "tipos_arma_disponibles": "todos",
        "especial": [],
    },
    "Athrian": {
        "puntos_carac": 38,
        "puntos_hab":   34,
        "destacadas":   ["Inteligencia", "Sabiduría"],
        "penalizadas":  ["Fuerza"],
        "cultura_especial": True,
        "habilidades_pueblo": [
            "Conocimiento Religioso",
            "Historias y Leyendas",
            "Idioma",
            "Leer y Escribir",
            "Medicina",
            "Rezo",
        ],
        "tipos_arma_disponibles": None,
        "fe_min": 3,
        "rezo_bonus": 1,
        "arma_alta_unica": True,   # un solo tipo de arma en nivel 8+
        "especial": [
            "Mayor cantidad de Puntos de Cultura según su valor de Sabiduría",
            "+1 Punto de Rezo",
            "Fe mínima: 3 (no pueden tener Fe 1 o 2)",
            "Pueden tener un solo tipo de arma en nivel 8 o mayor",
        ],
    },
    "Ceotano": {
        "puntos_carac": 39,
        "puntos_hab":   29,
        "destacadas":   ["Coraje", "Percepción"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Música",
            "Cetrería",
            "Conocimiento sobre Animales",
            "Historias y Leyendas",
            "Montar",
            "Rezo",
        ],
        "tipos_arma_disponibles": "todos",
        "especial": [],
    },
    "Gemilanés": {
        "puntos_carac": 39,
        "puntos_hab":   29,
        "destacadas":   ["Coraje", "Fuerza"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Música",
            "Conocimiento sobre Animales",
            "Grito de Guerra",
            "Historias y Leyendas",
            "Rezo",
            "Supervivencia",
        ],
        "tipos_arma_disponibles": "todos",
        "especial": [],
    },
    "Gragdaraz": {
        "puntos_carac": 40,
        "puntos_hab":   27,
        "destacadas":   ["Agilidad", "Percepción"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Atletismo",
            "Cetrería",
            "Rezo",
            "Supervivencia",
            "Historias y Leyendas",
        ],
        "tipos_arma_disponibles": "sin_pesadas",
        "especial": [
            "Tipo de Arma a Elegir: no puede ser Armas Pesadas de una o dos manos",
        ],
    },
    "Haerviliano": {
        "puntos_carac": 38,
        "puntos_hab":   32,
        "destacadas":   ["Coraje", "Sabiduría"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Arma nivel 4 + Escudos nivel 4",
            "Conocimiento Marcial",
            "Conocimiento Religioso",
            "Montar",
            "Rezo",
        ],
        "tipos_arma_disponibles": "todos",
        "especial": [
            "Opción alternativa: Tipo de Arma nivel 4 + Escudos nivel 4 (no combinable con la opción estándar)",
        ],
    },
    "Montañés": {
        "puntos_carac": 40,
        "puntos_hab":   26,
        "destacadas":   ["Coraje", "Fuerza"],
        "penalizadas":  ["Agilidad"],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Atletismo",
            "Grito de Guerra",
            "Herrería",
            "Rezo",
            "Supervivencia",
        ],
        "tipos_arma_disponibles": "sin_arcos",
        "fe_min": 2,
        "magia_max": 7,
        "carac_min": {"Fuerza": 5},
        "dado_pv_extra": True,     # +1d6 PV
        "especial": [
            "+1d6 Puntos de Vida adicionales durante la creación de personaje",
            "Fe mínima: 2 (no pueden tener Fe 1)",
            "No pueden tener Magia mayor de 7",
            "Deben comenzar con Fuerza 5 como mínimo",
            "Tipo de Arma a Elegir: no puede ser Arcos y Ballestas",
        ],
    },
    "Ninniel": {
        "puntos_carac": 38,
        "puntos_hab":   34,
        "destacadas":   ["Apariencia", "Inteligencia"],
        "penalizadas":  ["Fuerza"],
        "cultura_especial": True,
        "habilidades_pueblo": [
            "Comercio",
            "Elocuencia",
            "Juego",
            "Música",
            "Historias y Leyendas",
            "Idioma",
            "Navegar",
            "Rezo",
        ],
        "tipos_arma_disponibles": None,
        "especial": [
            "Mayor cantidad de Puntos de Cultura según su valor de Sabiduría",
        ],
    },
    "Snoteikano": {
        "puntos_carac": 39,
        "puntos_hab":   29,
        "destacadas":   ["Coraje", "Fuerza"],
        "penalizadas":  [],
        "cultura_especial": False,
        "habilidades_pueblo": [
            "Tipo de Arma a Elegir",
            "Arma nivel 4 + Escudos nivel 4",
            "Atletismo",
            "Grito de Guerra",
            "Herrería",
            "Navegar",
            "Rezo",
        ],
        "tipos_arma_disponibles": "todos",
        "fe_min": 2,
        "magia_max": 7,
        "carac_min": {"Coraje": 5},
        "dado_pv_extra": True,     # +1d6 PV
        "especial": [
            "+1d6 Puntos de Vida adicionales durante la creación de personaje",
            "Fe mínima: 2 (no pueden tener Fe 1)",
            "Deben comenzar con Coraje 5 como mínimo",
            "No pueden tener Magia mayor de 7",
            "Opción alternativa: Tipo de Arma nivel 4 + Escudos nivel 4",
        ],
    },
}

# ── VENTAJAS ──────────────────────────────────────────────────────────────────
# costo: puntos base. costo_pueblo: { pueblo: costo_reducido }
VENTAJAS = [
    {
        "id": "agilidad_felina", "nombre": "Agilidad Felina", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Agilidad", "valor": 6}
        ],
        "descripcion": "+1 a chequeos de Agilidad en acciones que requieran coordinación fluida (acrobacias, Discreción, equilibrio, saltos, bailar). Los 20 en esas tiradas no restan éxitos. No afecta combate ni Esquivar.",
    },
    {
        "id": "alma_ceotana", "nombre": "Alma Ceotana", "costo": 3,
        "costo_pueblo": {"Ceotano": 2},
        "requisitos": [],
        "descripcion": "+1 a tiradas de Música; los 20 no restan éxitos. Una vez por partida puede adquirir, durante una escena, una habilidad de conocimiento de Puntos de Cultura que no posea (excepto Leer y Escribir), con nivel = mitad del Nivel del personaje (mínimo 1). Una Especialización en Música adquirida luego cuenta como Habilidad Principal de su pueblo.",
    },
    {
        "id": "bajo_perfil", "nombre": "Bajo Perfil", "costo": 3,
        "costo_pueblo": {"Athrian": 2, "Ninniel": 2},
        "requisitos": [
            {"tipo": "incompatible_con", "ventaja_id": "gigante", "nombre": "Gigante"},
            {"tipo": "pueblo_no_puede", "pueblos": ["Montañés", "Snoteikano"]}
        ],
        "descripcion": "En combate tiene menor posibilidad de ser atacado mientras no realice acciones agresivas. La ventaja deja de aplicar en cuanto el personaje ataque. Si el enemigo conoce sus verdaderas habilidades, no se toma en cuenta.",
    },
    {
        "id": "bebedor_snoteikano", "nombre": "Bebedor Snoteikano", "costo": 2,
        "costo_pueblo": {"Montañés": 1, "Snoteikano": 1},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Fuerza", "valor": 4}
        ],
        "descripcion": "+1 a chequeos de Fuerza para resistir los efectos del alcohol. Los 20 en esas tiradas no restan éxitos.",
    },
    {
        "id": "bendecido_dioses", "nombre": "Bendecido por los Dioses", "costo": 4,
        "opciones": [{"costo": 4, "efecto": "Versión básica"}, {"costo": 5, "efecto": "Sin penalizador para bendiciones de otros dioses de su religión"}],
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Bendición extra al máximo posible; puede repetir tiradas de Rezo con 2 RE en lugar de 3. Puede comenzar con Fe 5 y Rezo 9 (gastando los Puntos de Habilidades). Con 5 pts: sin penalizadores para bendiciones fuera de su dios principal (dentro de su religión).",
    },
    {
        "id": "buena_memoria", "nombre": "Buena Memoria", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "+2 a tiradas de Leer y Escribir para aprender habilidades o hechizos. +1 a chequeos de Inteligencia para recordar datos específicos, nombres, fechas, etc.",
    },
    {
        "id": "buen_aprendiz", "nombre": "Buen Aprendiz", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "1 Punto de Experiencia extra en cada Nivel par, para habilidades o Especializaciones nuevas o para subir habilidades que ya posea (no para Características, Puntos de Vida ni Ventajas).",
    },
    {
        "id": "carac_legendaria", "nombre": "Característica Legendaria", "costo": 4,
        "opciones": [{"costo": 4, "efecto": "Fuerza", "carac": "Fuerza"}, {"costo": 4, "efecto": "Agilidad", "carac": "Agilidad"}, {"costo": 4, "efecto": "Percepción", "carac": "Percepción"}, {"costo": 4, "efecto": "Apariencia", "carac": "Apariencia"}, {"costo": 4, "efecto": "Sabiduría", "carac": "Sabiduría"}, {"costo": 4, "efecto": "Inteligencia", "carac": "Inteligencia"}, {"costo": 4, "efecto": "Coraje", "carac": "Coraje"}],
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min_elegida", "valor": 7, "nota": "en la Característica elegida"},
            {"tipo": "unica", "nota": "Solo puede elegirse una vez"}
        ],
        "descripcion": "Elegí una Característica (mínimo 7): puede comenzar en 10, gastando los puntos, y llegar a 11 desde el Nivel 12. Los 20 en sus chequeos no restan éxitos y con 1 RE un dado se convierte en éxito. Solo puede elegirse una vez.",
    },
    {
        "id": "coins_in_pocket", "nombre": "Coins in Pocket", "costo": 3,
        "opciones": [{"costo": 3, "efecto": "Duplica las monedas"}, {"costo": 4, "efecto": "Triplica las monedas"}, {"costo": 5, "efecto": "Cuadriplica las monedas"}],
        "costo_pueblo": {"Ninniel": 2},
        "requisitos": [],
        "descripcion": "Comienza el juego con más dinero: duplica, triplica o cuadriplica las monedas de plata iniciales según los puntos invertidos.",
    },
    {
        "id": "conciencia_entorno", "nombre": "Conciencia del Entorno", "costo": 2,
        "costo_pueblo": {"Gragdaraz": 1},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Percepción", "valor": 5}
        ],
        "descripcion": "+1 a chequeos de Percepción o Emboscar para evitar ser sorprendido; +1 a Conocimiento Marcial para valorar escenas hostiles. Con Percepción 6+: +3 a la primera Defensa cuerpo a cuerpo de cada escena, incluso si fue sorprendido.",
    },
    {
        "id": "contacto_nobleza", "nombre": "Contacto con la Nobleza", "costo": 5,
        "opciones": [{"costo": 5, "efecto": "Costo normal"}, {"costo": 4, "efecto": "Con una buena historia que lo explique"}],
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "incompatible_con", "ventaja_id": "pasado_calles", "nombre": "Pasado en las Calles"}
        ],
        "descripcion": "+1 a Elocuencia, Etiqueta, Intimidar y Psicología en ambientes nobles. Con 1 RE esos bonos pasan a +3 durante una escena. Penaliza -3 a Elocuencia ante personas de barrios carenciados que lo reconozcan. Con buena historia escrita, puede adquirirse con 1 punto menos.",
    },
    {
        "id": "corazon_dragon", "nombre": "Corazón de Dragón", "costo": 4,
        "costo_pueblo": {"Antiriano": 3, "Ceotano": 3, "Gemilanés": 3, "Haerviliano": 3},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Coraje", "valor": 6}
        ],
        "descripcion": "+1 a chequeos de Coraje; los 20 no restan éxitos. Puede repetir chequeos de Coraje gastando 2 RE en lugar de 3.",
    },
    {
        "id": "dedicado", "nombre": "Dedicado", "costo": 2,
        "costo_pueblo": {"Athrian": 1, "Haerviliano": 1},
        "requisitos": [],
        "descripcion": "Puede adquirir nuevas Especializaciones en habilidades a partir de Nivel 3 (en lugar de 4) y cuesta 1 PE menos. El resto de las reglas para adquirir Especializaciones se mantiene igual.",
    },
    {
        "id": "entrenamiento", "nombre": "Entrenamiento", "costo": 4,
        "opciones": [{"costo": 4, "efecto": "Un terreno"}, {"costo": 5, "efecto": "Dos terrenos"}],
        "costo_pueblo": {"Haerviliano": 3},
        "requisitos": [],
        "descripcion": "Elegí un terreno (bosques y pantanos, montaña, llanuras, costa y embarcaciones, ciudades y castillos, lugares cerrados, ejército). Al inicio de un combate allí: +1 Ataque o +1 Defensa durante la escena. Con Voz de Comando 5+ también lo obtienen hasta 2 aliados; con 8+, todos los aliados en 25 metros.",
    },
    {
        "id": "estudioso", "nombre": "Estudioso", "costo": 3,
        "costo_pueblo": {"Athrian": 2},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Sabiduría", "valor": 5},
            {"tipo": "habilidad_min", "habilidad": "Leer y Escribir", "valor": 3}
        ],
        "descripcion": "4 Puntos de Cultura extra, que también pueden usarse en Medicina. Con 1 RE adquiere durante una escena una habilidad de esa lista que no posea (nivel = mitad de su Sabiduría).",
    },
    {
        "id": "fast_healer", "nombre": "Fast Healer", "costo": 3,
        "costo_pueblo": {"Gemilanés": 2},
        "requisitos": [],
        "descripcion": "Al descansar 8 horas recupera 3 PV extra (1d20+3). Con 1 RE puede repetir tiradas de curación. Cuando es curado por cualquier fuente (hierba, poción, hechizo, bendición, Medicina o Resistencia de Guerrero/a), recupera 3 PV extra una vez por escena.",
    },
    {
        "id": "gigante", "nombre": "Gigante", "costo": 5,
        "costo_pueblo": {"Montañés": 4, "Snoteikano": 4},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Fuerza", "valor": 8},
            {"tipo": "pueblo_no_puede", "pueblos": ["Ninniel"]},
            {"tipo": "incompatible_con", "ventaja_id": "bajo_perfil", "nombre": "Bajo Perfil"},
            {"tipo": "incompatible_con", "ventaja_id": "hard_to_hit", "nombre": "Hard to Hit"}
        ],
        "descripcion": "+4 PV (puede superar el máximo por Fuerza), +1 a Intimidar, +1 a chequeos de Fuerza, +1 al daño con Combate sin Armas. Penaliza -2 a Discreción, Esquivar y algunas tiradas de Agilidad (Montar, Atletismo acrobático). No penaliza tiradas de Ataque o Defensa.",
    },
    {
        "id": "gran_motricidad", "nombre": "Gran Motricidad", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Agilidad", "valor": 5}
        ],
        "descripcion": "+1 a tiradas de Forzar Mecanismo, Manualidades y Robar. Los 20 en esas tiradas no restan éxitos.",
    },
    {
        "id": "hard_to_hit", "nombre": "Hard to Hit", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Agilidad", "valor": 6},
            {"tipo": "incompatible_con", "ventaja_id": "gigante", "nombre": "Gigante"}
        ],
        "descripcion": "Una vez por día repite sin costo una Defensa con Esquivar (mejor resultado). Si resulta en Pifia, 1 RE para repetirla. Con Agilidad 8: en Posición Defensiva, -3 a los próximos 2 ataques a distancia hacia él durante la próxima ronda (no se suma al de escudos).",
    },
    {
        "id": "hard_to_kill", "nombre": "Hard to Kill", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Puede repetir tiradas en la Tabla de Heridas gastando 1 RE en lugar de 2. Puede anular una tirada de Heridas con 2 RE (antes de ver el resultado). Si llega a 0 PV con daño restante, ese daño no se resta a los Puntos de Sangrado; comenzará a perderlos desde su máximo.",
    },
    {
        "id": "maestro_armas", "nombre": "Maestro/a de Armas", "costo": 4,
        "opciones": [{"costo": 4, "efecto": "Elegir la maestría del día cuesta 1 RE"}, {"costo": 5, "efecto": "Elegir la maestría del día no cuesta RE"}],
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "3 puntos extra de Habilidades para armas o Escudos (no Combate sin Armas). Puede comenzar con un tipo de arma en nivel 9. Al comienzo de cada día elige una maestría que no posea para usar con su arma principal.",
    },
    {
        "id": "magia_sangre", "nombre": "Magia en la Sangre", "costo": 4,
        "opciones": [{"costo": 4, "efecto": "+2 Esencia Mágica"}, {"costo": 5, "efecto": "+4 Esencia Mágica"}],
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "+2 o +4 de Esencia Mágica según el costo, y +2 Puntos de Conocimiento. Repite tiradas de Magia con 2 RE en lugar de 3. Puede comenzar con Fe 1 y Magia nivel 9.",
    },
    {
        "id": "mentor", "nombre": "Mentor", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "El personaje conoce a una persona de mayor experiencia (maestro de armas, hechicera, sacerdote) que lo instruyó en alguna habilidad especial y a la que puede recurrir en momentos clave. El DJ decide cuándo y cómo puede contactarlo.",
    },
    {
        "id": "pasado_calles", "nombre": "Pasado en las Calles", "costo": 5,
        "opciones": [{"costo": 5, "efecto": "Costo normal"}, {"costo": 4, "efecto": "Con una buena historia que lo explique"}],
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "habilidad_min", "habilidad": "Refugios Seguros (calles)", "valor": 3},
            {"tipo": "incompatible_con", "ventaja_id": "contacto_nobleza", "nombre": "Contacto con la Nobleza"}
        ],
        "descripcion": "+1 a Elocuencia, Refugios Seguros, Robar, Intimidar y Etiqueta en el bajo mundo (cualquier ciudad). Con 1 RE esos bonos pasan a +3 durante una escena. Penaliza -3 a Elocuencia y Etiqueta ante personas que conozcan su pasado fuera del ambiente. Con buena historia escrita, puede adquirirse con 1 punto menos.",
    },
    {
        "id": "perseverante", "nombre": "Perseverante", "costo": 3,
        "costo_pueblo": {"Antiriano": 2},
        "requisitos": [],
        "descripcion": "Al comienzo de una escena puede hacer objetivo a un enemigo y obtiene 1 RE extra para usar contra ese objetivo en esa escena (se pierde si no se usa). Puede usarse una vez por escena y hasta tres veces por día.",
    },
    {
        "id": "reflejos_combate", "nombre": "Reflejos de Combate", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Agilidad", "valor": 5},
            {"tipo": "carac_min", "carac": "Inteligencia", "valor": 5}
        ],
        "descripcion": "+1 Reacción. En combate puede realizar algunos chequeos de Percepción sin gastar acción. Con Inteligencia 6+: +3 al primer Ataque de cada escena.",
    },
    {
        "id": "resistencia_guerrero", "nombre": "Resistencia de Guerrero/a", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "+1 al Valor Crítico 1 y +2 al VC2 en todas las localizaciones. Una vez por escena y hasta 2 por día puede gastar una acción de combate y 1 RE para curarse 1d6+5 PV.",
    },
    {
        "id": "resistente", "nombre": "Resistente", "costo": 3,
        "costo_pueblo": {"Gemilanés": 2, "Gragdaraz": 2, "Montañés": 2, "Snoteikano": 2},
        "requisitos": [],
        "descripcion": "+1 a Chequeos de Fuerza para resistir clima, gases tóxicos, cansancio, venenos y aguantar la respiración. Los 20 en esos chequeos no restan éxitos. Con 1 RE puede anular modificadores negativos por Heridas Críticas durante una escena (no afecta modificadores permanentes).",
    },
    {
        "id": "sentido_agudizado", "nombre": "Sentido Agudizado", "costo": 2,
        "costo_pueblo": {"Gragdaraz": 1},
        "descripcion": "Elige Ver o Escuchar. +1 en chequeos de Percepción con ese sentido. Los 20 en esas tiradas no restan éxitos. (Gragdaraz tienen 1 pt de descuento si eligen Ver.)",
        "requisitos": [
            {"tipo": "carac_min", "carac": "Percepción", "valor": 5}
        ],
    },
    {
        "id": "sex_appeal", "nombre": "Sex Appeal", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Apariencia", "valor": 5}
        ],
        "descripcion": "+2 a tiradas de Elocuencia al intentar seducir. +1 a Elocuencia para Convencer a personas atraídas. Los 20 en esas tiradas no restan éxitos.",
    },
    {
        "id": "sexto_sentido", "nombre": "Sexto Sentido", "costo": 3,
        "costo_pueblo": {"Gragdaraz": 2, "Ceotano": 2, "Gemilanés": 2},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Percepción", "valor": 5}
        ],
        "descripcion": "En oscuridad el modificador para atacar disminuye en 1. Con Percepción 7+: en poca luz no hay penalizadores al Ataque; en oscuridad total los modificadores negativos disminuyen en 3.",
    },
    {
        "id": "suerte_pookah", "nombre": "Suerte de Pookah", "costo": 3,
        "costo_pueblo": {"Ninniel": 2, "Ceotano": 2},
        "requisitos": [
            {"tipo": "incompatible_defecto", "defecto_id": "no_pookahs", "nombre": "Defecto: No Pookahs around"}
        ],
        "descripcion": "Puede repetir cualquier tirada gastando 2 RE en lugar de 3. En esa tirada repetida obtiene un modificador positivo de +2.",
    },
    {
        "id": "sword_with_name", "nombre": "Sword With a Name", "costo": 5,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "El personaje posee un objeto de gran valor o poder: espada encantada, caballo de guerra entrenado, lobo, objeto mágico/religioso, pergamino con hechizo hasta Nivel 5, armadura de calidad excepcional, etc. El DJ decide los detalles y equilibra el objeto con la aventura.",
    },
    {
        "id": "talentoso", "nombre": "Talentoso/a", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "4 Puntos de Habilidades extra para habilidades que no usen Sabiduría (ni Magia, Rezo, ni de conocimiento) ni sean de combate. Una vez por escena puede gastar 1 RE para obtener +3 en una tirada de habilidad sin puntos asignados (no combate, no Sabiduría).",
    },
    {
        "id": "tenaz", "nombre": "Tenaz", "costo": 2,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Si el personaje falla una tirada de Habilidad o chequeo de Característica y lo intenta nuevamente en la misma escena, obtiene +3 a la nueva tirada. No afecta tiradas de Ataque, Defensa, Magia ni Rezo. No aplica si la tirada se repite con RE.",
    },
    {
        "id": "viajero", "nombre": "Viajero", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Una de las 3 Habilidades Principales puede ser la de otro pueblo, en nivel 5 y con Especialización. No puede usarse para tener dos habilidades con armas.",
    },
    {
        "id": "vida_salvaje", "nombre": "Vida en lo Salvaje", "costo": 3,
        "opciones": [{"costo": 3, "efecto": "Un terreno"}, {"costo": 4, "efecto": "Dos terrenos"}],
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Elegí un terreno favorito (bosque, montaña, costa o llanura): +1 a Supervivencia, Conocimiento sobre Animales, Hierbas y Pociones, Cetrería, Discreción y Montar allí. Con 1 RE obtiene esos bonos en otro terreno salvaje por una escena. -1 a tiradas sociales en lugares concurridos.",
    },
]

# ── DEFECTOS ──────────────────────────────────────────────────────────────────
# La tabla es d20; el jugador puede elegirlos o tirarlos al azar
DEFECTOS = [
    {"id": "sentido_afectado",    "d20": 1,  "nombre": "Sentido afectado",
     "descripcion": "Vista u Oído, a elección: -2 a chequeos de Percepción con ese sentido."},
    {"id": "cicatriz_rostro",     "d20": 2,  "nombre": "Cicatriz en rostro",
     "descripcion": "-1 a algunas tiradas sociales, a discreción del DJ (por ejemplo, Elocuencia con quien la cicatriz intimide, o Etiqueta donde resalte demasiado)."},
    {"id": "herida",              "d20": 3,  "nombre": "Herida",
     "descripcion": "Vieja herida que a veces duele: -1 a toda habilidad física (Agilidad o Fuerza), incluidos Ataque y Defensa. En cada escena se puede tirar 1d6: con 1 o 2 está con dolor."},
    {"id": "panico_escenico",     "d20": 4,  "nombre": "Pánico escénico",
     "descripcion": "-1 a Elocuencia, Teatro, Música y Voz de Comando con 15 personas o más; -3 si la mayoría le está prestando atención."},
    {"id": "problemas_sueno",     "d20": 5,  "nombre": "Problemas de sueño",
     "descripcion": "Tras un descanso completo recupera 1d20-3 Puntos de Vida."},
    {"id": "racismo",             "d20": 6,  "nombre": "Racismo",
     "descripcion": "Hacia un pueblo al azar (no el propio). En algunas situaciones debe superar chequeos de Coraje para no enfrentarse con personas de ese pueblo."},
    {"id": "paranoia",            "d20": 7,  "nombre": "Paranoia",
     "descripcion": "Siente que lo persiguen o que conspiran contra él. Puede hacer chequeos de Coraje para controlar esos pensamientos."},
    {"id": "terror_cautiverio",   "d20": 8,  "nombre": "Terror al cautiverio",
     "descripcion": "Intentará huir de toda situación en la que pueda terminar capturado, o caerá combatiendo antes de rendirse."},
    {"id": "debilidad_opuesto",   "d20": 9,  "nombre": "Debilidad por el sexo opuesto",
     "descripcion": "O por el mismo sexo. Ante alguien atractivo no puede evitar acercarse y seducir, aunque le traiga problemas. Puede evitarlo con chequeos de Coraje."},
    {"id": "fobia_iglesia",       "d20": 10, "nombre": "Fobia a la iglesia / brujería",
     "descripcion": "Con Fe 1-2, fobia a la Iglesia del Dios Único; con Fe 4-5, a la brujería (chequeo de Coraje de 2 éxitos al ser objetivo de un hechizo); con Fe 3, al azar."},
    {"id": "adiccion",            "d20": 11, "nombre": "Adicción",
     "descripcion": "Adicto a una hierba de Nivel de Adicción 1 o 2, a elección, o al alcohol (Nivel 1)."},
    {"id": "fobia",               "d20": 12, "nombre": "Fobia",
     "descripcion": "El jugador elige una fobia (insecto, animal, criatura fantástica, alturas, fuego, tormentas, agua, etc.). Al contacto con ella: chequeo de Coraje o queda paralizado por el terror."},
    {"id": "mala_fama",           "d20": 13, "nombre": "Mala Fama",
     "descripcion": "Al visitar un lugar nuevo tira 1d6: con 1 a 3 el rumor llegó y obtiene -2 a Elocuencia, Comercio y Etiqueta allí. Un chequeo de Apariencia de 3 éxitos lo anula por una escena."},
    {"id": "rabia_asesina",       "d20": 14, "nombre": "Rabia asesina",
     "descripcion": "Muy bajo umbral para la ira. En combate le cuesta detenerse antes de que todo enemigo esté muerto o muy herido; puede hacer chequeos de Coraje para evitarlo."},
    {"id": "rasgo_caracteristico","d20": 15, "nombre": "Rasgo característico",
     "descripcion": "Algo en su apariencia lo hace muy llamativo y fácil de reconocer (cicatriz particular, tamaño, color de piel u ojos). Difícil de pasar desapercibido."},
    {"id": "enemigo",             "d20": 16, "nombre": "Enemigo",
     "descripcion": "Alguien del pasado lo busca para cobrar una cuenta con sangre y dolor. El DJ decide quién es y cuándo aparece."},
    {"id": "maldito",             "d20": 17, "nombre": "Maldito/a",
     "descripcion": "Un practicante de Magia Negra lo maldijo con Maldecir en una habilidad de nivel 4 o mayor que decide el DJ. Puede anularse matando a quien la originó."},
    {"id": "no_pookahs",          "d20": 18, "nombre": "No Pookahs around",
     "descripcion": "Cuando quiera usar RE para modificar una tirada, tira 1d6: con 1 a 3 gasta 1 RE extra (una vez por sesión). No afecta Tabla de Heridas, Especializaciones, Maestrías ni Ventajas. No puede tener Suerte de Pookah."},
    {"id": "ingenuo",             "d20": 19, "nombre": "Ingenuo/a",
     "descripcion": "-2 a tiradas de Psicología o Inteligencia para detectar engaños. Las personas que intenten convencerlo obtienen +2 a Elocuencia (salvo que el tema contradiga sus creencias)."},
]

# ── SISTEMA DE PUNTOS DE VENTAJAS ─────────────────────────────────────────────
SISTEMA_VENTAJAS = {
    "puntos_base": 2,
    "puntos_por_defecto_elegido": 4,
    "puntos_por_defecto_azar": 8,
    "max_defectos": 2,
    "resumen": {
        "sin_defecto":          2,
        "un_defecto_elegido":   6,
        "un_defecto_azar":      10,
        "dos_defectos_elegidos":10,
        "elegido_y_azar":       14,
    }
}



# ── ESPECIALIZACIONES ─────────────────────────────────────────────────────────
ARMA_ESPEC = ["Agresivo", "Arma en especial", "Berseker", "Dedicado", "Defensivo",
              "Instinto", "Paciente", "Talentoso", "Veterano"]

ESPECIALIZACIONES = {
    # Armas (solo disponibles como habilidad principal de pueblo)
    "Arcos y Ballestas":          ARMA_ESPEC,
    "Armas Arrojadizas":          ARMA_ESPEC,
    "Armas de Asta":              ARMA_ESPEC,
    "Armas de Filo de una Mano":  ARMA_ESPEC,
    "Armas Pesadas de una Mano":  ARMA_ESPEC,
    "Armas Pesadas de dos Manos": ARMA_ESPEC,
    "Combate sin Armas":          ARMA_ESPEC,
    "Escudos":                    ARMA_ESPEC,
    # Habilidades generales con especializaciones (elegibles como pueblo)
    "Atletismo":         ["Acrobacias", "Combate", "Correr", "Malabarismo", "Nadar", "Trepar"],
    "Cetrería":          ["Animal en especial"],
    "Conocimiento sobre Animales": ["Conocimiento", "Empatía Animal",
                         "Manejo Animal - Agresividad", "Manejo Animal - Guardián",
                         "Manejo Animal - Inteligencia"],
    "Conocimiento Religioso":  ["Creyente", "Estudioso", "Historia"],
    "Elocuencia":        ["Cautivador", "Manipulación", "Psicología", "Seducción"],
    "Grito de Guerra":   ["Intimidante", "Valor Interno", "Voz de Valor"],
    "Herrería":          ["Armaduras", "Armas", "Calidad", "Velocidad"],
    "Comercio":          ["Grandes Negocios", "Producto en especial", "Regateo"],
    "Conocimiento Marcial": ["Conocimiento", "Estilo de Combate", "Rapidez Mental"],
    "Idioma":            ["Facilidad", "Segunda Lengua"],
    "Juego":             ["Desconfiado", "Ingenio", "Trampa"],
    "Historias y Leyendas": ["Batallas", "Detalles", "Narrar", "Reino", "Religión", "Tema"],
    "Leer y Escribir":   ["Búsqueda profunda", "Estilo", "Lector Rápido", "Memorizar"],
    "Manualidades":      ["Manualidad en especial"],
    "Medicina":          ["Estudioso", "Medicina", "Primeros Auxilios", "Toque Curador"],
    "Montar":            ["Acrobacias", "Combate", "Conducir", "Velocidad", "Vínculo Animal"],
    "Música":            ["Bardo de Guerra", "Inspirador/a", "Talentoso/a"],
    "Navegar":           ["Adversidad", "Cartografía", "Combate Naval", "Instinto", "Marino"],
    "Refugios Seguros (calles)": ["Contacto", "Instinto", "Local"],
    "Rezo":              ["Artesano/a Bendito/a", "Bendecir", "Dedicado", "Exorcista",
                          "Protección contra la Oscuridad", "Sed de Combate"],
    "Supervivencia":     ["Bosque y Selva", "Costa", "Llanura", "Montaña", "Rastrear", "Trampas", "Ubicación"],
}

# ── IDIOMAS ────────────────────────────────────────────────────────────────────
TODOS_IDIOMAS = [
    "Continental", "Esthirion", "Athriano", "Ceotano",
    "Gemilanés", "Gragdurian", "Gelfaen", "Nilderiano", "Snotiano",
]

IDIOMAS_PUEBLO = {
    "Antiriano":  { "nativos": ["Continental"],          "conocidos": ["Esthirion"] },
    "Athrian":    { "nativos": ["Continental"],          "conocidos": ["Esthirion", "Athriano"] },
    "Ceotano":    { "nativos": ["Ceotano"],              "conocidos": ["Continental"] },
    "Gemilanés":  { "nativos": ["Gemilanés"],            "conocidos": ["Continental"] },
    "Gragdaraz":  { "nativos": ["Gragdurian"],           "conocidos": ["Gelfaen", "Continental"] },
    "Haerviliano":{ "nativos": ["Continental"],          "conocidos": ["Esthirion"] },
    "Montañés":   { "nativos": ["Gelfaen"],              "conocidos": ["Continental"] },
    "Ninniel":    { "nativos": ["Nilderiano"],           "conocidos": ["Continental"] },
    "Snoteikano": { "nativos": ["Snotiano"],             "conocidos": ["Continental"] },
}

# ── PUNTOS DE CULTURA ─────────────────────────────────────────────────────────
TABLA_CULTURA_NORMAL = {
    2: 0, 3: 0, 4: 2, 5: 4, 6: 6, 7: 9, 8: 12, 9: 16, 10: 22, 11: 30
}
TABLA_CULTURA_ESPECIAL = {
    2: 0, 3: 0, 4: 3, 5: 5, 6: 9, 7: 12, 8: 15, 9: 20, 10: 29, 11: 34
}
HABILIDADES_CULTURA = [
    "Conocimiento sobre Animales",
    "Conocimiento Criaturas Fantásticas",
    "Conocimiento Religioso",
    "Conocimiento sobre Dragones",
    "Hierbas y Pociones",
    "Historias y Leyendas",
    "Idioma",
    "Idioma 2",
    "Idioma 3",
    "Leer y Escribir",
    "Teoría de la Magia",
]
TABLA_HABILIDADES = {
    0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 9, 9: 12, 10: 16, 11: 22
}


# ── HECHIZOS ──────────────────────────────────────────────────────────────────
# Puntos de Conocimiento por nivel de Magia
TABLA_CONOCIMIENTO = {1:2, 2:3, 3:6, 4:9, 5:12, 6:15, 7:20, 8:24, 9:30}

# Costo en Puntos de Conocimiento por nivel de hechizo
COSTO_HECHIZO = {
    "blanca":  {1:2, 2:3, 3:6, 4:9, 5:18},
    "negra":   {1:2, 2:3, 3:6, 4:9, 5:18},
    "arcana":  {1:2, 2:3, 3:4, 4:8, 5:18},
}

# ── MAESTRÍAS ─────────────────────────────────────────────────────────────────
# Puntos de Maestría disponibles por nivel de arma
TABLA_MAESTRIAS = {7:4, 8:7, 9:10, 10:14, 11:22}
# Máximo de maestrías distintas por nivel
MAX_MAESTRIAS   = {7:2, 8:3, 9:5, 10:6, 11:7}

# Bendiciones por nivel de Rezo
BENDICIONES_POR_NIVEL = {5:1, 6:1, 7:2, 8:3, 9:4, 10:5, 11:6}

# ── EQUIPAMIENTO INICIAL ──────────────────────────────────────────────────────
_BASE = "Gorro, protector de brazos y piernas de cuero, peto de cuero o gambesón, bota para agua. "
EQUIPAMIENTO = [
    _BASE + "10 m de cuerda, ganzúas, dos antorchas, equipamiento de cocina y marmita, pipa y tabaco, dados. Un cuchillo, garrote o bastón.",
    _BASE + "Cuatro velas, equipamiento de cocina y marmita, bota de vino, papiros, pluma y tinta. Un cuchillo, honda o bastón.",
    _BASE + "10 m de cuerda, dos antorchas, pinta de madera, artículos para pescar, arco corto con flechas de mala calidad (-2 daño). Un cuchillo o bastón.",
    _BASE + "Una prenda de buena calidad, libro vacío, pluma y tinta, cuatro velas, dados o cartas. Una daga.",
]

# Las mismas opciones, separadas como en la página 2 de la hoja de personaje
_ARMADURA = ["Gorro de cuero", "Protector de brazos de cuero", "Protector de piernas de cuero", "Peto de cuero o gambesón"]
EQUIPAMIENTO_HOJA = [
    {"armadura": _ARMADURA, "armas": ["Cuchillo, garrote o bastón"],
     "mochila": ["Bota para agua", "10 m de cuerda", "Ganzúas", "Dos antorchas", "Equipo de cocina y marmita", "Pipa y tabaco", "Dados"]},
    {"armadura": _ARMADURA, "armas": ["Cuchillo, honda o bastón"],
     "mochila": ["Bota para agua", "Cuatro velas", "Equipo de cocina y marmita", "Bota de vino", "Papiros", "Pluma y tinta"]},
    {"armadura": _ARMADURA, "armas": ["Cuchillo o bastón", "Arco corto, flechas malas (-2 daño)"],
     "mochila": ["Bota para agua", "10 m de cuerda", "Dos antorchas", "Pinta de madera", "Artículos para pescar"]},
    {"armadura": _ARMADURA, "armas": ["Daga"],
     "mochila": ["Bota para agua", "Prenda de buena calidad", "Libro vacío", "Pluma y tinta", "Cuatro velas", "Dados o cartas"]},
]

# Capítulo 14: qué da cada nivel. carac = puntos de Características que se pueden comprar
NIVELES = {
    2: {"px": 3, "carac": 2, "maestrias": 0},
    3: {"px": 3, "carac": 0, "maestrias": 1},
    4: {"px": 3, "carac": 2, "maestrias": 0},
    5: {"px": 6, "carac": 3, "maestrias": 0},
}

# ── RUTAS ─────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('crear.html', version=VERSIONES[0]['version'])

@app.route('/subir')
def subir():
    return render_template('subir.html')

@app.route('/versiones')
def versiones():
    return render_template('versiones.html', versiones=VERSIONES, proxima=PROXIMA)

@app.route('/hoja')
def hoja():
    return render_template('hoja.html')

@app.route('/api/datos')
def api_datos():
    return jsonify({
        'caracteristicas':  CARACTERISTICAS,
        'habilidades':      HABILIDADES,
        'pueblos':          PUEBLOS,
        'ventajas':         VENTAJAS,
        'defectos':         DEFECTOS,
        'sistemaVentajas':  SISTEMA_VENTAJAS,
        'tiposArma':        TIPOS_ARMA,
        'tiposArmaSinPesadas': TIPOS_ARMA_SIN_PESADAS,
        'tiposArmaSinArcos':   TIPOS_ARMA_SIN_ARCOS,
        'habilidadesCultura':  HABILIDADES_CULTURA,
        'tablaCulturaNormal':  TABLA_CULTURA_NORMAL,
        'tablaCulturaEspecial': TABLA_CULTURA_ESPECIAL,
        'tablaHabilidades':    TABLA_HABILIDADES,
        'todosIdiomas':        TODOS_IDIOMAS,
        'idiomasPueblo':       IDIOMAS_PUEBLO,
        'especializaciones':   ESPECIALIZACIONES,
        'especializacionesInfo': ESPECIALIZACIONES_INFO,
        'hechizosBlanca':      HECHIZOS_BLANCA,
        'hechizosNegra':       HECHIZOS_NEGRA,
        'hechizosArcana':      HECHIZOS_ARCANA,
        'tablaCon':            TABLA_CONOCIMIENTO,
        'costoHechizo':        COSTO_HECHIZO,
        'maestrias':           MAESTRIAS,
        'tablaMaestrias':      TABLA_MAESTRIAS,
        'maxMaestrias':        MAX_MAESTRIAS,
        'religiones':          RELIGIONES,
        'religionesInfo':      RELIGIONES_INFO,
        'diosesInfo':          DIOSES_INFO,
        'bendiciones':         BENDICIONES,
        'bendicionesPorNivel': BENDICIONES_POR_NIVEL,
        'religionesPueblo':    RELIGIONES_PUEBLO,
        'clasesMago':          CLASES_MAGO,
        'canciones':           CANCIONES,
        'cancionesPorNivel':   CANCIONES_POR_NIVEL,
        'equipamiento':        EQUIPAMIENTO,
        'equipamientoHoja':    EQUIPAMIENTO_HOJA,
        'niveles':             NIVELES,
    })

if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG', '1') == '1')   # solo al correrlo en tu compu; Render usa gunicorn
