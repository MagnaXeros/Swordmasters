from flask import Flask, render_template, jsonify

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
            "Leer y Escribir",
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
            "Atletismo",
            "Grito de Guerra",
            "Herrería",
            "Navegar",
            "Rezo",
        ],
        "tipos_arma_disponibles": "todos",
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
        "descripcion": "+1 a tiradas de Música; los 20 no restan éxitos. Una vez por partida puede adquirir una habilidad de conocimiento de Puntos de Cultura (nivel = mitad del Nivel del personaje). La Especialización en Música se considera Habilidad Principal del pueblo.",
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
            {"tipo": "carac_min", "carac": "Fuerza", "valor": 5}
        ],
        "descripcion": "El modificador negativo por cada medida de alcohol pasa a ser -1 en lugar de -2. Los 20 en chequeos de Fuerza al tomar alcohol no restan éxitos.",
    },
    {
        "id": "bendecido_dioses", "nombre": "Bendecido por los Dioses", "costo": 4,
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
        "descripcion": "La compra de nuevas habilidades al subir de Nivel cuesta 2 PE en lugar de 3. Si en la última partida antes de subir de Nivel el personaje gastó menos de la mitad de su RE, obtiene 1 PE extra.",
    },
    {
        "id": "carac_legendaria", "nombre": "Característica Legendaria", "costo": 5,
        "costo_pueblo": {},
        "requisitos": [
            {"tipo": "carac_min_elegida", "valor": 7, "nota": "en la Característica elegida"},
            {"tipo": "unica", "nota": "Solo puede elegirse una vez"}
        ],
        "descripcion": "Elige una Característica. Puede comenzar con valor 10 (o llegar a 11 desde Nivel 12). Los 20 en chequeos de esa Característica no restan éxitos. Puede gastar 1 RE para convertir un dado en éxito.",
    },
    {
        "id": "coins_in_pocket", "nombre": "Coins in Pocket", "costo": 3,
        "costo_pueblo": {"Ninniel": 2},
        "requisitos": [],
        "descripcion": "Comienza con más dinero. Con 3 pts: duplica las monedas iniciales. Con 4 pts: triplica. Con 5 pts: cuadriplica. (El costo varía según los puntos invertidos.)",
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
        "costo_pueblo": {"Haerviliano": 3},
        "requisitos": [],
        "descripcion": "Elige un terreno (bosques/pantanos, montaña, llanuras, costa/embarcaciones, ciudades/castillos, lugares cerrados, ejército). Al inicio de un combate en ese terreno: +1 Ataque o +1 Defensa. Con Voz de Comando 5+: el bono se extiende a aliados. Con 5 pts: elige dos terrenos.",
    },
    {
        "id": "estudioso", "nombre": "Estudioso", "costo": 3,
        "costo_pueblo": {"Athrian": 2},
        "requisitos": [
            {"tipo": "carac_min", "carac": "Sabiduría", "valor": 5},
            {"tipo": "habilidad_min", "habilidad": "Leer y Escribir", "valor": 3}
        ],
        "descripcion": "4 Puntos de Cultura extra para elegir o aumentar habilidades de conocimiento (incluye Medicina). Con 1 RE puede adquirir durante una escena una habilidad de esa lista que no posea (nivel = mitad de su Sabiduría).",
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
        "descripcion": "Una vez por día puede repetir sin costo una tirada de Defensa con Esquivar (mejor resultado). Si una Defensa con Esquivar resulta en Pifia, puede gastar 1 RE para repetirla.",
    },
    {
        "id": "hard_to_kill", "nombre": "Hard to Kill", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Puede repetir tiradas en la Tabla de Heridas gastando 1 RE en lugar de 2. Puede anular una tirada de Heridas con 2 RE (antes de ver el resultado). Si llega a 0 PV con daño restante, ese daño no se resta a los Puntos de Sangrado; comenzará a perderlos desde su máximo.",
    },
    {
        "id": "maestro_armas", "nombre": "Maestro/a de Armas", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "3 puntos extra de Habilidades para combate (Arcos, Asta, Arrojadizas, Escudos, Filo 1M, Pesadas 1M/2M). Puede comenzar con un arma en nivel 9. Al comienzo de cada día: gasta 1 RE para obtener una maestría no poseída durante ese día. Con 5 pts: esta acción no cuesta RE.",
    },
    {
        "id": "magia_sangre", "nombre": "Magia en la Sangre", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Con 4 pts: +2 Esencia Mágica y +2 Puntos de Conocimientos. Con 5 pts: +4 Esencia Mágica y +2 Puntos de Conocimientos. Puede repetir tiradas de Magia con 2 RE en lugar de 3. Puede comenzar con Fe 1 y Magia nivel 9.",
    },
    {
        "id": "mentor", "nombre": "Mentor", "costo": 4,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "El personaje conoce a una persona de mayor experiencia (maestro de armas, hechicera, sacerdote) que lo instruyó en alguna habilidad especial y a la que puede recurrir en momentos clave. El DJ decide cuándo y cómo puede contactarlo.",
    },
    {
        "id": "pasado_calles", "nombre": "Pasado en las Calles", "costo": 5,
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
        "descripcion": "+1 al Valor Crítico 1 y +2 al VC2 en todas las localizaciones. Una vez por día puede gastar una acción de combate y 1 RE para curarse 1d6+5 PV (se puede repetir tras un descanso de 8 horas).",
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
            {"tipo": "carac_min", "carac": "Apariencia", "valor": 6}
        ],
        "descripcion": "+2 a tiradas de Elocuencia al intentar seducir. +1 a Elocuencia para Convencer a personas atraídas. Los 20 en esas tiradas no restan éxitos.",
    },
    {
        "id": "sexto_sentido", "nombre": "Sexto Sentido", "costo": 3,
        "costo_pueblo": {},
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
        "id": "vida_salvaje", "nombre": "Vida en lo Salvaje", "costo": 3,
        "costo_pueblo": {},
        "requisitos": [],
        "descripcion": "Elige un terreno favorito (bosque, montaña, costa o llanura). +1 a Supervivencia, Conocimiento sobre Animales, Hierbas y Pociones, Cetrería, Discreción y Montar en ese terreno. Con 1 RE obtiene esos bonos en un terreno salvaje diferente durante una escena. Penaliza -1 a tiradas sociales en ambientes civilizados concurridos. Con 4 pts: elige dos terrenos.",
    },
]

# ── DEFECTOS ──────────────────────────────────────────────────────────────────
# La tabla es d20; el jugador puede elegirlos o tirarlos al azar
DEFECTOS = [
    {"id": "sentido_afectado",    "d20": 1,  "nombre": "Sentido afectado",
     "descripcion": "Uno de los sentidos del personaje está reducido. Acordar con el DJ cuál y el impacto en juego."},
    {"id": "cicatriz_rostro",     "d20": 2,  "nombre": "Cicatriz en rostro",
     "descripcion": "Una cicatriz llamativa hace al personaje fácil de reconocer. -1 a tiradas sociales donde la apariencia importe."},
    {"id": "herida",              "d20": 3,  "nombre": "Herida",
     "descripcion": "Una herida antigua que no terminó de sanar. Acordar con el DJ la localización y el efecto en juego."},
    {"id": "panico_escenico",     "d20": 4,  "nombre": "Pánico escénico",
     "descripcion": "Hablar en público o actuar ante una audiencia desencadena nerviosismo. -2 a tiradas de Teatro y Elocuencia ante grupos numerosos."},
    {"id": "problemas_sueno",     "d20": 5,  "nombre": "Problemas de sueño",
     "descripcion": "El personaje duerme mal con frecuencia. Puede quedar sin recuperar beneficios de descanso si no supera un chequeo de Coraje."},
    {"id": "racismo",             "d20": 6,  "nombre": "Racismo",
     "descripcion": "Prejuicios hacia algún pueblo o grupo. -2 a tiradas sociales con ese grupo; puede generar conflictos narrativos."},
    {"id": "paranoia",            "d20": 7,  "nombre": "Paranoia",
     "descripcion": "El personaje desconfía de todos. Debe superar un chequeo de Coraje para aceptar la ayuda de desconocidos sin cuestionarla."},
    {"id": "terror_cautiverio",   "d20": 8,  "nombre": "Terror al cautiverio",
     "descripcion": "El personaje entra en pánico si es atado, encerrado o privado de movimiento. Chequeo de Coraje para evitar quedar paralizado por el terror."},
    {"id": "debilidad_opuesto",   "d20": 9,  "nombre": "Debilidad por el sexo opuesto",
     "descripcion": "El personaje pierde la objetividad frente a personas que le atraen. Chequeo de Coraje para resistir peticiones o actuar racionalmente en su presencia."},
    {"id": "fobia_iglesia",       "d20": 10, "nombre": "Fobia a la iglesia / brujería",
     "descripcion": "Terror irracional a las instituciones religiosas o a la magia. Chequeo de Coraje al enfrentarse a templos, clérigos, magos o rituales."},
    {"id": "adiccion",            "d20": 11, "nombre": "Adicción",
     "descripcion": "El personaje es adicto a una hierba de Nivel 1 o 2 o al alcohol. Las reglas de adicción y sus efectos se aplican según el capítulo de Hierbas y Pociones."},
    {"id": "fobia",               "d20": 12, "nombre": "Fobia",
     "descripcion": "El jugador elige una fobia (insecto, animal, criatura fantástica, alturas, fuego, tormentas, agua, etc.). Al contacto con ella: chequeo de Coraje o queda paralizado por el terror."},
    {"id": "piromana",            "d20": 13, "nombre": "Piromanía",
     "descripcion": "Las llamas fascinan al personaje. Debe superar chequeos de Coraje para no incendiar objetos, habitaciones o seres que 'entorpezcan' la historia."},
    {"id": "rabia_asesina",       "d20": 14, "nombre": "Rabia asesina",
     "descripcion": "Bajo umbral para la ira. Al entrar en combate le resulta muy difícil detenerse antes de que todo enemigo esté muerto o muy herido. Chequeo de Coraje para controlarse."},
    {"id": "rasgo_caracteristico","d20": 15, "nombre": "Rasgo característico",
     "descripcion": "Algo en su apariencia lo hace muy llamativo y fácil de reconocer (cicatriz particular, tamaño, color de piel u ojos). Difícil de pasar desapercibido."},
    {"id": "enemigo",             "d20": 16, "nombre": "Enemigo",
     "descripcion": "Alguien del pasado lo busca para cobrar una cuenta con sangre y dolor. El DJ decide quién es y cuándo aparece."},
    {"id": "maldito",             "d20": 17, "nombre": "Maldito/a",
     "descripcion": "Un practicante de Magia Negra lo maldijo con Maldecir en una habilidad de nivel 4 o mayor (el DJ decide cuál). Solo puede anularse matando al mago que la originó."},
    {"id": "no_pookahs",          "d20": 18, "nombre": "No Pookahs around",
     "descripcion": "Mala suerte crónica. La próxima vez que use RE cada sesión debe gastar 1 RE extra. No afecta tiradas de Heridas, Especializaciones, Maestrías ni Ventajas. No puede elegir Suerte de Pookah."},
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
ARMA_ESPEC = ["Agresivo", "Arma en especial", "Berseker", "Dedicado",
              "Defensivo", "Instinto", "Paciente"]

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
    "Herrería":          ["Armadura", "Armas", "Velocidad"],
    "Historias y Leyendas": ["Batallas", "Detalles", "Narrar", "Reino", "Religión", "Tema"],
    "Leer y Escribir":   ["Búsqueda profunda", "Estilo", "Lector Rápido", "Memorizar"],
    "Manualidades":      ["Manualidad en especial"],
    "Medicina":          ["Estudioso", "Primeros Auxilios", "Toque Curador"],
    "Montar":            ["Acrobacias", "Combate", "Velocidad", "Vínculo Animal"],
    "Música":            ["Bardo de Guerra", "Inspirador/a", "Talentoso/a"],
    "Navegar":           ["Adversidad", "Cartografía", "Combate Naval", "Instinto", "Marino"],
    "Refugios Seguros (calles)": ["Contacto", "Instinto", "Local"],
    "Rezo":              ["Bendecir", "Dedicado", "Exorcista",
                          "Protección contra la Oscuridad", "Sed de Combate"],
    "Supervivencia":     ["Bosque y Selva", "Costa", "Llanura", "Montaña", "Rastrear", "Ubicación"],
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
    "Leer y Escribir",
    "Teoría de la Magia",
]
TABLA_HABILIDADES = {
    0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 9, 9: 12, 10: 16, 11: 22
}


# ── ESPECIALIZACIONES ─────────────────────────────────────────────────────────
ARMA_ESPEC = ["Agresivo", "Arma en especial", "Berseker", "Dedicado",
              "Defensivo", "Instinto", "Paciente"]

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
    "Herrería":          ["Armadura", "Armas", "Velocidad"],
    "Historias y Leyendas": ["Batallas", "Detalles", "Narrar", "Reino", "Religión", "Tema"],
    "Leer y Escribir":   ["Búsqueda profunda", "Estilo", "Lector Rápido", "Memorizar"],
    "Manualidades":      ["Manualidad en especial"],
    "Medicina":          ["Estudioso", "Primeros Auxilios", "Toque Curador"],
    "Montar":            ["Acrobacias", "Combate", "Velocidad", "Vínculo Animal"],
    "Música":            ["Bardo de Guerra", "Inspirador/a", "Talentoso/a"],
    "Navegar":           ["Adversidad", "Cartografía", "Combate Naval", "Instinto", "Marino"],
    "Refugios Seguros (calles)": ["Contacto", "Instinto", "Local"],
    "Rezo":              ["Bendecir", "Dedicado", "Exorcista",
                          "Protección contra la Oscuridad", "Sed de Combate"],
    "Supervivencia":     ["Bosque y Selva", "Costa", "Llanura", "Montaña", "Rastrear", "Ubicación"],
}

