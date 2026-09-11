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


# ── PUNTOS DE CULTURA ─────────────────────────────────────────────────────────
# Tabla normal (todos los pueblos excepto Athrian y Ninniel)
TABLA_CULTURA_NORMAL = {
    2: 0, 3: 0, 4: 2, 5: 4, 6: 6, 7: 9, 8: 12, 9: 16, 10: 22, 11: 30
}

# Tabla especial (Athrian y Ninniel — cultura_especial: True)
TABLA_CULTURA_ESPECIAL = {
    2: 0, 3: 0, 4: 3, 5: 5, 6: 9, 7: 12, 8: 15, 9: 20, 10: 29, 11: 34
}

# Habilidades elegibles con Puntos de Cultura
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

# Tabla de habilidades (Tabla 4 del manual — costos ACUMULADOS)
TABLA_HABILIDADES = {
    0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 9, 9: 12, 10: 16, 11: 22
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
    })

if __name__ == '__main__':
    app.run(debug=True)