# ── IDIOMAS ───────────────────────────────────────────────────────────────────
TODOS_IDIOMAS = [
    "Continental", "Esthirion", "Athriano", "Ceotano",
    "Gemilanés", "Gragdurian", "Gelfaen", "Nilderiano", "Snotiano",
]
IDIOMAS_PUEBLO = {
    "Antiriano":   {"nativos": ["Continental"],   "conocidos": ["Esthirion"]},
    "Athrian":     {"nativos": ["Continental"],   "conocidos": ["Esthirion", "Athriano"]},
    "Ceotano":     {"nativos": ["Ceotano"],        "conocidos": ["Continental"]},
    "Gemilanés":   {"nativos": ["Gemilanés"],      "conocidos": ["Continental"]},
    "Gragdaraz":   {"nativos": ["Gragdurian"],     "conocidos": ["Gelfaen", "Continental"]},
    "Haerviliano": {"nativos": ["Continental"],   "conocidos": ["Esthirion"]},
    "Montañés":    {"nativos": ["Gelfaen"],        "conocidos": ["Continental"]},
    "Ninniel":     {"nativos": ["Nilderiano"],     "conocidos": ["Continental"]},
    "Snoteikano":  {"nativos": ["Snotiano"],       "conocidos": ["Continental"]},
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

HECHIZOS_BLANCA = [
    {"nombre":"Detectar Esencia","nivel":1,"em":"2/5min","dificultad":"-","disimulo":"4"},
    {"nombre":"Localizar Objeto","nivel":1,"em":"4","dificultad":"1","disimulo":"2 al momento de realizar el encantamiento."},
    {"nombre":"Luz","nivel":1,"em":"4","dificultad":"-","disimulo":"1"},
    {"nombre":"Luz Repentina","nivel":1,"em":"4","dificultad":"1","disimulo":"0"},
    {"nombre":"Manipular Cerradura","nivel":1,"em":"4","dificultad":"-","disimulo":"4"},
    {"nombre":"Oído Traductor","nivel":1,"em":"4","dificultad":"1","disimulo":"5"},
    {"nombre":"Pasos sin Huellas","nivel":1,"em":"3","dificultad":"-","disimulo":"3"},
    {"nombre":"Protección de la Esencia","nivel":1,"em":"2","dificultad":"1","disimulo":"5"},
    {"nombre":"Sonoridad","nivel":1,"em":"3","dificultad":"-","disimulo":"0 Nivel 2"},
    {"nombre":"Aura de Discreción","nivel":2,"em":"5","dificultad":"1","disimulo":"5"},
    {"nombre":"Camuflarse","nivel":2,"em":"4","dificultad":"2","disimulo":"4"},
    {"nombre":"Curar","nivel":2,"em":"5","dificultad":"2","disimulo":"2"},
    {"nombre":"Dedos Mágicos","nivel":2,"em":"3","dificultad":"1","disimulo":"4"},
    {"nombre":"Detectar","nivel":2,"em":"6","dificultad":"*","disimulo":"3"},
    {"nombre":"Detectar Criatura","nivel":2,"em":"4","dificultad":"1","disimulo":"4"},
    {"nombre":"Desviar","nivel":2,"em":"3","dificultad":"1","disimulo":"1"},
    {"nombre":"Encantar Libro I","nivel":2,"em":"8","dificultad":"2","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Gran Oído","nivel":2,"em":"4","dificultad":"-","disimulo":"5"},
    {"nombre":"Largo Susurro","nivel":2,"em":"3","dificultad":"-","disimulo":"5"},
    {"nombre":"Luz Total","nivel":2,"em":"5","dificultad":"1","disimulo":"0"},
    {"nombre":"Mensaje","nivel":2,"em":"4","dificultad":"1","disimulo":"3 al momento de escribir el mensaje"},
    {"nombre":"Ojo de Halcón","nivel":2,"em":"4","dificultad":"-","disimulo":"5"},
    {"nombre":"Protección I","nivel":2,"em":"var","dificultad":"*","disimulo":"2"},
    {"nombre":"Rayo de Descarga","nivel":2,"em":"4","dificultad":"-","disimulo":"0"},
    {"nombre":"Valor","nivel":2,"em":"5","dificultad":"-","disimulo":"4 Nivel 3"},
    {"nombre":"Anular","nivel":3,"em":"var","dificultad":"*","disimulo":"2"},
    {"nombre":"Arma de la Esencia","nivel":3,"em":"6","dificultad":"2","disimulo":"3"},
    {"nombre":"Armadura I","nivel":3,"em":"6","dificultad":"*","disimulo":"3"},
    {"nombre":"Armadura II","nivel":3,"em":"6","dificultad":"2","disimulo":"3"},
    {"nombre":"Atracción","nivel":3,"em":"6","dificultad":"*","disimulo":"1 mientras el mago está preparando el hechizo; luego Disimulo 5."},
    {"nombre":"Aura de Discreción II","nivel":3,"em":"7","dificultad":"2","disimulo":"4"},
    {"nombre":"Aura de Vitalidad","nivel":3,"em":"5","dificultad":"*","disimulo":"2"},
    {"nombre":"Barrera de Energía","nivel":3,"em":"5-15","dificultad":"2","disimulo":"2 al momento de realizar el hechizo; luego la barrera es completamente invisible."},
    {"nombre":"Calmar","nivel":3,"em":"8","dificultad":"*","disimulo":"3"},
    {"nombre":"Confundir Mente","nivel":3,"em":"6","dificultad":"2","disimulo":"4"},
    {"nombre":"Curar II","nivel":3,"em":"8","dificultad":"2","disimulo":"3"},
    {"nombre":"Escudo","nivel":3,"em":"6","dificultad":"2","disimulo":"0"},
    {"nombre":"Hablar en Sueños","nivel":3,"em":"8","dificultad":"4","disimulo":"0 (mientras el mago prepara el hechizo)"},
    {"nombre":"Impacto","nivel":3,"em":"5","dificultad":"*","disimulo":"1"},
    {"nombre":"Invocar lo Etéreo","nivel":3,"em":"4/8","dificultad":"*","disimulo":"2"},
    {"nombre":"Invocar lo Elocuente","nivel":3,"em":"5","dificultad":"2","disimulo":"5"},
    {"nombre":"Levitar Arma","nivel":3,"em":"6","dificultad":"*","disimulo":"1"},
    {"nombre":"Luz Protectora","nivel":3,"em":"4","dificultad":"1","disimulo":"1"},
    {"nombre":"Proteger al Caído","nivel":3,"em":"5","dificultad":"2","disimulo":"2"},
    {"nombre":"Silencio","nivel":3,"em":"6","dificultad":"3","disimulo":"3 Nivel 4"},
    {"nombre":"Aura Draconiana","nivel":4,"em":"5","dificultad":"*","disimulo":"2"},
    {"nombre":"Calmar II","nivel":4,"em":"12","dificultad":"*","disimulo":"2"},
    {"nombre":"Cambio Vital","nivel":4,"em":"6","dificultad":"*","disimulo":"3"},
    {"nombre":"Cartas del Destino","nivel":4,"em":"8","dificultad":"3","disimulo":"1 (no hay ningún efecto mágico visible más que una inocente lectura de cartas...)"},
    {"nombre":"Encantar Libro II","nivel":4,"em":"12","dificultad":"4","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Exorcizar","nivel":4,"em":"var","dificultad":"*","disimulo":"0"},
    {"nombre":"Impacto II","nivel":4,"em":"8","dificultad":"*","disimulo":"1"},
    {"nombre":"Inspirar","nivel":4,"em":"6","dificultad":"2","disimulo":"5"},
    {"nombre":"Protección II","nivel":4,"em":"var","dificultad":"*","disimulo":"2"},
    {"nombre":"Psicometría","nivel":4,"em":"5","dificultad":"3","disimulo":"4"},
    {"nombre":"Reanimar","nivel":4,"em":"8","dificultad":"3","disimulo":"1"},
    {"nombre":"Resistencia Heroica","nivel":4,"em":"8","dificultad":"*","disimulo":"3 Nivel 5"},
    {"nombre":"Agotar","nivel":5,"em":"8","dificultad":"*","disimulo":"3"},
    {"nombre":"Curar III","nivel":5,"em":"var","dificultad":"4","disimulo":"0"},
    {"nombre":"Encantar Libro III","nivel":5,"em":"16","dificultad":"*","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Redirigir","nivel":5,"em":"8","dificultad":"*","disimulo":"1"},
    {"nombre":"Regeneración","nivel":5,"em":"var","dificultad":"*","disimulo":"0"},
    {"nombre":"Relámpago","nivel":5,"em":"10","dificultad":"4","disimulo":"0"},
    {"nombre":"Telepatía","nivel":5,"em":"14","dificultad":"*","disimulo":"5 Nivel 6"},
]

HECHIZOS_NEGRA = [
    {"nombre":"Controlar Fuego","nivel":1,"em":"3","dificultad":"-","disimulo":"3"},
    {"nombre":"Energía Vital","nivel":1,"em":"4","dificultad":"1","disimulo":"3"},
    {"nombre":"Jinx","nivel":1,"em":"4","dificultad":"-","disimulo":"4"},
    {"nombre":"Luz","nivel":1,"em":"2","dificultad":"-","disimulo":"1"},
    {"nombre":"Oído Traductor","nivel":1,"em":"4","dificultad":"1","disimulo":"5"},
    {"nombre":"Rostro Putrefacto","nivel":1,"em":"4","dificultad":"1","disimulo":"0"},
    {"nombre":"Sonoridad","nivel":1,"em":"3","dificultad":"-","disimulo":"0 Nivel 2"},
    {"nombre":"Aumentar Daño","nivel":2,"em":"4","dificultad":"1","disimulo":"4"},
    {"nombre":"Círculo Flamígero","nivel":2,"em":"6","dificultad":"2","disimulo":"0"},
    {"nombre":"Encantar Libro I","nivel":2,"em":"8","dificultad":"2","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Gran Oído","nivel":2,"em":"4","dificultad":"-","disimulo":"5"},
    {"nombre":"Grito Espeluznante","nivel":2,"em":"5","dificultad":"1","disimulo":"0"},
    {"nombre":"Invocar Llamas","nivel":2,"em":"4","dificultad":"1","disimulo":"1"},
    {"nombre":"Mano Ardiente","nivel":2,"em":"4","dificultad":"1","disimulo":"1"},
    {"nombre":"Ojo de Halcón","nivel":2,"em":"4","dificultad":"-","disimulo":"5"},
    {"nombre":"Rayo Ígneo","nivel":2,"em":"6","dificultad":"1","disimulo":"0"},
    {"nombre":"Runas de Protección","nivel":2,"em":"2","dificultad":"*","disimulo":"1 al momento de realizar el hechizo; luego depende de la ropa y armadura con las que se cubran las runas"},
    {"nombre":"Visiones","nivel":2,"em":"4","dificultad":"1","disimulo":"4 Nivel 3"},
    {"nombre":"Arma Flamígera","nivel":3,"em":"5","dificultad":"2","disimulo":"1"},
    {"nombre":"Bola de Fuerza Vital","nivel":3,"em":"7","dificultad":"2","disimulo":"0"},
    {"nombre":"Burlar a la Bestia","nivel":3,"em":"4","dificultad":"1","disimulo":"4"},
    {"nombre":"Controlar Llamarada","nivel":3,"em":"4","dificultad":"2","disimulo":"1"},
    {"nombre":"Corromper Carne","nivel":3,"em":"5","dificultad":"2","disimulo":"3"},
    {"nombre":"Corromper Fe","nivel":3,"em":"5","dificultad":"2","disimulo":"3"},
    {"nombre":"Corromper al Guerrero","nivel":3,"em":"5","dificultad":"1","disimulo":"3"},
    {"nombre":"Debilitar","nivel":3,"em":"7","dificultad":"2","disimulo":"4"},
    {"nombre":"Dominar Proyectil","nivel":3,"em":"5","dificultad":"2","disimulo":"1"},
    {"nombre":"Envenenar Mente","nivel":3,"em":"6","dificultad":"2","disimulo":"4"},
    {"nombre":"Invocar Diablillos","nivel":3,"em":"8","dificultad":"3","disimulo":"0"},
    {"nombre":"Lengua Bífida","nivel":3,"em":"5","dificultad":"1","disimulo":"5"},
    {"nombre":"Levantar Muerto","nivel":3,"em":"7","dificultad":"2","disimulo":"0"},
    {"nombre":"Maldecir","nivel":3,"em":"8","dificultad":"3","disimulo":"0"},
    {"nombre":"Maldición del Ladrón","nivel":3,"em":"10","dificultad":"3","disimulo":"0 (mientras está preparando el hechizo)"},
    {"nombre":"Sombras Aliadas","nivel":3,"em":"6","dificultad":"1","disimulo":"4"},
    {"nombre":"Tormento del Héroe","nivel":3,"em":"5","dificultad":"1","disimulo":"3"},
    {"nombre":"Ver Muerte","nivel":3,"em":"7","dificultad":"2","disimulo":"4 Nivel 4"},
    {"nombre":"Aura Draconiana","nivel":4,"em":"6","dificultad":"*","disimulo":"2"},
    {"nombre":"Debilitar al Moribundo","nivel":4,"em":"8","dificultad":"3","disimulo":"2"},
    {"nombre":"Encantar Libro II","nivel":4,"em":"12","dificultad":"4","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Lectura de Sangre","nivel":4,"em":"6","dificultad":"4","disimulo":"1 (no hay ningún efecto mágico visible más que la inspección de una mancha de sangre o las tripas de un animal muerto…)"},
    {"nombre":"Levantar Muerto II","nivel":4,"em":"12","dificultad":"3","disimulo":"0"},
    {"nombre":"Llamar Espíritu","nivel":4,"em":"8","dificultad":"*","disimulo":"0"},
    {"nombre":"Miedo","nivel":4,"em":"6","dificultad":"*","disimulo":"3"},
    {"nombre":"Pacto Demoníaco","nivel":4,"em":"6","dificultad":"2","disimulo":"3"},
    {"nombre":"Pesadilla","nivel":4,"em":"10","dificultad":"4","disimulo":"0 (mientras se prepara el hechizo) Nivel 5"},
    {"nombre":"Controlar Criatura","nivel":5,"em":"14","dificultad":"*","disimulo":"1"},
    {"nombre":"Deglorificar","nivel":5,"em":"7","dificultad":"3","disimulo":"2"},
    {"nombre":"Dominación","nivel":5,"em":"10","dificultad":"*","disimulo":"2 al momento de realizar el hechizo"},
    {"nombre":"Drenar","nivel":5,"em":"1","dificultad":"3","disimulo":"3"},
    {"nombre":"Encantar Libro III","nivel":5,"em":"16","dificultad":"*","disimulo":"0 al momento de realizar el encantamiento"},
    {"nombre":"Envenenar Alimento","nivel":5,"em":"12","dificultad":"4","disimulo":"0 (mientras se está preparando el hechizo)"},
    {"nombre":"Extirpar Vida","nivel":5,"em":"var","dificultad":"4","disimulo":"2"},
    {"nombre":"Invocar Sombras","nivel":5,"em":"8","dificultad":"*","disimulo":"1"},
    {"nombre":"Lazo Mortal","nivel":5,"em":"10","dificultad":"5","disimulo":"4"},
    {"nombre":"Llamarada Abrasadora","nivel":5,"em":"12","dificultad":"4","disimulo":"0"},
    {"nombre":"Sed de Violencia","nivel":5,"em":"12","dificultad":"4","disimulo":"0 al momento de realizar el ritual. 5 al momento de herir a la persona."},
    {"nombre":"Succubus","nivel":5,"em":"8","dificultad":"4","disimulo":"0 en el momento de realizarlo; luego Disimulo 5. Nivel 6"},
]

HECHIZOS_ARCANA = [
    {"nombre":"Detectar Bestias","nivel":1,"em":"2","dificultad":"-","disimulo":"5"},
    {"nombre":"Detectar Magia","nivel":1,"em":"4","dificultad":"-","disimulo":"5"},
    {"nombre":"Empatía Animal I","nivel":1,"em":"3","dificultad":"-","disimulo":"5"},
    {"nombre":"Fuego I","nivel":1,"em":"3","dificultad":"-","disimulo":"3"},
    {"nombre":"Niebla I","nivel":1,"em":"4","dificultad":"1","disimulo":"3"},
    {"nombre":"Ojo de Cuervo I","nivel":1,"em":"1/min","dificultad":"-","disimulo":"3"},
    {"nombre":"Camino Hostil","nivel":2,"em":"4","dificultad":"1","disimulo":"4"},
    {"nombre":"Detectar","nivel":2,"em":"6","dificultad":"*","disimulo":"3"},
    {"nombre":"Detectar Bestias II","nivel":2,"em":"4","dificultad":"1","disimulo":"5"},
    {"nombre":"Empatía Animal II","nivel":2,"em":"5","dificultad":"1","disimulo":"2"},
    {"nombre":"Encantar Objeto","nivel":2,"em":"7","dificultad":"2","disimulo":"4"},
    {"nombre":"Estado Predador I","nivel":2,"em":"4","dificultad":"1","disimulo":"5"},
    {"nombre":"Instinto de Manada","nivel":2,"em":"5","dificultad":"1","disimulo":"3"},
    {"nombre":"Niebla II","nivel":2,"em":"6","dificultad":"*","disimulo":"3 para lugares abiertos, 1 para cerrados"},
    {"nombre":"Ojo de Cuervo II","nivel":2,"em":"3/min","dificultad":"1","disimulo":"3"},
    {"nombre":"Palabras Inspiradoras","nivel":2,"em":"4","dificultad":"-","disimulo":"4"},
    {"nombre":"Refugio","nivel":2,"em":"5","dificultad":"2","disimulo":"0"},
    {"nombre":"Runas Místicas","nivel":2,"em":"3/nivel","dificultad":"*","disimulo":"1 al momento de realizar el hechizo; luego depende de la ropa y armadura con las que se cubran las runas."},
    {"nombre":"Velocidad","nivel":2,"em":"6","dificultad":"1","disimulo":"5"},
    {"nombre":"Viento II","nivel":2,"em":"6","dificultad":"*","disimulo":"2"},
    {"nombre":"Visión Nocturna","nivel":2,"em":"4","dificultad":"*","disimulo":"5 Nivel 3"},
    {"nombre":"Canto de Valor","nivel":3,"em":"5/8","dificultad":"2","disimulo":"4"},
    {"nombre":"Control Animal","nivel":3,"em":"5","dificultad":"3","disimulo":"2"},
    {"nombre":"Curación Natural","nivel":3,"em":"3/8","dificultad":"*","disimulo":"5 o 3, dependiendo la forma en que se utilice"},
    {"nombre":"Espíritu Animal","nivel":3,"em":"var","dificultad":"-","disimulo":"5"},
    {"nombre":"Fuego II","nivel":3,"em":"5","dificultad":"2","disimulo":"2"},
    {"nombre":"Invocar Animal","nivel":3,"em":"6","dificultad":"2","disimulo":"3"},
    {"nombre":"Palabras Tranquilizadoras","nivel":3,"em":"5","dificultad":"1","disimulo":"5"},
    {"nombre":"Pociones Arcanas","nivel":3,"em":"7","dificultad":"*","disimulo":"4"},
    {"nombre":"Transferencia Vital","nivel":3,"em":"5","dificultad":"2","disimulo":"3 Nivel 4"},
    {"nombre":"Canalizar Esencia","nivel":4,"em":"var","dificultad":"3","disimulo":"1"},
    {"nombre":"Encantar Arco I","nivel":4,"em":"10","dificultad":"3","disimulo":"0 al momento de realizar el encantamiento y 5 al utilizar el arma"},
    {"nombre":"Encantar Arma I","nivel":4,"em":"10","dificultad":"3","disimulo":"0 al momento de realizar el encantamiento y 5 al utilizar el arma"},
    {"nombre":"Encantar Armadura I","nivel":4,"em":"var","dificultad":"3","disimulo":"0 al momento de realizar el encantamiento y 5 al utilizar la armadura"},
    {"nombre":"Encantar Escudo I","nivel":4,"em":"12","dificultad":"3","disimulo":"0 al momento de realizar el encantamiento y 5 al utilizar el escudo"},
    {"nombre":"Estado Predador II","nivel":4,"em":"6","dificultad":"*","disimulo":"5"},
    {"nombre":"Hablar con Espíritus","nivel":4,"em":"8","dificultad":"3","disimulo":"0"},
    {"nombre":"Palabras Épicas","nivel":4,"em":"7","dificultad":"2","disimulo":"4"},
    {"nombre":"Refugio Seguro","nivel":4,"em":"8","dificultad":"3","disimulo":"0 al realizarlo"},
    {"nombre":"Runas de Protección Arcana","nivel":4,"em":"14","dificultad":"3","disimulo":"0 al momento de realizar el ritual. Luego, el disimulo dependerá de qué tan cubiertas estén las runas."},
    {"nombre":"Runas de Sangre","nivel":4,"em":"14","dificultad":"3","disimulo":"0 al momento de realizar el ritual. Luego, el disimulo dependerá de qué tan cubiertas estén las runas."},
    {"nombre":"Serenidad","nivel":4,"em":"8","dificultad":"4","disimulo":"0"},
    {"nombre":"Trampa Rúnica I","nivel":4,"em":"10","dificultad":"3","disimulo":"0 al realizarlo; Chequeo de Percepción de 3 o 4 éxitos para detectarlo a tiempo."},
    {"nombre":"Trampa Rúnica II","nivel":4,"em":"8","dificultad":"3","disimulo":"0 al realizarlo"},
    {"nombre":"Transformación","nivel":4,"em":"10","dificultad":"4","disimulo":"0"},
    {"nombre":"Versos del Atardecer","nivel":4,"em":"8","dificultad":"2","disimulo":"5 Nivel 5"},
    {"nombre":"Bard's Song","nivel":5,"em":"10","dificultad":"4","disimulo":"5"},
    {"nombre":"Encantar Arco II","nivel":5,"em":"18","dificultad":"5","disimulo":"0 al momento de realizar el hechizo y 3 al utilizar el arma"},
    {"nombre":"Encantar Arma II","nivel":5,"em":"18","dificultad":"5","disimulo":"0 al momento de realizar el hechizo y 4 al utilizar el arma"},
    {"nombre":"Encantar Armadura II","nivel":5,"em":"18","dificultad":"5","disimulo":"0 al momento de realizar el hechizo y 3 al momento de utilizar la armadura"},
    {"nombre":"Encantar Escudo II","nivel":5,"em":"18","dificultad":"4","disimulo":"0 al momento de realizar el hechizo y 3 al momento de utilizar el escudo"},
    {"nombre":"Gloria Perpetua","nivel":5,"em":"10","dificultad":"4","disimulo":"3"},
    {"nombre":"Miedo Primal","nivel":5,"em":"8","dificultad":"3","disimulo":"al realizar el hechizo en el animal: 2; al morder al objetivo: 5 Nivel 6"},
]

# ── MAESTRÍAS ─────────────────────────────────────────────────────────────────
# Puntos de Maestría disponibles por nivel de arma
TABLA_MAESTRIAS = {7:4, 8:7, 9:10, 10:14, 11:22}
# Máximo de maestrías distintas por nivel
MAX_MAESTRIAS   = {7:2, 8:3, 9:5, 10:6, 11:7}

# Armas agrupadas para filtrado
ARMA_FILO     = "Armas de Filo de una Mano"
ARMA_PESADA1  = "Armas Pesadas de una Mano"
ARMA_PESADA2  = "Armas Pesadas de dos Manos"
ARMA_ASTA     = "Armas de Asta"
ARMA_ARCO     = "Arcos y Ballestas"
ARMA_ARROJ    = "Armas Arrojadizas"
ARMA_CSA      = "Combate sin Armas"
ARMA_ESCUDO   = "Escudos"

MAESTRIAS = [
    # ── ATAQUE ──
    {"nombre":"Agarrar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Obtiene -3 al Ataque opcional. Si supera la Defensa, gana el primer chequeo de Fuerza para agarrar automáticamente. El objetivo agarrado obtiene -6 Ataque y -3 Defensa.",
     "combinaciones": ["Amagar", "Combate Cercano", "Contraatacar", "Esquivar Atacando", "Tentar"]},
    {"nombre":"Amagar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Cambia la dirección del golpe a último momento: +3 al Ataque cuerpo a cuerpo. Máximo 3 veces por enemigo en una escena.",
     "combinaciones": ["Agarrar", "Ataque Preciso", "Ataque Sorpresa", "Buscar Debilidad", "Carga Experta", "Combate Cercano", "Desgarrar", "Esquivar Atacando", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe Experto", "Golpe de Gracia", "Golpe Sucio", "Half Swording", "Puntos Débiles", "Reposicionarse", "Salto", "Tentar", "Tropezar"]},
    {"nombre":"Arquería Ecuestre","costo":4,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARCO],
     "desc": "Sin penalizadores por atacar con arco a caballo.",
     "combinaciones": ["Tiro Certero", "Tiro Rápido"]},
    {"nombre":"Ataque del Héroe","costo":4,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "+1 daño al atacar. Hasta 3 veces/escena puede gastar 1RE para +1d6 daño y reducir 1 Nivel de armadura. Una vez/día puede combinar dos reducciones de armadura.",
     "combinaciones": ["Ataque Feral", "Ataque Preciso", "Ataque Rápido", "Ataque Rápido con Armas Cortas", "Ataque Rápido sin Armas", "Cambio de Agarre", "Carga Temeraria", "Combate Cercano", "Contraatacar", "Desgarrar", "Desestabilizar", "Dos Armas", "Empalar", "Golpe Bestial", "Golpe Crítico", "Golpe Experto", "Golpe de Gracia", "Golpe Sucio", "Half Swording", "Múltiples Enemigos", "Salto"]},
    {"nombre":"Ataque Feral","costo":3,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (Fue 6-8: +1, Fue 9-10: +2, Fue 11: +3). Si d20 > 17: +1 daño adicional. Una vez/día puede derrotar automáticamente un Enemigo Secundario.",
     "combinaciones": ["Ataque del Héroe", "Ataque Rápido", "Ataque Rápido con Armas Cortas", "Ataque Rápido sin Armas", "Cambio de Agarre", "Carga Temeraria", "Combate Cercano", "Contraatacar", "Desgarrar", "Desestabilizar", "Dos Armas", "Empalar", "Golpe Bestial", "Golpe Crítico", "Golpe Experto", "Golpe Sucio", "Half Swording", "Múltiples Enemigos", "Salto"]},
    {"nombre":"Ataque Preciso","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Agilidad (Ag 6-8: +1, Ag 9-10: +2, Ag 11: +3). Si d20 > 17: +1 daño adicional. Una vez/día puede derrotar automáticamente un Enemigo Secundario.",
     "combinaciones": ["Amagar", "Ataque del Héroe", "Ataque Rápido", "Ataque Rápido con Armas Cortas", "Ataque Rápido sin Armas", "Ataque Sorpresa", "Buscar Debilidad", "Cambio de Agarre", "Combate Cercano", "Contraatacar", "Desgarrar", "Desestabilizar", "Dos Armas", "Esquivar Atacando", "Golpe Crítico", "Golpe Experto", "Puntos Débiles", "Reposicionarse", "Salto", "Tentar"]},
    {"nombre":"Ataque Rápido","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Tercera acción para atacar con -3. Debe realizarse luego de la 1ª o 2ª acción en el propio turno.",
     "combinaciones": ["Arrojar Arma", "Ataque Feral", "Ataque Preciso", "Golpe Sucio", "Golpe Crítico", "Mantener a Distancia"]},
    {"nombre":"Ataque Rápido con Armas Cortas","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO],
     "desc": "Tercera acción para atacar con arma corta, sin penalizador. Solo en el propio turno.",
     "combinaciones": ["Ataque Preciso", "Combate Cercano", "Desgarrar", "Golpe Crítico", "Golpe Sucio"]},
    {"nombre":"Ataque Rápido sin Armas","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_CSA],
     "desc": "Tercera acción para atacar con Combate sin Armas, sin penalizador.",
     "combinaciones": ["Ataque Feral", "Ataque Preciso", "Combate Cercano", "Desequilibrar", "Golpe Sucio"]},
    {"nombre":"Ataque Sorpresa","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_PESADA2],
     "desc": "Si ataca a enemigo que no actuó o no lo detectó: +3 Ataque y +1d6 daño. Solo una vez por escena.",
     "combinaciones": ["Amagar", "Ataque del Héroe", "Ataque Preciso", "Combate Cercano", "Golpe Crítico", "Lanzar", "Puntos Débiles", "Tiro Certero"]},
    {"nombre":"Buscar Debilidad","costo":4,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Pierde una acción para estudiar al oponente. Al atacar: por cada RE gastado obtiene +2 Ataque (máx 4 RE). Daño extra según Inteligencia (Int 6-7: +2, Int 8-9: +3, Int 10-11: +4). Máx 3 veces/enemigo.",
     "combinaciones": ["Amagar", "Ataque del Héroe", "Ataque Preciso", "Desgarrar", "Golpe Crítico", "Golpe Experto", "Golpe de Gracia", "Incapacitar", "Puntos Débiles"]},
    {"nombre":"Carga Experta","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "+1 daño al Cargar a caballo. Permite combinar maestrías durante una Carga.",
     "combinaciones": ["Amagar", "Ataque del Héroe", "Empalar", "Golpe Crítico", "Golpe Experto"]},
    {"nombre":"Carga Temeraria","costo":4,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "+1 Ataque y +2 daño al correr hacia el enemigo. Carga Feral: +3 Ataque, +3 daño y puede empujar al enemigo, pero obtiene -3 Defensa hasta el próximo turno.",
     "combinaciones": ["Ataque Feral", "Cambio de Agarre", "Desestabilizar", "Golpe de Gracia", "Half Swording"]},
    {"nombre":"Combate Cercano","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1],
     "desc": "Cuchillos, dagas, estiletes, kukri y katar obtienen +1 daño. Combate sin Armas pasa a Alcance 1.",
     "combinaciones": ["Mayoría de maestrías de ataque con Combate sin Armas y Filo de una Mano"]},
    {"nombre":"Controlar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ASTA,ARMA_CSA],
     "desc": "Si ataque satisfactorio, el objetivo debe repetir su próxima tirada de Ataque/Defensa si d20 > 5, quedándose con el peor resultado. Puede usarse para desarmar.",
     "combinaciones": ["Amagar", "Contraatacar", "Dos Armas", "Esquivar Atacando", "Tentar"]},
    {"nombre":"Desequilibrar","costo":4,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2,ARMA_ESCUDO],
     "desc": "Golpe a cabeza o cuerpo: no realiza daño pero el objetivo pierde una acción del próximo turno. Si d20 > 15: el objetivo no puede usar RE hasta fin de su próximo turno. Máx una vez/enemigo/escena.",
     "combinaciones": ["Amagar", "Ataque Rápido sin Armas", "Combate Cercano", "Contraatacar", "Esquivar Atacando", "Golpe Sucio", "Reposicionarse"]},
    {"nombre":"Desgarrar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARCO,ARMA_ARROJ,ARMA_FILO,ARMA_ASTA,ARMA_PESADA1,ARMA_CSA],
     "desc": "Al atacar con éxito: +1d6-2 daño adicional (mín 1) sin contar armadura.",
     "combinaciones": ["Amagar", "Ataque Feral", "Ataque Preciso", "Ataque Rápido con Armas Cortas", "Buscar Debilidad", "Contraatacar", "Dos Armas", "Esquivar Atacando", "Golpe Crítico", "Golpe Experto", "Golpe de Gracia", "Incapacitar", "Puntos Débiles", "Reposicionarse", "Tentar"]},
    {"nombre":"Destrozar","costo":3,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_PESADA1,ARMA_PESADA2,ARMA_ASTA],
     "desc": "Mientras mantiene un Agarre: daño igual a Fuerza/2, sin contar armadura. El agarre no se rompe.",
     "combinaciones": ["Ninguna"]},
    {"nombre":"Disparo Cercano","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARCO,ARMA_ARROJ],
     "desc": "Sin penalizadores por atacar con arco en combate cuerpo a cuerpo.",
     "combinaciones": ["Doble Flecha", "Tiro Certero"]},
    {"nombre":"Disparo Crítico","costo":3,"carac":"Prom. Agilidad/Percepción","tipo":"ataque",
     "armas":[ARMA_ARCO],
     "desc": "Con una acción de preparación: -1 al modificador negativo por localización y +1d6 daño. Solo dentro del Alcance. Máx una vez/enemigo.",
     "combinaciones": ["Incapacitar", "Tiro Certero"]},
    {"nombre":"Empalar","costo":3,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_ASTA,ARMA_FILO,ARMA_PESADA2],
     "desc": "Ataque Punzante cuerpo a cuerpo: si resulta en Tabla de Heridas, el objetivo debe superar chequeo de Fuerza o recibe 1d6+2 daño extra sin armadura.",
     "combinaciones": ["Ataque Feral", "Ataque del Héroe", "Cambio de Agarre", "Carga Experta", "Golpe Bestial", "Golpe Experto", "Golpe de Gracia", "Salto"]},
    {"nombre":"Golpe Bestial","costo":4,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "-3 Ataque. Si satisfactorio: +2 daño y reduce 1 Nivel de armadura. No puede usarse a caballo ni dos veces en el mismo turno.",
     "combinaciones": ["Ataque Feral", "Ataque del Héroe", "Desestabilizar", "Empalar", "Golpe de Gracia", "Half Swording", "Múltiples Enemigos"]},
    {"nombre":"Golpe Crítico","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2,ARMA_ESCUDO],
     "desc": "Si d20 > 15 y ataque satisfactorio: +1d6 daño.",
     "combinaciones": ["Amagar", "Ataque Feral", "Ataque del Héroe", "Ataque Preciso", "Ataque Rápido", "Ataque Rápido con Armas Cortas", "Ataque Sorpresa", "Buscar Debilidad", "Carga Experta", "Combate Cercano", "Contraatacar", "Desgarrar", "Dos Armas", "Esquivar Atacando", "Golpe Experto", "Golpe de Gracia", "Incapacitar", "Puntos Débiles", "Reposicionarse", "Salto", "Tentar"]},
    {"nombre":"Golpe Crítico sin Armas","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_CSA],
     "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (Fue 6-8: +1, Fue 9-10: +2, Fue 11: +3). Solo contra zonas sin armadura con Contundente.",
     "combinaciones": ["Amagar", "Combate Cercano", "Esquivar Atacando", "Golpe Experto", "Golpe de Gracia", "Reposicionarse", "Tentar"]},
    {"nombre":"Golpe de Gracia","costo":4,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Al derrotar un enemigo: chequeo de Apariencia gastando la próxima acción. Según éxitos: 2=+1RE, 3=+1RE extra, 4=+1RE extra, 5=+2RE extra. Máx 3 veces/día.",
     "combinaciones": ["Amagar", "Ataque del Héroe", "Buscar Debilidad", "Cambio de Agarre", "Carga Temeraria", "Combate Cercano", "Contraatacar", "Desgarrar", "Dos Armas", "Empalar", "Esquivar Atacando", "Golpe Bestial", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe Experto", "Half Swording", "Puntos Débiles", "Salto", "Tentar"]},
    {"nombre":"Golpe Experto","costo":4,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Si el daño de dados es menor a la mitad del máximo posible, puede usarse la mitad del máximo en su lugar.",
     "combinaciones": ["Amagar", "Ataque Feral", "Ataque del Héroe", "Ataque Preciso", "Buscar Debilidad", "Carga Experta", "Combate Cercano", "Contraatacar", "Desgarrar", "Dos Armas", "Empalar", "Esquivar Atacando", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe de Gracia", "Half Swording", "Incapacitar", "Puntos Débiles", "Reposicionarse", "Salto", "Tentar"]},
    {"nombre":"Golpe Sucio","costo":3,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1],
     "desc": "+3 al Ataque. Daño = Fuerza/2+3, sin armadura ni Tabla de Heridas. No puede usarse dos veces seguidas contra el mismo enemigo.",
     "combinaciones": ["Amagar", "Ataque Feral", "Ataque Rápido", "Ataque Rápido con Armas Cortas", "Ataque Rápido sin Armas", "Combate Cercano", "Contraatacar", "Desequilibrar", "Esquivar Atacando", "Reposicionarse", "Tentar"]},
    {"nombre":"Half Swording","costo":3,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_PESADA2],
     "desc": "Agarra la hoja del arma con una o dos manos para golpear con pomo, guarda o punta. Daño Contundente o Punzante con -1 daño. Requiere ambas manos.",
     "combinaciones": ["Amagar", "Ataque Feral", "Carga Temeraria", "Contraatacar", "Desestabilizar", "Empalar", "Esquivar Atacando", "Golpe Bestial", "Golpe Experto", "Golpe de Gracia", "Golpe Sucio", "Tentar"]},
    {"nombre":"Incapacitar","costo":3,"carac":"Agilidad/Fuerza","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_PESADA1,ARMA_PESADA2,ARMA_CSA],
     "desc": "-3 al Ataque (ya incluye modificador por localización). Si tiene éxito: daño normal y el objetivo no puede trasladarse libremente por 2 turnos. Máx una vez/enemigo/escena.",
     "combinaciones": ["Buscar Debilidad", "Desgarrar", "Disparo Crítico", "Esquivar Atacando", "Golpe Crítico", "Golpe Experto", "Lanzar", "Puntos Débiles", "Reposicionarse", "Tiro Certero"]},
    {"nombre":"Lanzar Arma Arrojadiza","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARROJ]},
    {"nombre":"Mantener a Distancia","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ASTA,ARMA_FILO,ARMA_PESADA1],
     "desc": "Ataque satisfactorio: daño normal y el objetivo obtiene -3 al próximo ataque hacia el personaje.",
     "combinaciones": ["Amagar", "Ataque Rápido"]},
    {"nombre":"Múltiples Dagas","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARROJ],
     "desc": "Tercera acción para arrojar una daga/cuchillo con -3. Máx 6 metros.",
     "combinaciones": ["Tiro Certero", "Lanzar"]},
    {"nombre":"Múltiples Enemigos","costo":4,"carac":"Fuerza","tipo":"ataque",
     "armas":[ARMA_ASTA,ARMA_PESADA2],
     "desc": "Un golpe poderoso que puede alcanzar a dos enemigos cercanos. El segundo ataque tiene -3.",
     "combinaciones": ["Ataque Feral", "Cambio de Agarre", "Golpe Bestial"]},
    {"nombre":"Puntos Débiles","costo":3,"carac":"Prom. Agilidad/Percepción","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Reduce 1 Nivel la armadura del objetivo en ese golpe.",
     "combinaciones": ["Amagar", "Ataque Feral", "Ataque Preciso", "Ataque del Héroe", "Ataque Sorpresa", "Buscar Debilidad", "Contraatacar", "Esquivar Atacando", "Golpe Crítico", "Golpe Experto", "Golpe de Gracia", "Incapacitar", "Reposicionarse", "Tentar"]},
    {"nombre":"Reposicionarse","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ASTA,ARMA_CSA,ARMA_FILO,ARMA_PESADA1],
     "desc": "Al ser atacado, defiende y si tiene éxito ataca. Si el ataque es satisfactorio puede moverse 1 traslado (6 metros). Pierde una acción del próximo turno (salvo gaste 1RE).",
     "combinaciones": ["Amagar", "Ataque Preciso", "Desgarrar", "Desequilibrar", "Esquivar Atacando", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe Experto", "Golpe de Gracia", "Golpe Sucio", "Incapacitar", "Puntos Débiles", "Tentar"]},
    {"nombre":"Salto","costo":4,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Salta sobre el enemigo. Si tiene éxito puede combinar con otras maestrías.",
     "combinaciones": ["Ataque del Héroe", "Ataque Feral", "Empalar", "Golpe Bestial", "Golpe Crítico", "Golpe Experto", "Golpe de Gracia"]},
    {"nombre":"Tentar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1],
     "desc": "Al ser atacado, defiende con -2 y si tiene éxito ataca con +Int/2 al Ataque. Pierde una acción del próximo turno. Máx 3 veces/enemigo.",
     "combinaciones": ["Agarrar", "Combate Cercano", "Controlar", "Desgarrar", "Dos Armas", "Esquivar Atacando", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe de Gracia", "Golpe Experto", "Golpe Sucio", "Half Swording", "Puntos Débiles", "Reposicionarse", "Tropezar"]},
    {"nombre":"Tiro Rápido","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_ARCO],
     "desc": "Tercera acción para disparar con arco, con -3.",
     "combinaciones": ["Arquería Ecuestre"]},
    {"nombre":"Tiro Certero","costo":3,"carac":"Prom. Agilidad/Percepción","tipo":"ataque",
     "armas":[ARMA_ARCO,ARMA_ARROJ],
     "desc": "+3 Ataque O +3 daño en ataque a distancia. A elegir antes de la tirada.",
     "combinaciones": ["Arquería Ecuestre", "Ataque Sorpresa", "Disparo Cercano", "Disparo Crítico", "Incapacitar", "Lanzar", "Múltiples Dagas"]},
    {"nombre":"Tropezar","costo":3,"carac":"Agilidad","tipo":"ataque",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1]},
    # ── DEFENSA ──
    {"nombre":"Absorber Golpe","costo":3,"carac":"Fuerza","tipo":"defensa",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Si ataque satisfactorio el objetivo debe superar un chequeo de Agilidad o cae al suelo.",
     "combinaciones": ["Amagar", "Contraatacar", "Esquivar Atacando", "Tentar"]},
    {"nombre":"Cambio de Agarre","costo":3,"carac":"Agilidad/Fuerza","tipo":"defensa",
     "armas":[ARMA_PESADA2],
     "desc": "Cambia posición de manos en arma Pesada de dos Manos: quita el modificador negativo de Defensa pero -1 daño.",
     "combinaciones": ["Ataque Feral", "Carga Temeraria", "Desestabilizar", "Golpe de Gracia", "Half Swording"]},
    {"nombre":"Defender Aliado","costo":4,"carac":"Agilidad","tipo":"defensa",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Al ser atacado un aliado cercano, puede interponerse para defender.",
     "combinaciones": ["Absorber Golpe", "Defensa Infranqueable", "Dos Armas", "Muro de Acero", "Provocar"]},
    {"nombre":"Defensa Agresiva","costo":3,"carac":"Fuerza","tipo":"defensa",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_ASTA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Posición defensiva que contraataca al bloquear.",
     "combinaciones": ["Absorber Golpe", "Defender Aliado", "Dos Armas", "Esquivar Atacando", "Muro de Acero"]},
    {"nombre":"Defensa Infranqueable","costo":4,"carac":"Agilidad","tipo":"defensa",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_ASTA,ARMA_PESADA1,ARMA_PESADA2],
     "desc": "Defensa total que hace casi imposible el golpe.",
     "combinaciones": ["Absorber Golpe", "Defender Aliado", "Muro de Acero"]},
    {"nombre":"Dos Armas","costo":4,"carac":"Agilidad/Fuerza","tipo":"defensa",
     "armas":[ARMA_FILO,ARMA_PESADA1],
     "desc": "Reduce el penalizador de combate con dos armas de -6 a -3 por arma. Puede atacar con ambas en la misma acción o en acciones separadas.",
     "combinaciones": ["Ataque Feral", "Contraatacar", "Desestabilizar", "Desgarrar", "Esquivar Atacando", "Golpe de Gracia", "Tentar"]},
    {"nombre":"Esquivar Atacando","costo":3,"carac":"Agilidad","tipo":"defensa",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1],
     "desc": "Al ser atacado cuerpo a cuerpo, defiende con Esquivar y si tiene éxito ataca con +3. Pierde una acción del próximo turno.",
     "combinaciones": ["Agarrar", "Amagar", "Ataque Preciso", "Combate Cercano", "Controlar", "Desgarrar", "Dos Armas", "Golpe Crítico", "Golpe Crítico sin Armas", "Golpe Experto", "Golpe de Gracia", "Golpe Sucio", "Half Swording", "Incapacitar", "Puntos Débiles", "Reposicionarse", "Tentar", "Tropezar"]},
    {"nombre":"Muro de Acero","costo":4,"carac":"Fuerza","tipo":"defensa",
     "armas":[ARMA_ESCUDO,ARMA_FILO,ARMA_PESADA2],
     "desc": "Defensa casi absoluta sacrificando el ataque.",
     "combinaciones": ["Absorber Golpe", "Defender Aliado", "Defensa Infranqueable"]},
    {"nombre":"Provocar","costo":4,"carac":"Agilidad","tipo":"defensa",
     "armas":[ARMA_FILO,ARMA_ASTA,ARMA_CSA,ARMA_PESADA1,ARMA_PESADA2,ARMA_ESCUDO]},
]



# ── RELIGIONES Y BENDICIONES ─────────────────────────────────────────────────
RELIGIONES = {
    "Dios Único": {
        "descripcion": "La fe más extendida del continente. Un solo dios todopoderoso.",
        "dioses": ["Dios Único"],
    },
    "Dios Blanco": {
        "descripcion": "Deidad de la luz, la sanación y la protección.",
        "dioses": ["Dios Blanco"],
    },
    "Dioses de Ceotenth": {
        "descripcion": "Panteón ceotano con dioses de la naturaleza, la guerra y el honor.",
        "dioses": ["Iverna","Aerys","Holtreinn","Yogf"],
    },
    "Dioses de Gemiland": {
        "descripcion": "Dioses guerreros del norte. Valoran el combate y la muerte gloriosa.",
        "dioses": ["Blodgur","Ors"],
    },
    "Dioses de Snoteikan": {
        "descripcion": "Panteón snoteikano. Dioses del mar, la tormenta y la montaña.",
        "dioses": ["Blodgur","Aerys","Hugrr"],
    },
    "Dioses del Este": {
        "descripcion": "Dioses misteriosos de las tierras orientales.",
        "dioses": ["Ors","Hugrr"],
    },
    "Multure": {
        "descripcion": "El dios de la muerte y lo desconocido, poco conocido y temido.",
        "dioses": ["Multure"],
    },
    "Valathea": {
        "descripcion": "Diosa de la vida, la naturaleza y la fertilidad.",
        "dioses": ["Valathea"],
    },
}


# Religiones disponibles por pueblo (según el manual)
RELIGIONES_PUEBLO = {
    "Antiriano":   ["Dios Único"],
    "Athrian":     ["Dios Blanco"],
    "Ceotano":     ["Dioses de Ceotenth", "Dios Único"],
    "Gemilanés":   ["Dioses de Gemiland"],
    "Gragdaraz":   ["Dioses del Este", "Dios Único", "Dios Blanco"],
    "Haerviliano": ["Dios Único"],
    "Montañés":    ["Dios Único", "Dioses de Ceotenth"],
    "Ninniel":     ["Dios Único", "Dioses de Ceotenth"],
    "Snoteikano":  ["Dioses de Snoteikan"],
}

# Bendiciones por nivel de Rezo
BENDICIONES_POR_NIVEL = {5:1, 6:1, 7:2, 8:3, 9:4, 10:5, 11:6}

BENDICIONES = [
    # ── UNIVERSALES (todas las religiones) ──────────────────────────────────
    {
        "id": "fe_en_dios", "nombre": "Fe en [Tu Dios]",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "todas",
        "descripcion": "El personaje obtiene +2 RE durante una escena. Estos puntos se pierden al finalizar la escena y no se recuperan una vez gastados. No puede sumarse a la RE adquirida con Rezar. Solo puede realizarse con éxito una vez por escena.",
    },
    {
        "id": "inspiracion_divina", "nombre": "Inspiración Divina",
        "costo_rezo": 2, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "todas",
        "descripcion": "El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica a elección, y los 20 en esa tirada no restan éxitos. Debe decidirse antes de ver el resultado. Con Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. El efecto puede usarse una única vez durante la bendición. No afecta tiradas de Ataque, Defensa, Rezo o Magia.",
    },
    {
        "id": "proteccion_del_fiel", "nombre": "Protección del Fiel",
        "costo_rezo": "1 o 2", "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "todas",
        "descripcion": "El objetivo puede repetir una tirada en la Tabla de Heridas y quedarse con el mejor resultado; puede gastar 1 RE para anular ambas tiradas. Este efecto puede usarse una única vez, y la bendición termina. Costo 1: solo el propio personaje. Costo 2: un aliado de Fe 3+ a 12 metros.",
    },
    # ── DIOS ÚNICO ──────────────────────────────────────────────────────────
    {
        "id": "ataque_bendito", "nombre": "Ataque Bendito",
        "costo_rezo": 2, "duracion": "Una escena",
        "preparacion": "Acción de combate",
        "religion": "Dios Único",
        "descripcion": "El personaje realiza una tirada de Rezo y obtiene tantos Dados Benditos como éxitos. Luego de atacar con éxito a una Criatura Fantástica o Dragón, puede sumar hasta 2 Dados Benditos a la tirada de daño: +1d6 por dado. Solo puede realizarse una vez por escena.",
    },
    {
        "id": "dificultar_hechizo", "nombre": "Dificultar Hechizo",
        "costo_rezo": 1, "duracion": "Instantánea",
        "preparacion": "Acción de Interrupción",
        "religion": "Dios Único",
        "descripcion": "Al ver a un mago declarar un hechizo, realiza tirada de Rezo de 2 éxitos para aumentar en +4 la Dificultad de la tirada de Magia del objetivo. El mago debe estar visible y a máximo 12 metros. Solo una vez por Ronda Completa.",
    },
    {
        "id": "proteccion_oscuridad", "nombre": "Protección contra la Oscuridad",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dios Único",
        "descripcion": "El personaje obtiene una de estas bendiciones adicionales (superando el máximo): Protección contra la Magia o Protección contra la Oscuridad. También adquiere Detectar Maldición y Exorcizar.",
    },
    # ── DIOS BLANCO ─────────────────────────────────────────────────────────
    {
        "id": "armadura_divina", "nombre": "Armadura Divina",
        "costo_rezo": 2, "duracion": "Instantánea",
        "preparacion": "Acción de Interrupción",
        "religion": "Dios Blanco",
        "descripcion": "Al recibir daño, realiza tirada de Rezo: 1 éxito=anula 3pts, 2 éxitos=5pts, 3 éxitos=10pts, 4+ éxitos=15pts de daño (luego de armadura). Consume la próxima acción. No funciona si fue tomado por sorpresa.",
    },
    {
        "id": "bendicion_tranquilidad", "nombre": "Bendición de la Tranquilidad",
        "costo_rezo": 2, "duracion": "Una escena",
        "preparacion": "5 minutos (no en combate)",
        "religion": "Dios Blanco",
        "descripcion": "El personaje y hasta 4 aliados en 6 metros recuperan 1d6+2 PV y obtienen +1 a Leer y Escribir, Herrería, Cocinar, Hierbas y Pociones y Manualidades. Un aliado de Fe 4-5 puede intentar recuperar 1 RE con un chequeo.",
    },
    {
        "id": "curacion_dios_blanco", "nombre": "Curación del Dios Blanco",
        "costo_rezo": "2-4", "duracion": "Ver descripción",
        "preparacion": "Instantánea",
        "religion": "Dios Blanco",
        "descripcion": "Cura al objetivo. Costo 2: el propio personaje. Costo 3: el personaje y sus aliados. Costo 4: el personaje y hasta 4 aliados de Fe 2+ en 6 metros. La cantidad de PV curados depende de los éxitos en la tirada de Rezo.",
    },
    {
        "id": "fe_dios_blanco", "nombre": "Fe en el Dios Blanco",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dios Blanco",
        "descripcion": "+1 a todas las tiradas de Defensa cuerpo a cuerpo. Los ataques a distancia hacia el personaje obtienen -1. Puede repetir una tirada de Defensa sin gastar RE.",
    },
    {
        "id": "proteccion_dios_blanco", "nombre": "Protección del Dios Blanco",
        "costo_rezo": "1-2", "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dios Blanco",
        "descripcion": "El objetivo puede repetir una tirada en la Tabla de Heridas. Puede gastar 1 RE para anular ambas. Efecto único. Costo 1: el propio personaje. Costo 2: aliado de Fe 3+ a 12 metros.",
    },
    {
        "id": "santidad_batalla", "nombre": "Santidad en la Batalla",
        "costo_rezo": 2, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dios Blanco",
        "descripcion": "+1 Ataque y +1 Defensa contra Criaturas Fantásticas y Dragones, +1 a chequeos de Coraje al enfrentarlas. Reduce 1 Nivel la armadura de estas criaturas. El rezador puede gastar 1 RE para +2 daño o +3 Defensa contra ellas por una ronda.",
    },
    # ── DIOSES DE CEOTENTH ───────────────────────────────────────────────────
    {
        "id": "fe_iverna", "nombre": "Fe en Iverna",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dioses de Ceotenth",
        "descripcion": "+2 RE durante una escena. Estos puntos se pierden al finalizar y no se recuperan. Solo puede realizarse con éxito una vez por escena.",
    },
    {
        "id": "escudo_iverna", "nombre": "Escudo de Iverna",
        "costo_rezo": 2, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dioses de Ceotenth",
        "descripcion": "+2 Defensa Pasiva y armadura Nivel II contra daño mágico. Con Fe 5 la protección pasa a Nivel III y +1 a chequeos de Coraje contra efectos mágicos.",
    },
    {
        "id": "santuario_aerys", "nombre": "Santuario de Aerys",
        "costo_rezo": 3, "duracion": "Ver descripción",
        "preparacion": "Media hora",
        "religion": "Dioses de Ceotenth",
        "descripcion": "Bendice un área de hasta una casa de tamaño razonable. Toda persona de Fe 2+ dentro obtiene +1 a Medicina, Hierbas y Pociones, Supervivencia y Percepción, y puede gastar 1 RE o 1 PR para recuperar 2d6 PV instantáneamente (una vez por día).",
    },
    {
        "id": "abrazo_mar", "nombre": "Abrazo del Mar",
        "costo_rezo": "1-2", "duracion": "Ver descripción",
        "preparacion": "Instantánea o ritual (10 min)",
        "religion": "Dioses de Ceotenth",
        "descripcion": "+3 a Atletismo para nadar, los 20 no restan éxitos. Con Fe 4-5 en dioses de Snoteikan: mientras esté en agua natural, +2 RE por escena. Como ritual: costo 1 PR, duración 1 día.",
    },
    {
        "id": "fuego_sagrado", "nombre": "Fuego Sagrado",
        "costo_rezo": 2, "duracion": "Rondas (igual a éxitos, mín 2)",
        "preparacion": "Instantánea",
        "religion": "Dioses de Ceotenth",
        "descripcion": "El personaje ungue su arma cuerpo a cuerpo con aceite sagrado. El arma realiza +2 daño de fuego. Requiere una pequeña cantidad de aceite especial.",
    },
    # ── DIOSES DE GEMILAND / SNOTEIKAN ──────────────────────────────────────
    {
        "id": "fe_blodgur", "nombre": "Fe en Blodgur",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dioses de Gemiland",
        "descripcion": "+2 RE durante una escena. Solo una vez por escena. Estos puntos se pierden al finalizar.",
    },
    {
        "id": "furia_blodgur", "nombre": "Furia de Blodgur",
        "costo_rezo": "1-2", "duracion": "Una escena (efecto único)",
        "preparacion": "Instantánea",
        "religion": "Dioses de Gemiland",
        "descripcion": "Costo 1: el propio personaje obtiene +3 daño en un ataque con Agilidad. Costo 2: aliado de Fe 2+ en 6 metros. El efecto se usa una única vez y la bendición termina.",
    },
    {
        "id": "muerte_gloriosa", "nombre": "Muerte Gloriosa",
        "costo_rezo": "1-2", "duracion": "3 rondas (o escena con Fe 4-5)",
        "preparacion": "Una acción antes de caer",
        "religion": "Dioses de Gemiland",
        "descripcion": "Si el personaje llega a 0 PV, hasta 5 aliados en 20 metros obtienen +3 Ataque y +1 daño cuerpo a cuerpo por 3 rondas. Con Fe 4-5 snoteikana, dura toda la escena. Costo 2 si se realiza en el mismo momento de caer.",
    },
    {
        "id": "cazador_bendito", "nombre": "Cazador Bendito",
        "costo_rezo": "1-2", "duracion": "Una escena (efecto único)",
        "preparacion": "Instantánea",
        "religion": "Dioses de Snoteikan",
        "descripcion": "El objetivo suma +3 daño a un ataque con arma a distancia o cuerpo a cuerpo con Agilidad. El efecto se usa una única vez. Costo 1: el propio personaje. Costo 2: aliado de Fe 2+ en 6 metros.",
    },
    {
        "id": "luz_bendita", "nombre": "Luz Bendita",
        "costo_rezo": 2, "duracion": "Rondas (igual a éxitos en Rezo)",
        "preparacion": "Instantánea",
        "religion": "Dioses de Snoteikan",
        "descripcion": "Reduce 1 Nivel la armadura en todo ataque realizado con armas a Criaturas Fantásticas y Dragones. Afecta al objetivo elegido.",
    },
    {
        "id": "guia_luna", "nombre": "Guía de la Luna",
        "costo_rezo": "1-3", "duracion": "Ver descripción (solo de noche, al aire libre)",
        "preparacion": "Instantánea",
        "religion": "Dioses de Snoteikan",
        "descripcion": "Los objetivos no reciben penalizadores al Ataque en ambientes con poca luz. Costo 1: el propio personaje. Costo 2: un aliado de Fe 3+ en 6 metros. Costo 3: el personaje y hasta 4 aliados de Fe 2+ en 12 metros. Solo de noche y al aire libre.",
    },
    # ── DIOSES DEL ESTE ─────────────────────────────────────────────────────
    {
        "id": "fe_ors", "nombre": "Fe en Ors/Yogf",
        "costo_rezo": 1, "duracion": "Una escena",
        "preparacion": "Instantánea",
        "religion": "Dioses del Este",
        "descripcion": "+2 RE durante una escena. Estos puntos se pierden al finalizar y no se recuperan. Solo una vez por escena.",
    },
    {
        "id": "proteccion_tierra", "nombre": "Protección de la Tierra",
        "costo_rezo": 2, "duracion": "Rondas (igual a éxitos en Rezo)",
        "preparacion": "Instantánea",
        "religion": "Dioses del Este",
        "descripcion": "+2 Defensa Pasiva y armadura Nivel II contra daño mágico. Con Fe 5 pasa a Nivel III y +1 a chequeos de Coraje contra efectos de hechizos.",
    },
]

DESC_MAESTRIAS = {'Agarrar': {'desc': 'Obtiene -3 al Ataque opcional. Si supera la Defensa, gana el primer chequeo de Fuerza para agarrar. El objetivo agarrado: -6 Ataque y -3 Defensa.', 'combinaciones': ['Amagar', 'Combate Cercano', 'Contraatacar', 'Esquivar Atacando', 'Tentar']}, 'Amagar': {'desc': '+3 al Ataque cuerpo a cuerpo al cambiar la dirección del golpe a último momento. Máx 3 veces/enemigo.', 'combinaciones': ['Ataque Preciso', 'Ataque Sorpresa', 'Buscar Debilidad', 'Carga Experta', 'Combate Cercano', 'Desgarrar', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Half Swording', 'Puntos Débiles', 'Reposicionarse', 'Salto', 'Tentar', 'Tropezar']}, 'Arquería Ecuestre': {'desc': 'Sin penalizadores por atacar con arco a caballo. Los ataques se realizan en las mismas acciones de traslado.', 'combinaciones': ['Tiro Certero', 'Tiro Rápido']}, 'Ataque del Héroe': {'desc': '+1 daño al atacar. Hasta 3 veces/escena: gasta 1RE para +1d6 daño y reducir 1 Nivel de armadura en ese golpe.', 'combinaciones': ['Ataque Feral', 'Ataque Preciso', 'Ataque Rápido', 'Cambio de Agarre', 'Carga Temeraria', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Desestabilizar', 'Dos Armas', 'Empalar', 'Golpe Bestial', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Half Swording', 'Múltiples Enemigos', 'Salto']}, 'Ataque Feral': {'desc': 'Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (6-8:+1, 9-10:+2, 11:+3). Si d20 > 17: +1 extra. Una vez/día puede derrotar automáticamente a un Enemigo Secundario.', 'combinaciones': ['Ataque del Héroe', 'Ataque Rápido', 'Cambio de Agarre', 'Carga Temeraria', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Desestabilizar', 'Dos Armas', 'Empalar', 'Golpe Bestial', 'Golpe Crítico', 'Golpe Experto', 'Golpe Sucio', 'Half Swording', 'Múltiples Enemigos', 'Salto']}, 'Ataque Preciso': {'desc': 'Si d20 > 15 y ataque satisfactorio: +daño según Agilidad (6-8:+1, 9-10:+2, 11:+3). Si d20 > 17: +1 extra. Una vez/día puede derrotar automáticamente a un Enemigo Secundario.', 'combinaciones': ['Amagar', 'Ataque del Héroe', 'Ataque Rápido', 'Ataque Rápido con Armas Cortas', 'Ataque Sorpresa', 'Buscar Debilidad', 'Cambio de Agarre', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Desestabilizar', 'Dos Armas', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Experto', 'Puntos Débiles', 'Reposicionarse', 'Salto', 'Tentar']}, 'Ataque Rápido': {'desc': 'Tercera acción para atacar con -3. Solo en el propio turno luego de la 1ª o 2ª acción.', 'combinaciones': ['Ataque Feral', 'Ataque Preciso', 'Golpe Sucio', 'Golpe Crítico', 'Mantener a Distancia']}, 'Ataque Rápido con Armas Cortas': {'desc': 'Tercera acción para atacar con arma corta sin penalizador. Solo en el propio turno.', 'combinaciones': ['Ataque Preciso', 'Combate Cercano', 'Desgarrar', 'Golpe Crítico', 'Golpe Sucio']}, 'Ataque Rápido sin Armas': {'desc': 'Tercera acción para atacar con Combate sin Armas sin penalizador. Solo en el propio turno.', 'combinaciones': ['Ataque Feral', 'Ataque Preciso', 'Combate Cercano', 'Desequilibrar', 'Golpe Sucio']}, 'Ataque Sorpresa': {'desc': 'Si ataca a enemigo que no actuó o no lo detectó: +3 Ataque y +1d6 daño. Solo una vez/escena.', 'combinaciones': ['Amagar', 'Ataque del Héroe', 'Ataque Preciso', 'Combate Cercano', 'Golpe Crítico', 'Lanzar', 'Puntos Débiles', 'Tiro Certero']}, 'Buscar Debilidad': {'desc': 'Pierde una acción para estudiar al enemigo. Al atacar: gasta hasta 4 RE para +2 Ataque c/u. Daño extra según Int (6-7:+2, 8-9:+3, 10-11:+4). Máx 3 veces/enemigo.', 'combinaciones': ['Amagar', 'Ataque del Héroe', 'Ataque Preciso', 'Desgarrar', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia', 'Incapacitar', 'Puntos Débiles']}, 'Carga Experta': {'desc': '+1 daño al cargar a caballo. Permite combinar otras maestrías durante una Carga y combinar reducciones de armadura.', 'combinaciones': ['Amagar', 'Ataque del Héroe', 'Empalar', 'Golpe Crítico', 'Golpe Experto']}, 'Carga Temeraria': {'desc': 'Corre hacia el enemigo: +1 Ataque, +2 daño. Carga Feral: +3 Ataque, +3 daño y puede empujar, pero -3 Defensa hasta el próximo turno.', 'combinaciones': ['Ataque Feral', 'Cambio de Agarre', 'Desestabilizar', 'Golpe de Gracia', 'Half Swording']}, 'Combate Cercano': {'desc': 'Cuchillos, dagas, estiletes, kukri y katar obtienen +1 daño. Combate sin Armas pasa a Alcance 1.', 'combinaciones': ['Agarrar', 'Amagar', 'Ataque Preciso', 'Ataque Rápido con Armas Cortas', 'Ataque Rápido sin Armas', 'Ataque Sorpresa', 'Desequilibrar', 'Desgarrar', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Sucio', 'Reposicionarse']}, 'Contraatacar': {'desc': 'Al ser atacado cuerpo a cuerpo: defiende normalmente y si tiene éxito puede atacar. Pierde una acción del próximo turno. Máx 2 veces antes del próximo turno.', 'combinaciones': ['Ataque Feral', 'Ataque del Héroe', 'Ataque Preciso', 'Cambio de Agarre', 'Controlar', 'Desestabilizar', 'Desequilibrar', 'Desgarrar', 'Dos Armas', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Half Swording', 'Puntos Débiles', 'Tropezar']}, 'Controlar': {'desc': 'Si ataque satisfactorio: el objetivo debe repetir su próxima tirada de Ataque/Defensa si d20 > 5 y quedarse con el peor resultado. Puede usarse para desarmar.', 'combinaciones': ['Amagar', 'Contraatacar', 'Dos Armas', 'Esquivar Atacando', 'Tentar']}, 'Defender Aliado': {'desc': 'Al ser atacado un aliado cercano, puede interponerse para defenderlo.', 'combinaciones': ['Absorber Golpe', 'Defensa Agresiva', 'Defensa Infranqueable', 'Dos Armas', 'Muro de Acero', 'Provocar']}, 'Defensa Agresiva': {'desc': 'Postura defensiva que permite contraatacar al bloquear un golpe.', 'combinaciones': ['Absorber Golpe', 'Defender Aliado', 'Dos Armas', 'Muro de Acero']}, 'Defensa Infranqueable': {'desc': 'Defensa total que hace casi imposible penetrar la guardia.', 'combinaciones': ['Absorber Golpe', 'Defender Aliado', 'Muro de Acero']}, 'Desequilibrar': {'desc': 'Golpe que no hace daño pero el objetivo pierde una acción del próximo turno. Si d20 > 15: tampoco puede usar RE hasta fin de su turno. Máx una vez/enemigo.', 'combinaciones': ['Amagar', 'Ataque Rápido sin Armas', 'Combate Cercano', 'Contraatacar', 'Esquivar Atacando', 'Golpe Sucio', 'Reposicionarse']}, 'Desestabilizar': {'desc': 'Ataque normal que da -3 al próximo Ataque del objetivo antes de fin de su turno. No acumulable. Máx 3 veces/enemigo.', 'combinaciones': ['Ataque Feral', 'Ataque del Héroe', 'Cambio de Agarre', 'Carga Temeraria', 'Combate Cercano', 'Contraatacar', 'Desequilibrar', 'Dos Armas', 'Golpe Bestial', 'Half Swording']}, 'Desgarrar': {'desc': 'Al atacar con éxito: +1d6-2 daño adicional (mín 1) sin contar armadura ni Tabla de Heridas.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Ataque Preciso', 'Ataque Rápido con Armas Cortas', 'Buscar Debilidad', 'Contraatacar', 'Dos Armas', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia', 'Incapacitar', 'Puntos Débiles', 'Reposicionarse', 'Tentar']}, 'Destrozar': {'desc': 'Mientras mantiene un Agarre: daño = Fuerza/2, sin armadura. El agarre no se rompe.', 'combinaciones': ['Ninguna']}, 'Disparo Cercano': {'desc': 'Sin penalizadores al atacar con arco en combate cuerpo a cuerpo contra ti.', 'combinaciones': ['Doble Flecha', 'Tiro Certero']}, 'Disparo Crítico': {'desc': 'Con una acción de preparación: -1 al penalizador por localización y +1d6 daño. Solo dentro del Alcance. Máx una vez/enemigo.', 'combinaciones': ['Incapacitar', 'Tiro Certero']}, 'Doble Flecha': {'desc': 'Dispara dos flechas en una acción (-6 Ataque a corta distancia). Con 3+ éxitos golpean las dos, contando como dos golpes independientes.', 'combinaciones': ['Tiro Cercano']}, 'Dos Armas': {'desc': 'Reduce el penalizador de combate con dos armas de -6 a -3. Puede usarse como Maestría de Defensa contra otro usuario de Dos Armas.', 'combinaciones': ['Ataque Feral', 'Contraatacar', 'Desestabilizar', 'Desgarrar', 'Esquivar Atacando', 'Golpe de Gracia', 'Tentar']}, 'Empalar': {'desc': 'Ataque Punzante cuerpo a cuerpo: si resulta en Tabla de Heridas, el objetivo debe superar Fuerza o recibe 1d6+2 daño extra sin armadura.', 'combinaciones': ['Ataque Feral', 'Ataque del Héroe', 'Cambio de Agarre', 'Carga Experta', 'Golpe Bestial', 'Golpe Experto', 'Golpe de Gracia', 'Salto']}, 'Esquivar Atacando': {'desc': 'Al ser atacado cuerpo a cuerpo: defiende con Esquivar y si tiene éxito ataca con +3. Pierde una acción del próximo turno. Máx 2 veces antes del próximo turno.', 'combinaciones': ['Agarrar', 'Amagar', 'Ataque Preciso', 'Combate Cercano', 'Controlar', 'Desgarrar', 'Dos Armas', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Half Swording', 'Incapacitar', 'Puntos Débiles', 'Reposicionarse', 'Tentar', 'Tropezar']}, 'Golpe Bestial': {'desc': '-3 Ataque. Si satisfactorio: +2 daño y reduce 1 Nivel de armadura. No a caballo ni dos veces en el mismo turno. Si es atacado con Maestría de Interrupción: -3 Defensa.', 'combinaciones': ['Ataque Feral', 'Ataque del Héroe', 'Desestabilizar', 'Empalar', 'Golpe de Gracia', 'Half Swording', 'Múltiples Enemigos']}, 'Golpe Crítico': {'desc': 'Si d20 > 15 y ataque satisfactorio: +1d6 al daño realizado.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Ataque del Héroe', 'Ataque Preciso', 'Ataque Rápido', 'Ataque Rápido con Armas Cortas', 'Ataque Sorpresa', 'Buscar Debilidad', 'Carga Experta', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Dos Armas', 'Esquivar Atacando', 'Golpe Experto', 'Golpe de Gracia', 'Incapacitar', 'Puntos Débiles', 'Reposicionarse', 'Salto', 'Tentar']}, 'Golpe Crítico sin Armas': {'desc': 'Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (6-8:+1, 9-10:+2, 11:+3). Solo contra zonas sin armadura con daño Contundente.', 'combinaciones': ['Amagar', 'Combate Cercano', 'Esquivar Atacando', 'Golpe Experto', 'Golpe de Gracia', 'Reposicionarse', 'Tentar']}, 'Golpe de Gracia': {'desc': 'Al derrotar un enemigo con un gesto dramático: chequeo de Apariencia para recuperar RE extra. Según éxitos: 2=+1RE, 3=+1RE extra, 4=+1RE extra, 5+=+2RE extra. Máx 3/día.', 'combinaciones': ['Amagar', 'Ataque del Héroe', 'Buscar Debilidad', 'Cambio de Agarre', 'Carga Temeraria', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Dos Armas', 'Empalar', 'Esquivar Atacando', 'Golpe Bestial', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe Experto', 'Half Swording', 'Puntos Débiles', 'Salto', 'Tentar']}, 'Golpe Experto': {'desc': 'Si el daño de dados es menor a la mitad del máximo posible, puede reemplazarse por ese valor. Luego se suman todos los modificadores normalmente.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Ataque del Héroe', 'Ataque Preciso', 'Buscar Debilidad', 'Carga Experta', 'Combate Cercano', 'Contraatacar', 'Desgarrar', 'Dos Armas', 'Empalar', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe de Gracia', 'Half Swording', 'Incapacitar', 'Puntos Débiles', 'Reposicionarse', 'Salto', 'Tentar']}, 'Golpe Sucio': {'desc': '+3 al Ataque. Daño = Fuerza/2+3, sin armadura ni Tabla de Heridas. No puede usarse dos veces seguidas contra el mismo enemigo.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Ataque Rápido', 'Ataque Rápido con Armas Cortas', 'Ataque Rápido sin Armas', 'Combate Cercano', 'Contraatacar', 'Desequilibrar', 'Esquivar Atacando', 'Reposicionarse', 'Tentar']}, 'Half Swording': {'desc': 'Agarra la hoja del arma para golpear con pomo/guarda/punta. Daño Contundente o Punzante con -1 daño. Requiere ambas manos.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Carga Temeraria', 'Contraatacar', 'Desestabilizar', 'Empalar', 'Esquivar Atacando', 'Golpe Bestial', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Tentar']}, 'Incapacitar': {'desc': '-3 al Ataque (incluye mod. por localización). Si tiene éxito: daño normal y el objetivo no puede trasladarse libremente por 2 turnos. Máx una vez/enemigo/escena.', 'combinaciones': ['Buscar Debilidad', 'Desgarrar', 'Disparo Crítico', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Experto', 'Lanzar', 'Puntos Débiles', 'Reposicionarse', 'Tiro Certero']}, 'Lanzar': {'desc': '+3 daño O sin modificador negativo por localización en ataque a distancia a máx 6 metros. Cuchillos/dagas: hasta 2 veces/turno.', 'combinaciones': ['Ataque Sorpresa', 'Incapacitar', 'Múltiples Dagas', 'Tiro Certero']}, 'Mantener a Distancia': {'desc': 'Ataque satisfactorio: daño normal y el objetivo obtiene -3 al próximo ataque hacia el personaje. No acumulable.', 'combinaciones': ['Amagar', 'Ataque Rápido']}, 'Múltiples Dagas': {'desc': 'Tercera acción para arrojar una daga/cuchillo con -3 Ataque. Máx 6 metros.', 'combinaciones': ['Tiro Certero', 'Lanzar']}, 'Múltiples Enemigos': {'desc': 'Un golpe poderoso puede alcanzar a dos enemigos cercanos. El segundo ataque tiene -3. Si el primero falla, el segundo puede golpear igual.', 'combinaciones': ['Ataque Feral', 'Cambio de Agarre', 'Golpe Bestial']}, 'Muro de Acero': {'desc': 'Postura defensiva extrema que hace casi imposible penetrar la guardia, sacrificando el ataque.', 'combinaciones': ['Absorber Golpe', 'Defender Aliado', 'Defensa Infranqueable']}, 'Puntos Débiles': {'desc': 'Ataque a articulaciones y flancos: reduce 1 Nivel de armadura en ese golpe.', 'combinaciones': ['Amagar', 'Ataque Feral', 'Ataque Preciso', 'Ataque del Héroe', 'Ataque Sorpresa', 'Buscar Debilidad', 'Contraatacar', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia', 'Incapacitar', 'Reposicionarse', 'Tentar']}, 'Reposicionarse': {'desc': 'Al ser atacado: defiende y si tiene éxito puede atacar y moverse 1 traslado. Pierde una acción del próximo turno (salvo gaste 1RE). Máx 2 veces antes del próximo turno.', 'combinaciones': ['Amagar', 'Ataque Preciso', 'Desgarrar', 'Desequilibrar', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe Experto', 'Golpe de Gracia', 'Golpe Sucio', 'Incapacitar', 'Puntos Débiles', 'Tentar']}, 'Salto': {'desc': 'Salta sobre el enemigo para atacar con ventaja. Si el ataque tiene éxito puede combinarse con otras maestrías.', 'combinaciones': ['Ataque del Héroe', 'Ataque Feral', 'Empalar', 'Golpe Bestial', 'Golpe Crítico', 'Golpe Experto', 'Golpe de Gracia']}, 'Tentar': {'desc': 'Al ser atacado: defiende con -2 y si tiene éxito ataca con +Int/2 al Ataque. Pierde una acción del próximo turno. Máx 3 veces/enemigo.', 'combinaciones': ['Agarrar', 'Combate Cercano', 'Controlar', 'Desgarrar', 'Dos Armas', 'Esquivar Atacando', 'Golpe Crítico', 'Golpe Crítico sin Armas', 'Golpe de Gracia', 'Golpe Experto', 'Golpe Sucio', 'Half Swording', 'Puntos Débiles', 'Reposicionarse', 'Tropezar']}, 'Tiro Certero': {'desc': '+3 Ataque O +3 daño en ataque a distancia. Se decide antes de la tirada.', 'combinaciones': ['Arquería Ecuestre', 'Ataque Sorpresa', 'Disparo Cercano', 'Disparo Crítico', 'Incapacitar', 'Lanzar', 'Múltiples Dagas']}, 'Tiro Rápido': {'desc': 'Tercera acción para disparar con arco con -3. Solo en el propio turno.', 'combinaciones': ['Arquería Ecuestre']}, 'Tropezar': {'desc': 'Si el ataque satisfactorio: el objetivo debe superar un chequeo de Agilidad o cae al suelo.', 'combinaciones': ['Amagar', 'Contraatacar', 'Esquivar Atacando', 'Tentar']}, 'Absorber Golpe': {'desc': 'Usa el arma o escudo para absorber parte del daño de un golpe recibido.', 'combinaciones': ['Defender Aliado', 'Defensa Agresiva', 'Defensa Infranqueable', 'Dos Armas', 'Muro de Acero']}, 'Cambio de Agarre': {'desc': 'Cambia posición de manos en arma Pesada de dos Manos: quita el modificador negativo de Defensa pero -1 daño.', 'combinaciones': ['Ataque Feral', 'Carga Temeraria', 'Desestabilizar', 'Golpe de Gracia', 'Half Swording']}, 'Provocar': {'desc': 'Provoca al enemigo para que lo ataque, atrayendo su atención y creando una apertura.', 'combinaciones': ['Defender Aliado', 'Defensa Agresiva', 'Defensa Infranqueable', 'Dos Armas', 'Muro de Acero']}}

DESC_MAESTRIAS = {
  "Agarrar": {
    "desc": "Obtiene -3 al Ataque opcional. Si supera la Defensa, gana el primer chequeo de Fuerza para agarrar. El objetivo agarrado: -6 Ataque y -3 Defensa.",
    "combinaciones": [
      "Amagar",
      "Combate Cercano",
      "Contraatacar",
      "Esquivar Atacando",
      "Tentar"
    ]
  },
  "Amagar": {
    "desc": "+3 al Ataque al cambiar la dirección del golpe a último momento. Máx 3 veces por enemigo por escena.",
    "combinaciones": [
      "Ataque Preciso",
      "Ataque Sorpresa",
      "Buscar Debilidad",
      "Carga Experta",
      "Combate Cercano",
      "Desgarrar",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Half Swording",
      "Puntos Débiles",
      "Reposicionarse",
      "Salto",
      "Tentar",
      "Tropezar"
    ]
  },
  "Arquería Ecuestre": {
    "desc": "Sin penalizadores por atacar con arco a caballo. Los ataques se realizan en las mismas acciones de traslado.",
    "combinaciones": [
      "Tiro Certero",
      "Tiro Rápido"
    ]
  },
  "Ataque del Héroe": {
    "desc": "+1 daño al atacar. Hasta 3 veces por escena puede gastar 1 RE para +1d6 daño y reducir 1 Nivel de armadura en ese golpe.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque Preciso",
      "Ataque Rápido",
      "Cambio de Agarre",
      "Carga Temeraria",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Desestabilizar",
      "Dos Armas",
      "Empalar",
      "Golpe Bestial",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Half Swording",
      "Múltiples Enemigos",
      "Salto"
    ]
  },
  "Ataque Feral": {
    "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (6-8: +1, 9-10: +2, 11: +3). Si d20 > 17: +1 extra. Una vez por día puede derrotar automáticamente a un Enemigo Secundario.",
    "combinaciones": [
      "Ataque del Héroe",
      "Ataque Rápido",
      "Cambio de Agarre",
      "Carga Temeraria",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Desestabilizar",
      "Dos Armas",
      "Empalar",
      "Golpe Bestial",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe Sucio",
      "Half Swording",
      "Múltiples Enemigos",
      "Salto"
    ]
  },
  "Ataque Preciso": {
    "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Agilidad (6-8: +1, 9-10: +2, 11: +3). Si d20 > 17: +1 extra. Una vez por día puede derrotar automáticamente a un Enemigo Secundario.",
    "combinaciones": [
      "Amagar",
      "Ataque del Héroe",
      "Ataque Rápido",
      "Ataque Sorpresa",
      "Buscar Debilidad",
      "Cambio de Agarre",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Desestabilizar",
      "Dos Armas",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Experto",
      "Puntos Débiles",
      "Reposicionarse",
      "Salto",
      "Tentar"
    ]
  },
  "Ataque Rápido": {
    "desc": "Tercera acción para atacar con -3. Solo en el propio turno luego de la 1ª o 2ª acción.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque Preciso",
      "Golpe Sucio",
      "Golpe Crítico",
      "Mantener a Distancia"
    ]
  },
  "Ataque Rápido con Armas Cortas": {
    "desc": "Tercera acción para atacar con arma corta sin penalizador. Solo en el propio turno.",
    "combinaciones": [
      "Ataque Preciso",
      "Combate Cercano",
      "Desgarrar",
      "Golpe Crítico",
      "Golpe Sucio"
    ]
  },
  "Ataque Rápido sin Armas": {
    "desc": "Tercera acción para atacar con Combate sin Armas sin penalizador. Solo en el propio turno.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque Preciso",
      "Combate Cercano",
      "Desequilibrar",
      "Golpe Sucio"
    ]
  },
  "Ataque Sorpresa": {
    "desc": "Si ataca a enemigo que no actuó o no lo detectó: +3 Ataque y +1d6 daño. Solo una vez por escena.",
    "combinaciones": [
      "Amagar",
      "Ataque del Héroe",
      "Ataque Preciso",
      "Combate Cercano",
      "Golpe Crítico",
      "Lanzar",
      "Puntos Débiles",
      "Tiro Certero"
    ]
  },
  "Buscar Debilidad": {
    "desc": "Pierde una acción para estudiar al enemigo. Al atacar: hasta 4 RE para +2 Ataque c/u. Daño extra según Int (6-7: +2, 8-9: +3, 10-11: +4). Máx 3 veces por enemigo.",
    "combinaciones": [
      "Amagar",
      "Ataque del Héroe",
      "Ataque Preciso",
      "Desgarrar",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia",
      "Incapacitar",
      "Puntos Débiles"
    ]
  },
  "Carga Experta": {
    "desc": "+1 daño al cargar a caballo. Permite combinar otras maestrías durante una Carga y sumar reducciones de armadura.",
    "combinaciones": [
      "Amagar",
      "Ataque del Héroe",
      "Empalar",
      "Golpe Crítico",
      "Golpe Experto"
    ]
  },
  "Carga Temeraria": {
    "desc": "Corre hacia el enemigo: +1 Ataque, +2 daño. Carga Feral: +3 Ataque, +3 daño y puede empujar, pero -3 Defensa hasta el próximo turno.",
    "combinaciones": [
      "Ataque Feral",
      "Cambio de Agarre",
      "Desestabilizar",
      "Golpe de Gracia",
      "Half Swording"
    ]
  },
  "Combate Cercano": {
    "desc": "Cuchillos, dagas, estiletes, kukri y katar obtienen +1 daño. Combate sin Armas pasa a Alcance 1.",
    "combinaciones": [
      "Agarrar",
      "Amagar",
      "Ataque Preciso",
      "Ataque Rápido con Armas Cortas",
      "Ataque Rápido sin Armas",
      "Ataque Sorpresa",
      "Desequilibrar",
      "Desgarrar",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Sucio",
      "Reposicionarse"
    ]
  },
  "Contraatacar": {
    "desc": "Al ser atacado cuerpo a cuerpo: defiende y si tiene éxito ataca. Pierde una acción del próximo turno. Máx 2 veces antes del próximo turno.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque del Héroe",
      "Ataque Preciso",
      "Cambio de Agarre",
      "Controlar",
      "Desestabilizar",
      "Desequilibrar",
      "Desgarrar",
      "Dos Armas",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Half Swording",
      "Puntos Débiles",
      "Tropezar"
    ]
  },
  "Controlar": {
    "desc": "Ataque que no hace daño pero el objetivo debe repetir su próxima tirada de Ataque/Defensa si d20 > 5, quedándose con el peor resultado. Sirve para desarmar.",
    "combinaciones": [
      "Amagar",
      "Contraatacar",
      "Dos Armas",
      "Esquivar Atacando",
      "Tentar"
    ]
  },
  "Defender Aliado": {
    "desc": "Al ser atacado un aliado cercano, puede interponerse para defenderlo.",
    "combinaciones": [
      "Absorber Golpe",
      "Defensa Agresiva",
      "Defensa Infranqueable",
      "Dos Armas",
      "Muro de Acero",
      "Provocar"
    ]
  },
  "Defensa Agresiva": {
    "desc": "Postura defensiva que permite contraatacar al bloquear un golpe.",
    "combinaciones": [
      "Absorber Golpe",
      "Defender Aliado",
      "Dos Armas",
      "Muro de Acero"
    ]
  },
  "Defensa Infranqueable": {
    "desc": "Defensa total que hace casi imposible penetrar la guardia.",
    "combinaciones": [
      "Absorber Golpe",
      "Defender Aliado",
      "Muro de Acero"
    ]
  },
  "Desequilibrar": {
    "desc": "Golpe que no hace daño pero el objetivo pierde una acción del próximo turno. Si d20 > 15: además no puede usar RE hasta fin de su turno. Máx una vez por enemigo.",
    "combinaciones": [
      "Amagar",
      "Ataque Rápido sin Armas",
      "Combate Cercano",
      "Contraatacar",
      "Esquivar Atacando",
      "Golpe Sucio",
      "Reposicionarse"
    ]
  },
  "Desestabilizar": {
    "desc": "Ataque normal más -3 al próximo Ataque del objetivo antes del fin de su turno. No acumulable. Máx 3 veces por enemigo.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque del Héroe",
      "Cambio de Agarre",
      "Carga Temeraria",
      "Combate Cercano",
      "Contraatacar",
      "Desequilibrar",
      "Dos Armas",
      "Golpe Bestial",
      "Half Swording"
    ]
  },
  "Desgarrar": {
    "desc": "Al atacar con éxito: +1d6-2 daño adicional (mín 1) sin armadura ni Tabla de Heridas.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Ataque Preciso",
      "Ataque Rápido con Armas Cortas",
      "Buscar Debilidad",
      "Contraatacar",
      "Dos Armas",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia",
      "Incapacitar",
      "Puntos Débiles",
      "Reposicionarse",
      "Tentar"
    ]
  },
  "Destrozar": {
    "desc": "Mientras mantiene un Agarre: daño = Fuerza/2, sin armadura. El agarre no se rompe.",
    "combinaciones": [
      "Ninguna"
    ]
  },
  "Disparo Cercano": {
    "desc": "Sin penalizadores al atacar con arco contra un enemigo en combate cuerpo a cuerpo contigo.",
    "combinaciones": [
      "Doble Flecha",
      "Tiro Certero"
    ]
  },
  "Disparo Crítico": {
    "desc": "Con acción de preparación: -1 al penalizador por localización y +1d6 daño. Solo dentro del Alcance. Máx una vez por enemigo.",
    "combinaciones": [
      "Incapacitar",
      "Tiro Certero"
    ]
  },
  "Doble Flecha": {
    "desc": "Dispara dos flechas en una acción contra el mismo objetivo (-6/-10 Ataque según distancia). Con 3+ éxitos impactan las dos, como dos golpes independientes.",
    "combinaciones": [
      "Tiro Cercano"
    ]
  },
  "Dos Armas": {
    "desc": "Reduce el penalizador de combate con dos armas de -6 a -3 por arma. Al atacar con las dos en la misma acción, si la Defensa supera ambos ataques, uno golpea igual.",
    "combinaciones": [
      "Ataque Feral",
      "Contraatacar",
      "Desestabilizar",
      "Desgarrar",
      "Esquivar Atacando",
      "Golpe de Gracia",
      "Tentar"
    ]
  },
  "Empalar": {
    "desc": "Ataque Punzante: si resulta en Tabla de Heridas, el objetivo debe superar Fuerza o recibe 1d6+2 daño extra sin armadura.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque del Héroe",
      "Cambio de Agarre",
      "Carga Experta",
      "Golpe Bestial",
      "Golpe Experto",
      "Golpe de Gracia",
      "Salto"
    ]
  },
  "Esquivar Atacando": {
    "desc": "Al ser atacado cuerpo a cuerpo: defiende con Esquivar y si tiene éxito ataca con +3. Pierde una acción del próximo turno. Máx 2 veces antes del próximo turno.",
    "combinaciones": [
      "Agarrar",
      "Amagar",
      "Ataque Preciso",
      "Combate Cercano",
      "Controlar",
      "Desgarrar",
      "Dos Armas",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Half Swording",
      "Incapacitar",
      "Puntos Débiles",
      "Reposicionarse",
      "Tentar",
      "Tropezar"
    ]
  },
  "Golpe Bestial": {
    "desc": "-3 Ataque. Si satisfactorio: +2 daño y reduce 1 Nivel de armadura. No a caballo ni dos veces en el mismo turno. Si es atacado con Maestría de Interrupción mientras ataca: -3 Defensa.",
    "combinaciones": [
      "Ataque Feral",
      "Ataque del Héroe",
      "Desestabilizar",
      "Empalar",
      "Golpe de Gracia",
      "Half Swording",
      "Múltiples Enemigos"
    ]
  },
  "Golpe Crítico": {
    "desc": "Si d20 > 15 y ataque satisfactorio: suma +1d6 al daño realizado.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Ataque del Héroe",
      "Ataque Preciso",
      "Ataque Rápido",
      "Ataque Rápido con Armas Cortas",
      "Ataque Sorpresa",
      "Buscar Debilidad",
      "Carga Experta",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Dos Armas",
      "Esquivar Atacando",
      "Golpe Experto",
      "Golpe de Gracia",
      "Incapacitar",
      "Puntos Débiles",
      "Reposicionarse",
      "Salto",
      "Tentar"
    ]
  },
  "Golpe Crítico sin Armas": {
    "desc": "Si d20 > 15 y ataque satisfactorio: +daño según Fuerza (6-8: +1, 9-10: +2, 11: +3). Solo contra zonas sin armadura con daño Contundente.",
    "combinaciones": [
      "Amagar",
      "Combate Cercano",
      "Esquivar Atacando",
      "Golpe Experto",
      "Golpe de Gracia",
      "Reposicionarse",
      "Tentar"
    ]
  },
  "Golpe de Gracia": {
    "desc": "Al derrotar un enemigo con gesto dramático: chequeo de Apariencia para recuperar RE. Según éxitos: 2=+1RE, 3=+1RE extra, 4=+1RE extra, 5+=+2RE extra. Máx 3 veces por día.",
    "combinaciones": [
      "Amagar",
      "Ataque del Héroe",
      "Buscar Debilidad",
      "Cambio de Agarre",
      "Carga Temeraria",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Dos Armas",
      "Empalar",
      "Esquivar Atacando",
      "Golpe Bestial",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe Experto",
      "Half Swording",
      "Puntos Débiles",
      "Salto",
      "Tentar"
    ]
  },
  "Golpe Experto": {
    "desc": "Si el daño de dados es menor a la mitad del máximo posible, puede usar ese valor en su lugar. Luego se suman todos los modificadores normalmente.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Ataque del Héroe",
      "Ataque Preciso",
      "Buscar Debilidad",
      "Carga Experta",
      "Combate Cercano",
      "Contraatacar",
      "Desgarrar",
      "Dos Armas",
      "Empalar",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe de Gracia",
      "Half Swording",
      "Incapacitar",
      "Puntos Débiles",
      "Reposicionarse",
      "Salto",
      "Tentar"
    ]
  },
  "Golpe Sucio": {
    "desc": "+3 al Ataque. Daño = Fuerza/2+3, sin armadura ni Tabla de Heridas. No puede usarse dos veces seguidas contra el mismo enemigo.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Ataque Rápido",
      "Ataque Rápido con Armas Cortas",
      "Ataque Rápido sin Armas",
      "Combate Cercano",
      "Contraatacar",
      "Desequilibrar",
      "Esquivar Atacando",
      "Reposicionarse",
      "Tentar"
    ]
  },
  "Half Swording": {
    "desc": "Agarra la hoja para golpear con pomo, guarda o punta. Daño Contundente o Punzante con -1 al daño. Requiere ambas manos.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Carga Temeraria",
      "Contraatacar",
      "Desestabilizar",
      "Empalar",
      "Esquivar Atacando",
      "Golpe Bestial",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Tentar"
    ]
  },
  "Incapacitar": {
    "desc": "-3 al Ataque (incluye mod. por localización). Si tiene éxito: daño normal y el objetivo no puede trasladarse libremente por 2 turnos. Máx una vez por enemigo por escena.",
    "combinaciones": [
      "Buscar Debilidad",
      "Desgarrar",
      "Disparo Crítico",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Experto",
      "Lanzar",
      "Puntos Débiles",
      "Reposicionarse",
      "Tiro Certero"
    ]
  },
  "Lanzar": {
    "desc": "+3 daño O sin modificador negativo por localización en ataque a distancia a máx 6 metros.",
    "combinaciones": [
      "Ataque Sorpresa",
      "Incapacitar",
      "Múltiples Dagas",
      "Tiro Certero"
    ]
  },
  "Mantener a Distancia": {
    "desc": "Ataque satisfactorio: daño normal y el objetivo obtiene -3 al próximo ataque hacia el personaje. No acumulable.",
    "combinaciones": [
      "Amagar",
      "Ataque Rápido"
    ]
  },
  "Múltiples Dagas": {
    "desc": "Tercera acción para arrojar una daga o cuchillo con -3 Ataque. Máx 6 metros.",
    "combinaciones": [
      "Tiro Certero",
      "Lanzar"
    ]
  },
  "Múltiples Enemigos": {
    "desc": "Un golpe poderoso puede alcanzar a dos enemigos cercanos. El segundo ataque tiene -3. Si el primero falla, el segundo puede golpear de todas formas.",
    "combinaciones": [
      "Ataque Feral",
      "Cambio de Agarre",
      "Golpe Bestial"
    ]
  },
  "Muro de Acero": {
    "desc": "Postura defensiva extrema que hace casi imposible penetrar la guardia, a costa del ataque.",
    "combinaciones": [
      "Absorber Golpe",
      "Defender Aliado",
      "Defensa Infranqueable"
    ]
  },
  "Puntos Débiles": {
    "desc": "Ataca articulaciones y flancos: reduce 1 Nivel de armadura del objetivo en ese golpe.",
    "combinaciones": [
      "Amagar",
      "Ataque Feral",
      "Ataque Preciso",
      "Ataque del Héroe",
      "Ataque Sorpresa",
      "Buscar Debilidad",
      "Contraatacar",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia",
      "Incapacitar",
      "Reposicionarse",
      "Tentar"
    ]
  },
  "Reposicionarse": {
    "desc": "Al ser atacado: defiende y si tiene éxito ataca y puede moverse 1 traslado. Pierde una acción del próximo turno (salvo gaste 1 RE). Máx 2 veces antes del próximo turno.",
    "combinaciones": [
      "Amagar",
      "Ataque Preciso",
      "Desgarrar",
      "Desequilibrar",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe Experto",
      "Golpe de Gracia",
      "Golpe Sucio",
      "Incapacitar",
      "Puntos Débiles",
      "Tentar"
    ]
  },
  "Salto": {
    "desc": "Salta sobre el enemigo para atacar con ventaja. Puede combinarse con otras maestrías si el ataque tiene éxito.",
    "combinaciones": [
      "Ataque del Héroe",
      "Ataque Feral",
      "Empalar",
      "Golpe Bestial",
      "Golpe Crítico",
      "Golpe Experto",
      "Golpe de Gracia"
    ]
  },
  "Tentar": {
    "desc": "Al ser atacado: defiende con -2 y si tiene éxito ataca con +Int/2 al Ataque. Pierde una acción del próximo turno. Máx 3 veces por enemigo.",
    "combinaciones": [
      "Agarrar",
      "Combate Cercano",
      "Controlar",
      "Desgarrar",
      "Dos Armas",
      "Esquivar Atacando",
      "Golpe Crítico",
      "Golpe Crítico sin Armas",
      "Golpe de Gracia",
      "Golpe Experto",
      "Golpe Sucio",
      "Half Swording",
      "Puntos Débiles",
      "Reposicionarse",
      "Tropezar"
    ]
  },
  "Tiro Certero": {
    "desc": "+3 Ataque O +3 daño en ataque a distancia. Se decide antes de la tirada.",
    "combinaciones": [
      "Arquería Ecuestre",
      "Ataque Sorpresa",
      "Disparo Cercano",
      "Disparo Crítico",
      "Incapacitar",
      "Lanzar",
      "Múltiples Dagas"
    ]
  },
  "Tiro Rápido": {
    "desc": "Tercera acción para disparar con arco con -3 Ataque. Solo en el propio turno.",
    "combinaciones": [
      "Arquería Ecuestre"
    ]
  },
  "Tropezar": {
    "desc": "Si el ataque es satisfactorio: el objetivo debe superar un chequeo de Agilidad o cae al suelo.",
    "combinaciones": [
      "Amagar",
      "Contraatacar",
      "Esquivar Atacando",
      "Tentar"
    ]
  },
  "Absorber Golpe": {
    "desc": "Usa el arma o escudo para absorber parte del daño de un golpe recibido.",
    "combinaciones": [
      "Defender Aliado",
      "Defensa Agresiva",
      "Defensa Infranqueable",
      "Dos Armas",
      "Muro de Acero"
    ]
  },
  "Cambio de Agarre": {
    "desc": "Cambia la posición de manos en un arma Pesada de dos Manos: quita el modificador negativo de Defensa pero -1 al daño.",
    "combinaciones": [
      "Ataque Feral",
      "Carga Temeraria",
      "Desestabilizar",
      "Golpe de Gracia",
      "Half Swording"
    ]
  },
  "Provocar": {
    "desc": "Provoca al enemigo para que lo ataque, atrayendo su atención y creando una apertura táctica.",
    "combinaciones": [
      "Defender Aliado",
      "Defensa Agresiva",
      "Defensa Infranqueable",
      "Dos Armas",
      "Muro de Acero"
    ]
  }
}

# ── RUTAS ─────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('crear.html')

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
        'hechizosBlanca':      HECHIZOS_BLANCA,
        'hechizosNegra':       HECHIZOS_NEGRA,
        'hechizosArcana':      HECHIZOS_ARCANA,
        'tablaCon':            TABLA_CONOCIMIENTO,
        'costoHechizo':        COSTO_HECHIZO,
        'maestrias':           MAESTRIAS,
        'tablaMaestrias':      TABLA_MAESTRIAS,
        'maxMaestrias':        MAX_MAESTRIAS,
        'descMaestrias':       DESC_MAESTRIAS,
        'descMaestrias':       DESC_MAESTRIAS,
        'religiones':          RELIGIONES,
        'bendiciones':         BENDICIONES,
        'bendicionesPorNivel': BENDICIONES_POR_NIVEL,
        'religionesPueblo':    RELIGIONES_PUEBLO,
    })

if __name__ == '__main__':
    app.run(debug=True)
