"""
Datos extraídos del Manual de Swordmasters (agosto 2023).
Maestrías (cap. 10), canciones (cap. 11), religiones y bendiciones (cap. 12), hechizos y clases de mago (cap. 13).
"""

MAESTRIAS = [{'nombre': 'Agarrar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Combate sin Armas'],
  'con': 'Combate sin Armas',
  'desc': 'Al atacar con esta maestría el personaje puede obtener -3 a dicho Ataque de forma opcional, y si supera la Defensa del enemigo se '
          'considera que gana automáticamente el primer chequeo de Fuerza para lograr el agarre, siempre y cuando el enemigo sea humano y su Fuerza '
          'no supere en más de 1 punto la Fuerza del personaje. El personaje que utiliza Agarrar gana los empates de los chequeos enfrentados de '
          'Fuerza para lograr y mantener el agarre, excepto que el objetivo también posea esta maestría: si un objetivo está siendo agarrado y tiene '
          'la maestría Agarrar, ganará los empates en los chequeos de Fuerza para liberarse. Un objetivo agarrado no puede trasladarse. Obtiene -6 a '
          'todo Ataque (excepto con Combate sin Armas y armas de Alcance 1; en esos caso será -3 Ataque) y -3 a toda Defensa. Agarrar no puede ser '
          'utilizada contra enemigos considerablemente más grandes y pesados que el personaje, como muchos animales, la mayoría de las Criaturas '
          'Fantásticas y todos los Dragones.',
  'combinaciones': 'Amagar, Combate Cercano, Contraatacar, Esquivar Atacando, Tentar'},
 {'nombre': 'Amagar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'Armas de Asta (lanza corta y bastón), Combate sin Armas, Filo de una Mano (todas), Pesadas de una Mano (garrote y hacha liviana), Pesadas '
         'de dos Manos (espadón)',
  'desc': 'El personaje cambia la dirección del golpe a último momento, obteniendo +3 al Ataque cuerpo a cuerpo. Amagar no puede ser realizada más '
          'de tres veces por enemigo en una misma escena.',
  'combinaciones': 'Agarrar, Ataque Preciso, Ataque Sorpresa, Buscar Debilidad, Carga Experta, Combate Cercano, Desgarrar, Esquivar Atacando, Golpe '
                   'Crítico, Golpe Crítico sin Armas, Golpe Experto, Golpe de Gracia, Golpe Sucio, Half Swording, Puntos Débiles, Reposicionarse, '
                   'Salto, Tentar, Tropezar'},
 {'nombre': 'Arquería Ecuestre',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo y ballesta liviana)',
  'desc': 'El personaje no obtiene penalizadores por atacar con arco mientras está a caballo, y puede realizar dichos ataques en las mismas acciones '
          'que utiliza para trasladarse. Arquería Ecuestre no anula penalizadores al ataque por otros motivos, como apuntar, objetivo corriendo o '
          'parcialmente cubierto, etc.',
  'combinaciones': 'Tiro Certero, Tiro Rápido (en este caso se utilizará el modificador negativo propio de la maestría)'},
 {'nombre': 'Arrojar Arma',
  'costo': 3,
  'carac': 'Prom. Agilidad/Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos'],
  'con': 'Filo de una Mano (todas, excepto las armas ya permitidas para ser utilizadas como Arrojadizas), Pesadas de una Mano (todas, excepto hacha '
         'liviana de una mano), Pesadas de dos Manos (todas) y Escudos (rodela, escudo de madera y escudo de metal)',
  'desc': 'Esta maestría permite arrojar un arma que generalmente no se utilice como Arrojadizas, por ejemplo una espada bastarda, un hacha de dos '
          'manos o un escudo. El personaje realiza un ataque a distancia, y si es satisfactorio hará el daño del arma -3, y el enemigo obtiene -3 a '
          'la próxima tirada de Ataque o Defensa que realice (la que suceda primero) antes del final de su próximo turno. No se puede apuntar a '
          'localizaciones con este ataque. Alcance máximo de 6 metros.',
  'combinaciones': 'Ataque Rápido'},
 {'nombre': 'Ataque Feral',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'cualquier tipo de arma cuerpo a cuerpo y Combate sin Armas',
  'desc': 'Si el d20 de Ataque resulta mayor de 15 y el ataque es satisfactorio, suma al daño realizado un modificador dependiendo de la Fuerza del '
          'personaje: Fuerza 6-8: +1 daño Fuerza 9-10: +2 daño Fuerza 11: +3 daño Si el d20 de Ataque resulta mayor de 17 suma +1 daño adicional. Si '
          'un ataque dirigido a la cabeza o miembros de un Enemigo Secundario es satisfactorio y el d20 es mayor de 15, el personaje puede gastar '
          '1RE para realizar automáticamente una Herida Crítica y derrotar al enemigo; puede decidir este efecto luego de ver la tirada de daño. '
          'Esta habilidad puede ser utilizada una única vez por día.',
  'combinaciones': 'Ataque del Héroe, Ataque Rápido, Ataque Rápido Armas Cortas, Ataque Rápido sin Armas, Cambio de Agarre, Carga Temeraria, Combate '
                   'Cercano, Contraatacar, Desgarrar, Desestabilizar, Dos Armas, Empalar, Golpe Bestial, Golpe Crítico, Golpe Experto, Golpe Sucio, '
                   'Half Swording, Múltiples Enemigos, Salto'},
 {'nombre': 'Ataque del Héroe',
  'costo': 4,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (todas), Filo de una Mano (todas), Pesadas de una Mano (todas) y Pesadas de dos Manos (todas)',
  'desc': 'El personaje realiza +1 daño al atacar con esta maestría. Hasta 3 veces por escena puede utilizar 1RE para sumar +1d6 daño en un ataque '
          'cuerpo a cuerpo y reducir 1 Nivel de armadura en ese golpe. Debe decidir este efecto luego de ver la tirada de Defensa del enemigo, pero '
          'antes de la tirada de daño. Una vez por día, puede sumar la reducción de armadura de uno de estos ataques con otra reducción (por ejemplo '
          'de otra maestría, arma, bendición, etc.), hasta un máximo de 2 Niveles de armadura.',
  'combinaciones': 'Ataque Feral, Ataque Preciso, Ataque Sorpresa, Buscar Debilidad, Carga Experta, Combate Cercano, Desestabilizar, Empalar, Golpe '
                   'Bestial, Golpe Crítico, Golpe Experto, Golpe de Gracia, Puntos Débiles, Salto'},
 {'nombre': 'Ataque Preciso',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'cualquier tipo de arma cuerpo a cuerpo y Combate sin Armas',
  'desc': 'Si el d20 de Ataque resulta mayor de 15 y el ataque es satisfactorio, suma al daño realizado un modificador dependiendo de la Agilidad '
          'del personaje: Agilidad 6-8: +1 daño Agilidad 9-10: +2 daño Agilidad 11: +3 daño Si el d20 de Ataque resulta mayor de 17 suma +1 daño '
          'adicional. Si un ataque dirigido a la cabeza o miembros de un Enemigo Secundario es satisfactorio y el d20 es mayor de 15, el personaje '
          'puede gastar 1RE para realizar automáticamente una Herida Crítica y derrotar al enemigo; puede decidir este efecto luego de ver de la '
          'tirada de daño. Esta habilidad puede ser utilizada una única vez por día.',
  'combinaciones': 'Amagar, Ataque del Héroe, Ataque Rápido, Ataque Rápido Armas Cortas, Ataque Rápido sin Armas, Ataque Sorpresa, Buscar Debilidad, '
                   'Cambio de Agarre, Combate Cercano, Contraatacar, Desgarrar, Desestabilizar, Dos Armas (al atacar con un arma en cada acción), '
                   'Esquivar Atacando, Golpe Crítico, Golpe Experto, Puntos Débiles, Reposicionarse, Salto, Tentar'},
 {'nombre': 'Ataque Rápido',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano'],
  'con': 'Filo de una Mano (todas las de Alcance 2), Armas de asta (lanza corta y bastón), Pesadas de una Mano (hacha liviana de una mano)',
  'desc': 'El personaje puede utilizar una tercera acción para atacar. Obtiene -3 en este ataque, debe realizarlo luego de su primer o segunda '
          'acción, y solo en su turno (no puede ser realizado luego de una Acción de Interrupción). Si es realizado con espada corta o cimitarra '
          'liviana no se obtiene el modificador negativo al ataque. No se puede apuntar a localizaciones.',
  'combinaciones': 'Arrojar Arma, Ataque Feral, Ataque Preciso, Golpe Sucio, Golpe Crítico, Mantener a Distancia'},
 {'nombre': 'Ataque Rápido con Armas Cortas',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano'],
  'con': 'Filo de una Mano (todas las de Alcance 1)',
  'desc': 'El personaje puede utilizar una tercera acción para atacar, sin penalizador. Debe realizar este ataque luego de su primer o segunda '
          'acción, y solo en su turno (no puede ser realizado luego de una Acción de Interrupción).',
  'combinaciones': 'Ataque Preciso, Combate Cercano, Desgarrar, Golpe Crítico, Golpe Sucio'},
 {'nombre': 'Ataque Rápido sin Armas',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Combate sin Armas'],
  'con': 'Combate sin Armas',
  'desc': 'El personaje puede utilizar una tercera acción para atacar con Combate sin Armas, sin penalizador. Debe realizar este ataque luego de su '
          'primer o segunda acción, y solo en su turno (no puede ser realizado luego de una Acción de Interrupción).',
  'combinaciones': 'Ataque Feral, Ataque Preciso, Combate Cercano, Desequilibrar (esta combinación obtiene -3 Ataque), Golpe Sucio'},
 {'nombre': 'Ataque Sorpresa',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas Arrojadizas', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano'],
  'con': 'Armas de Asta (bastón y lanza corta), Arrojadizas (cuchillo, dagas, kukri y hacha liviana de una mano), Filo de una Mano (todas), Pesadas '
         'de una Mano (hacha liviana de una mano)',
  'desc': 'Si el personaje ataca a un enemigo que aún no ha actuado en esa escena o que aún no lo ha detectado (por ejemplo, si el personaje inicia '
          'el combate escondido en las sombras) obtiene +3 a dicho Ataque y +1d6 daño si el ataque tiene éxito. Ataque Sorpresa puede ser realizado '
          'una única vez por escena.',
  'combinaciones': 'Amagar, Ataque del Héroe, Ataque Preciso, Combate Cercano, Golpe Crítico, Lanzar, Puntos Débiles, Tiro Certero'},
 {'nombre': 'Buscar Debilidad',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (bastón y lanza corta), Filo de una Mano (todas), Pesadas de una Mano (hachas de una mano), Pesadas de dos Manos (espadón)',
  'desc': 'Se espera el momento justo para atacar y causar el mayor daño posible. El personaje pierde una acción de su turno en estudiar al enemigo, '
          'y ataca en su segunda acción. Este ataque no puede ser realizado en una acción de otro turno ni en una Acción Diferida. Al atacar con '
          'esta maestría: si se utilizan puntos de RE para aumentar el valor de la tirada, el personaje obtiene +2 Ataque por cada punto de RE que '
          'gaste, hasta un máximo de 4 RE (+8 Ataque). Si el ataque es satisfactorio obtiene un modificador al daño según la Inteligencia del '
          'personaje: Inteligencia 6-7: +2 Inteligencia 8-9: +3 Inteligencia 10-11: +4 Buscar Debilidad puede ser realizada un máximo de tres veces '
          'por enemigo en una misma escena.',
  'combinaciones': 'Amagar, Ataque del Héroe, Ataque Preciso, Desgarrar, Golpe Crítico, Golpe Experto, Golpe de Gracia, Incapacitar, Puntos Débiles'},
 {'nombre': 'Cambio de Agarre',
  'costo': 3,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque/defensa',
  'armas': ['Armas Pesadas de dos Manos'],
  'con': 'Pesadas de dos Manos (todas)',
  'desc': 'El personaje cambia la posición de sus manos al utilizar un arma Pesada de dos Manos, obteniendo más movilidad y defensa. Quita el '
          'modificador negativo de Defensa del arma que está utilizando. Obtiene -1 al daño realizado con esa arma mientras pelee de esta forma. Se '
          'debe declarar el uso de esta maestría en una de las dos acciones del turno, sin gastar la misma. Al comienzo del próximo turno se deberá '
          'decidir si se sigue utilizando la maestría o no. Al estar activa se utilizará tanto para las tiradas de Ataque y Defensa. La '
          'Característica (Agilidad o Fuerza) dependerá de cuál de ellas utilice el arma con la que realiza la maestría.',
  'combinaciones': 'casi cualquier maestría con el arma utilizada, ver cada maestría en particular'},
 {'nombre': 'Carga Experta',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano'],
  'con': 'Armas de Asta (lanza corta y lanza de caballería), Filo de una Mano (todas las de Alcance 2) y Pesadas de una Mano (hachas de una mano, '
         'maza de guerra y martillo de guerra)',
  'desc': 'El personaje realiza +1 daño al Cargar con un caballo. Esta maestría permite combinar otras maestrías durante una Carga. At atacar con '
          'Carga Experta, puede sumar la reducción de armadura de la carga a otra reducción de armadura, hasta un máximo de 2 Niveles: por ejemplo, '
          'si un personaje carga con un arma encantada o con un hacha de una mano (las cuales pueden poseer esta propiedad) la reducción total de '
          'armadura será de 2 Niveles.',
  'combinaciones': 'Amagar, Ataque del Héroe, Empalar, Golpe Crítico, Golpe Experto'},
 {'nombre': 'Carga Temeraria',
  'costo': 4,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos'],
  'con': 'Escudos, Filo de una Mano (espada bastarda, espada corta, espada normal, katzbalger, cimitarra liviana y cimitarra pesada), Pesadas de una '
         'Mano (todas) y Pesadas de dos Manos (todas)',
  'desc': 'El personaje utiliza su primer acción en correr hacia un enemigo (al menos 3 metros) y su segunda acción para golpearlo cuerpo a cuerpo. '
          'Obtiene +1 al Ataque, y si es satisfactorio suma +2 al daño. Este ataque puede realizarse en una única acción utilizando la maniobra '
          'Acortar Distancia (ver en Sistema de Combate). Opcionalmente, en vez de la maniobra descrita en el párrafo anterior, el personaje puede '
          'realizar una Carga Feral: correrá hacia un enemigo sin ningún cuidado por su defensa, para intentar realizar el mayor daño posible: debe '
          'gastar su primer acción en correr hacia el enemigo y atacar cuerpo a cuerpo en su segunda acción. Obtiene +3 a dicho Ataque, +3 al daño '
          'realizado, y si el ataque es satisfactorio el objetivo debe realizar un chequeo de Fuerza enfrentado con el personaje. Si pierde, es '
          'trasladado hacia atrás 3 metros; si no obtiene ningún éxito caerá al piso. El personaje que realizó una Carga Feral obtiene -3 Defensa '
          'hasta el inicio de su próximo turno, independientemente del resultado del ataque. Carga Feral no puede ser realizada con la maniobra '
          'Acortar Distancia. El efecto de empujar no tiene efecto contra animales o Criatura más grandes que el personaje. Carga Temeraria o Carga '
          'Feral puede ser realizada una única vez por enemigo en una misma escena. La Característica (Agilidad o Fuerza) dependerá de cuál de ellas '
          'utilice el arma con la que se realiza la maestría.',
  'combinaciones': 'Ataque Feral, Cambio de Agarre, Desestabilizar, Golpe de Gracia, Half Swording'},
 {'nombre': 'Combate Cercano',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Combate sin Armas'],
  'con': 'Combate sin Armas y Filo de una Mano',
  'desc': 'Los ataques con cuchillos, dagas, estiletes, kukri y katar obtienen +1 daño. Combate sin Armas pasa a tener Alcance 1 y las armas de '
          'Alcance 1 pasan a tener Alcance 2.',
  'combinaciones': 'la mayoría de las maestrías de ataque con Combate sin Armas y Filo de una Mano (ver en cada maestría en particular)'},
 {'nombre': 'Contraatacar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos', 'Combate sin Armas'],
  'con': 'cualquier tipo de arma cuerpo a cuerpo, Combate sin Armas y Escudos',
  'desc': 'Maestría de Interrupción. El personaje debe declarar que utilizará esta maestría en el momento que es atacado cuerpo a cuerpo, antes de '
          'conocer la tirada de Ataque del enemigo. Debe realizar la tirada normal de Defensa (con cualquier arma o escudo, o con cualquier Maestría '
          'de Defensa) y si es exitosa utilizará Contraatacar para atacar. Pierde una acción del próximo turno, independientemente del resultado de '
          'la tirada de Contraatacar. Contraatacar puede ser realizada un máximo de dos veces antes del próximo turno del personaje, y en dicho caso '
          'no actuará pues ya habrá gastado sus dos acciones en atacar fuera de turno. Si el personaje no defiende el ataque del enemigo no podrá '
          'realizar Contraatacar, por lo que no perderá la acción correspondiente. Si la maestría se eligió con la habilidad Escudos, el ataque debe '
          'ser realizado con éste. Con esta maestría se puede intentar desarmar al oponente, ver los detalles en Sistema de Combate.',
  'combinaciones': 'Ataque Feral, Ataque del Héroe, Ataque Preciso, Cambio de Agarre, Controlar, Desestabilizar, Desequilibrar, Desgarrar, Dos Armas '
                   '(puede defender con un arma y Contraatacar con la otra, con +3 a dicho Ataque, o atacar con las dos armas al mismo tiempo, con '
                   'los modificadores habituales de la maestría Dos Armas), Golpe Crítico, Golpe Crítico sin Armas, Golpe Experto, Golpe de Gracia, '
                   'Golpe Sucio, Half Swording, Puntos Débiles, Tropezar'},
 {'nombre': 'Controlar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas Arrojadizas', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (alabarda), Arrojadizas (látigo), Filo de una Mano (mambeleth), Pesadas de una Mano (hacha liviana de una mano y hacha '
         'pesada de una mano), Pesadas de dos Manos (hachas de dos manos)',
  'desc': 'El personaje utiliza la curvatura propia de ciertas armas para controlar los movimientos del enemigo, agarrando muñeca, codo, escudo, '
          'arma, etc. Si el Ataque con Controlar es satisfactorio no realiza daño, pero el objetivo obtiene el siguiente efecto: si en su próxima '
          'tirada de Ataque o Defensa cuerpo a cuerpo (la que sea primero) realizada antes del final de su próximo turno obtiene más de 5 en el d20, '
          'debe repetir la tirada y quedarse con el peor resultado. Con esta maestría se puede intentar desarmar al oponente, ver los detalles en '
          'Sistema de Combate. Controlar no puede ser realizada contra animales, Criaturas Fantásticas o Dragones. Si se ataque satisfactoriamente '
          'con Controlar a un enemigo que está utilizando un arco o ballesta, y la siguiente acción de ese enemigo es un ataque con dicha arma, '
          'obtiene -6 a ese Ataque.',
  'combinaciones': 'Amagar, Contraatacar, Dos Armas (no puede realizarse cuando se ataca con las dos armas en la misma acción; en la primera acción '
                   'se ataca con Controlar y en la segunda se ataca con la otra arma), Esquivar Atacando, Tentar'},
 {'nombre': 'Desequilibrar',
  'costo': 4,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas Pesadas de una Mano', 'Escudos', 'Combate sin Armas'],
  'con': 'Armas de Asta (bastón y el asta de la lanza corta), Combate sin Armas, Escudos (todos) y Armas Pesadas de una Mano (garrote y maza '
         'pequeña)',
  'desc': 'Golpe a la cabeza para atontar o al cuerpo para quitar el aire. Si este ataque es efectivo no realiza daño y el enemigo pierde una acción '
          'de su próximo turno. Si el d20 de Ataque resulta mayor de 15 y el ataque es satisfactorio, se obtiene el siguiente efecto adicional: el '
          'objetivo no podrá utilizar puntos de RE hasta el final de su próximo turno, excepto para repetir o anular tiradas en la Tabla de Heridas. '
          'Desequilibrar puede ser realizada con éxito una única vez por enemigo en una misma escena. El efecto de Desequilibrar no se acumula si un '
          'mismo objetivo es atacado dos veces por personajes diferentes, con la misma maestría (no pierde las dos acciones de su turno). '
          'Desequilibrar no afecta enemigos considerablemente más grandes que el personaje, como muchas Criaturas Fantásticas y todos los Dragones.',
  'combinaciones': 'Amagar, Ataque Rápido sin Armas (esta combinación obtiene -3 al Ataque), Combate Cercano, Contraatacar, Esquivar Atacando, Golpe '
                   'Sucio (se obtiene el +3 Ataque de Golpe Sucio, realiza el daño de dicha maestría y se suma el efecto de Desequilibrar), '
                   'Reposicionarse'},
 {'nombre': 'Desestabilizar',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos', 'Combate sin Armas'],
  'con': 'Combate sin Armas, Escudos (escudo de madera, de metal y de caballería), Filo de una Mano (cualquier arma, excepto ataques Punzante), '
         'Pesadas de una Mano (todas) y Pesadas de dos Manos (todas)',
  'desc': 'El personaje ataca con tanta ferocidad y fuerza que el defensor apenas tiene tiempo para recuperar su postura antes del próximo golpe. Si '
          'el Ataque tiene éxito realiza el daño habitual del arma y el objetivo obtiene -3 al próximo Ataque que realice antes del final de su '
          'próximo turno. No puede realizarse más de 3 veces por enemigo en una misma escena. El efecto de Desestabilizar no se suma si se realiza '
          'la maestría más de una vez sobre el mismo objetivo. Desestabilizar no es efectivo contra enemigos considerablemente más grandes que el '
          'personaje, como muchas Criaturas Fantásticas y todos los Dragones.',
  'combinaciones': 'Ataque Feral, Ataque del Héroe, Cambio de Agarre, Carga Temeraria, Combate Cercano, Contraatacar, Desequilibrar, Dos Armas, '
                   'Golpe Bestial, Half Swording,'},
 {'nombre': 'Desgarrar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano'],
  'con': 'Filo de una Mano (cuchillo, daga y kukri)',
  'desc': 'Al atacar con éxito y luego del daño del arma, realiza 1d6-2 puntos de daño adicional al objetivo (mínimo 1), sin contar armadura ni '
          'tomarse en cuenta para la Tabla de Heridas.',
  'combinaciones': 'Amagar, Ataque Feral, Ataque Preciso, Ataque Rápido con Armas Cortas, Buscar Debilidad, Contraatacar, Dos Armas (esta '
                   'combinación puede realizarse una sola vez por turno), Esquivar Atacando, Golpe Crítico, Golpe Experto, Golpe de Gracia, '
                   'Incapacitar, Puntos Débiles, Reposicionarse, Tentar'},
 {'nombre': 'Disparo Crítico',
  'costo': 3,
  'carac': 'Prom. Agilidad/Percepción',
  'tipo': 'ataque',
  'armas': ['Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo, arco largo y ballesta liviana)',
  'desc': 'Requiere una acción de preparación para apuntar. Reduce un punto el modificador negativo para atacar una localización (-2 en lugar de -3) '
          'y suma +1d6 al daño si el ataque es satisfactorio. El máximo de distancia de Disparo Crítico es el Alcance del arma (no puede ser '
          'realizado a distancia Larga ni Extrema). Puede utilizarse una única vez efectiva por enemigo.',
  'combinaciones': 'Incapacitar, Tiro Certero'},
 {'nombre': 'Destrozar',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Combate sin Armas'],
  'con': 'Combate sin Armas',
  'desc': 'Destrozar debe ser realizada como un ataque cuerpo a cuerpo mientras el personaje está manteniendo un Agarre sobre el objetivo. Si este '
          'Ataque es satisfactorio realiza daño igual a la mitad de la Fuerza del personaje, sin contar armadura ni tomarse en cuenta para la Tabla '
          'de Heridas. El agarre no se rompe luego de realizar este ataque.',
  'combinaciones': 'ninguna'},
 {'nombre': 'Doble Flecha',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo, arco largo)',
  'desc': 'El arquero dispara dos flechas en la misma acción, contra el mismo objetivo. Realiza una única tirada de Ataque: a distancia de 1 '
          'traslado (6mts) o menos el modificador negativo para esta tirada es -6; a una distancia dentro del Alcance del arma el modificador es '
          '-10. A Distancia Larga -16. No puede ser realizada a distancia Extrema. Estos modificadores ya consideran los penalizadores por '
          'distancia. Para golpear con ambas flechas se necesitan 3 o más éxitos; con 2 éxitos impactará una sola. Al golpear con ambas flechas al '
          'mismo tiempo el daño total no se suma en una única herida, sino que se consideran dos golpes independientes; se debe considerar primero '
          'el daño de una de las flechas para chequear el Valor Crítico y la Tabla de Heridas, y luego el segundo.',
  'combinaciones': 'Tiro Cercano'},
 {'nombre': 'Disparo Cercano',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo, arco largo y ballesta liviana)',
  'desc': 'El personaje no obtiene modificadores negativos por atacar con Arcos y Ballestas a un enemigo que se encuentre en combate cuerpo a cuerpo '
          'con él.',
  'combinaciones': 'Doble Flecha, Tiro Certero'},
 {'nombre': 'Dos Armas',
  'costo': 4,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque/defensa',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano'],
  'con': 'Filo una Mano y Pesadas una Mano',
  'desc': 'Las reglas para el combate con dos armas se explican en el capítulo Sistema de Combate, pero esta maestría otorga beneficios adicionales. '
          'Cuando se ataca con las dos armas en la misma acción se realizan las dos tiradas de Ataque, pero el modificador para cada una será de -3 '
          'en lugar de -6. Si la Defensa del enemigo supera los dos ataques, pero no defiende con Esquivar, Escudo o la maestría Dos Armas, una de '
          'las dos armas golpeará si o si (a menos que sea una Pifia). Golpeará el arma que haya obtenido la mayor tirada de Ataque. Si la tirada de '
          'Defensa supera un solo ataque el otro golpeará de la forma habitual. Otra modalidad de ataque con esta maestría es atacar en la primera '
          'acción con un arma y en la segunda con la otra, en una rápida combinación de golpes. El segundo Ataque obtiene +3 Ataque. Si se usan '
          'armas de diferente tipo (Filo de una Mano y Pesada de una Mano), la maestría debe haber sido elegido con al menos una de ellas, no '
          'necesariamente con las dos. El valor de Ataque con la maestría no podrá ser mayor que el valor de Ataque con cualquiera de las dos armas. '
          'Si una de ellas es menor, se utilizará ese valor para la maestría (en ese combate en especial). La Característica (Agilidad o Fuerza) '
          'dependerá de cuál de ellas utilice el arma con la que se realiza la maestría. Dos Armas puede utilizarse como una Maestría de Defensa, al '
          'defender el ataque de un enemigo que utilice la misma maestría.',
  'combinaciones': 'Ataque Feral, Contraatacar (puede defender con un arma y Contraatacar con la otra, con +3 a dicho Ataque, o atacar con las dos '
                   'armas al mismo tiempo, con los modificadores habituales de la maestría Dos Armas), Desgarrar (esta combinación puede realizarse '
                   'una sola vez por turno), Esquivar Atacando, Golpe de Gracia, Tentar'},
 {'nombre': 'Empalar',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (lanza corta, lanza dos manos, lanza de caballería), Filo de una Mano (ataques Punzantes) y Pesadas de dos Manos (espadón)',
  'desc': 'El Ataque debe ser hecho con un arma Punzante cuerpo a cuerpo. Si realiza daño y éste resulta en una tirada en la Tabla de Heridas, el '
          'objetivo debe realizar un chequeo de Fuerza enfrentado con el atacante. Si pierde el chequeo, recibirá 1d6+2 puntos de daño adicional. Si '
          'empata o gana recibirá 1d6-1 puntos de daño (mínimo 1) adicional. La armadura no cuenta para este daño y tampoco se tomará en cuenta para '
          'la Tabla de Heridas. El chequeo de Fuerza enfrentado debe ser hecho luego de ver el resultado de la Tabla de Heridas, y se realizará '
          'aunque dicha tirada haya sido anulada.',
  'combinaciones': 'Ataque Feral, Ataque del Héroe, Cambio de Agarre, Carga Experta, Golpe Bestial, Golpe Experto, Golpe de Gracia, Salto'},
 {'nombre': 'Esquivar Atacando',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Combate sin Armas'],
  'con': 'Combate sin Armas, Filo de una Mano (todas) y Pesadas de una Mano (todas)',
  'desc': 'Maestría de Interrupción. El personaje debe declarar que utilizará esta maestría en el momento que es atacado cuerpo a cuerpo, antes de '
          'conocer la tirada de Ataque del enemigo. Debe realizar la tirada de Defensa con Esquivar y si es exitosa utilizará Esquivar Atacando para '
          'atacar, con +3 a dicho ataque. El personaje pierde una acción de su próximo turno. Esquivar Atacando puede ser realizada un máximo de dos '
          'veces antes que llegue el nuevo turno del personaje, y en dicho caso no actuará pues ya habrá gastado sus dos acciones en atacar fuera de '
          'turno. Si el personaje no defiende el ataque no podrá realizar Esquivar Atacando, por lo no perderá la acción correspondiente.',
  'combinaciones': 'Agarrar, Amagar, Ataque Preciso, Combate Cercano, Controlar, Desgarrar, Dos Armas, Golpe Crítico, Golpe Crítico sin Armas, Golpe '
                   'Experto, Golpe de Gracia, Golpe Sucio, Half Swording, Incapacitar, Puntos Débiles, Reposicionarse, Tentar, Tropezar'},
 {'nombre': 'Golpe Bestial',
  'costo': 4,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'cualquier arma cuerpo a cuerpo y Combate sin Armas, en ataques con Filo o Contundente. Puede realizarse con ataques Punzantes solo si se '
         'combina con Empalar',
  'desc': 'Golpe lento pero de extrema potencia, el personaje obtiene -3 al Ataque, y si es satisfactorio realiza +2 daño y reduce 1 Nivel la '
          'armadura en ese golpe. Golpe Bestial no puede ser utilizado a caballo. No puede realizarse dos veces en el mismo turno. Si el personaje '
          'que realiza Golpe Bestial es atacado en esa misma acción por una Maestría de Interrupción obtiene -3 Defensa.',
  'combinaciones': 'Ataque Feral, Ataque del Héroe, Desestabilizar, Empalar, Golpe de Gracia, Half Swording, Múltiples Enemigos'},
 {'nombre': 'Golpe Crítico',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de una Mano'],
  'con': 'Filo de una Mano (cimitarra liviana, cuchillo, kukri, daga, espada corta, estilete, mambeleth) y Pesadas de una Mano (hacha liviana de una '
         'mano)',
  'desc': 'Si el d20 de Ataque resulta mayor de 15 y el ataque es satisfactorio, suma +1d6 al daño realizado.',
  'combinaciones': 'Amagar, Ataque Feral, Ataque del Héroe, Ataque Preciso, Ataque Rápido, Ataque Rápido con Armas Cortas, Ataque Sorpresa, Buscar '
                   'Debilidad, Carga Experta, Combate Cercano, Contraatacar, Desgarrar, Dos Armas (al atacar con un arma en cada acción), Esquivar '
                   'Atacando, Golpe Experto, Golpe de Gracia, Incapacitar, Puntos Débiles, Reposicionarse, Salto, Tentar'},
 {'nombre': 'Golpe Crítico sin Armas',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Combate sin Armas'],
  'con': 'Combate sin Armas',
  'desc': 'Si el d20 de Ataque resulta mayor de 15 y el ataque es satisfactorio, suma al daño realizado un modificador dependiendo de la Fuerza del '
          'personaje: Fuerza 6 a 8: +1 Fuerza 9-10: +2 daño Fuerza 11: +3 daño Esta maestría solo tiene efecto si se ataca a una zona sin armadura '
          'contra Contundente.',
  'combinaciones': 'Amagar, Combate Cercano, Esquivar Atacando, Golpe Experto, Golpe de Gracia, Reposicionarse, Tentar'},
 {'nombre': 'Golpe Experto',
  'costo': 4,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (alabarda, bastón, lanza corta), Filo de una Mano (todas) y Pesadas de una Mano (todas), Pesadas de dos Manos (espadón)',
  'desc': 'Si en la tirada de daño cuerpo a cuerpo se obtiene menos de la mitad del máximo posible de los dados, se puede realizar en su lugar daño '
          'igual a la mitad del máximo posible de los dados, redondeado hacia abajo; luego de esto se suman todos los modificadores propios del '
          'arma, maestrías, bendiciones, etc. Por ejemplo, la espada normal realiza 3d6+1, por lo que el máximo de daño que se puede obtener con los '
          'dados es 18. Si un personaje ataca con Golpe Experto y en la tirada de 3d6 obtiene 6, puede decidir obtener 9 (la mitad de 18) y luego '
          'sumarle +1 correspondiente a la espada.',
  'combinaciones': 'Amagar, Ataque Feral, Ataque del Héroe, Ataque Preciso, Buscar Debilidad, Carga Experta, Combate Cercano, Contraatacar, '
                   'Desgarrar, Dos Armas (combinación posible al atacar con un arma en cada acción), Empalar, Esquivar Atacando, Golpe Crítico, '
                   'Golpe Crítico sin Armas, Golpe de Gracia, Half Swording, Incapacitar, Puntos Débiles, Reposicionarse, Salto, Tentar'},
 {'nombre': 'Golpe de Gracia',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'Armas de Asta (alabarda, bastón y lanza corta), Combate sin Armas, Filo de una Mano (todas), Pesadas de una Mano (todas), Pesadas de dos '
         'Manos (todas)',
  'desc': 'Unas palabras dramáticas o burlonas, una pirueta, o un golpe propio del recuerdo. Si el personaje derrota a un enemigo en combate cuerpo '
          'a cuerpo utilizando esta maestría (haciendo el daño normal del arma, o combinado con otra maestría), puede realizar inmediatamente un '
          'chequeo de Apariencia, gastando su próxima acción de combate: • 1 éxito o menos: ningún efecto, pero no gasta la acción correspondiente. '
          '• 2 éxitos: recupera 1 RE (no puede superar su máximo de RE) • 3 éxitos: +1 RE, superando su máximo de RE. Este punto se pierde al final '
          'del día si no es utilizado, y no se recupera una vez gastado. • 4 éxitos: +1RE, superando su máximo de RE. Este punto se pierde al final '
          'del día si no es utilizado, y no se recupera una vez gastado. El chequeo de Apariencia no gasta acción de combate. • 5 o más éxitos: +2 '
          'RE, superando su máximo de RE. Estos puntos se pierden al final de la sesión de juego, y no se recuperan una vez gastado. El chequeo de '
          'Apariencia no gasta acción de combate. Golpe de Gracia puede ser realizada un máximo de tres veces por día.',
  'combinaciones': 'Amagar, Ataque del Héroe, Buscar Debilidad, Cambio de Agarre, Carga Temeraria, Combate Cercano, Contraatacar, Desgarrar, Dos '
                   'Armas, Empalar, Esquivar Atacando, Golpe Bestial, Golpe Crítico, Golpe Crítico sin Armas, Golpe Experto, Half Swording, Puntos '
                   'Débiles, Salto, Tentar'},
 {'nombre': 'Golpe Sucio',
  'costo': 3,
  'carac': 'Prom. Agilidad/Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos', 'Combate sin Armas'],
  'con': 'cualquier arma cuerpo a cuerpo, Escudos y Combate sin Armas',
  'desc': 'Golpe poco noble y mal visto por algún caballero, consiste en cualquier ataque que venga bien en el calor del combate: rodillazo, codazo, '
          'cabezazo, empuñadura del arma, etc. Se realiza con +3 al Ataque y hace Fuerza/2+3 de daño, sin contar armadura y sin tomarse en cuenta '
          'para la Tabla de Heridas. No puede realizarse dos veces seguidas contra el mismo enemigo.',
  'combinaciones': 'Amagar, Ataque Feral, Ataque Rápido, Ataque Rápido con Armas Cortas, Ataque Rápido sin Armas, Combate Cercano, Contraatacar, '
                   'Desequilibrar (se obtiene el +3 Ataque de Golpe Sucio, realiza el daño de la maestría y suma el efecto de Desequilibrar), '
                   'Esquivar Atacando, Reposicionarse, Tentar'},
 {'nombre': 'Half Swording',
  'costo': 3,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Filo de una Mano (espada corta, espada normal, espada bastarda, katzbalger, cimitarra pesada) y Pesadas de dos Manos (espadón)',
  'desc': 'Se cambia la postura de las manos al atacar, agarrando con una o dos manos la hoja del arma, y golpeando con el pomo, guarda, empuñadura '
          'o punta. El daño hecho con la espada pasa a ser Contundente o Punzante, a decisión del jugador. Obtiene -1 al daño realizado. Se debe '
          'agarrar el arma con ambas manos.',
  'combinaciones': 'Amagar, Ataque Feral, Carga Temeraria, Contraatacar, Desestabilizar, Empalar, Esquivar Atacando, Golpe Bestial, Golpe Experto, '
                   'Golpe de Gracia, Golpe Sucio, Tentar'},
 {'nombre': 'Incapacitar',
  'costo': 3,
  'carac': 'Agilidad o Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas Arrojadizas', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Arcos y Ballestas'],
  'con': 'Armas de Asta (alabarda y lanza corta), Arrojadizas (todas), Filo de una Mano (todas), Pesadas de una Mano (todas), Arcos y Ballestas '
         '(todas)',
  'desc': 'El ataque va dirigido a una pierna del enemigo para enlentecer sus movimientos. El Ataque se realiza con -3 (ya considera el modificador '
          'por apuntar), y si tiene éxito realiza el daño del arma, y durante sus próximos dos turnos el objetivo no podrá realizar un Traslado '
          'Completo ni la maniobra Acortar Distancia; podrá utilizar una única acción por turno para traslado. Si el objetivo posee acciones extras '
          'solo para traslados (algunos animales y Criaturas Fantásticas), pierde una de esas acciones de cada turno que dure el efecto. Incapacitar '
          'puede ser utilizada con éxito una única vez por enemigo en una misma escena. No afecta criaturas grandes como Dragones.',
  'combinaciones': 'Buscar Debilidad, Desgarrar, Disparo Crítico, Esquivar Atacando, Golpe Crítico, Golpe Experto, Lanzar, Puntos Débiles, '
                   'Reposicionarse, Tiro Certero'},
 {'nombre': 'Lanzar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas Arrojadizas'],
  'con': 'Arrojadizas (cuchillo, dagas, hacha liviana de una mano, kukri)',
  'desc': 'Al atacar con esta maestría el jugador debe elegir si obtiene +3 daño en ese ataque o que no cuente modificador negativo por apuntar a '
          'una localización. Alcance máximo de 6 metros; no puede realizarse a distancia Larga ni Extrema. Puede ser utilizada hasta dos veces por '
          'turno con cuchillos, dagas y kukri, y 1 vez por turno con hacha liviana.',
  'combinaciones': 'Ataque Sorpresa, Incapacitar, Múltiples Dagas, Tiro certero'},
 {'nombre': 'Mantener a Distancia',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta'],
  'con': 'Armas de Asta (lanza corta)',
  'desc': 'Si el Ataque cuerpo a cuerpo es satisfactorio realiza el daño habitual del arma y el objetivo obtiene -3 al próximo ataque cuerpo a '
          'cuerpo que realice hacia el personaje. Este penalizador no se acumula si se ataca dos veces seguidas con la maestría al mismo objetivo. '
          'La regla de Alcance no se modifica: la Acción de Interrupción puede realizarse sólo en el primer intercambio de golpes (ver en Sistema de '
          'Combate). Mantener a Distancia no tiene efecto si el enemigo está utilizando un arma con un Alcance igual o mayor al de la lanza corta.',
  'combinaciones': 'Amagar, Ataque Rápido'},
 {'nombre': 'Múltiples Dagas',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas Arrojadizas'],
  'con': 'Arrojadizas (dagas y cuchillo)',
  'desc': 'El personaje puede realizar una tercera acción de Ataque para arrojar una daga o cuchillo. Este Ataque obtiene -3 y debe ser hecho luego '
          'de la primer o segunda acción del personaje, en su turno. El Alcance máximo es de 6 metros; no puede ser realizado a distancia Larga ni '
          'Extrema.',
  'combinaciones': 'Tiro Certero, Lanzar'},
 {'nombre': 'Múltiples Enemigos',
  'costo': 4,
  'carac': 'Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas Pesadas de dos Manos'],
  'con': 'Armas de Asta (alabarda) y Pesadas de dos Manos (todas)',
  'desc': 'El personaje intenta golpear cuerpo a cuerpo a dos enemigos que se encuentran juntos, con un solo y poderoso golpe. El personaje realiza '
          'una única tirada de Ataque hacia uno de los enemigos. Si dicho Ataque es satisfactorio hará el daño del arma, y la misma continuará el '
          'golpe hacia el segundo enemigo. El valor de este segundo Ataque es igual al de la primera tirada, con -3. Si el segundo objetivo recibe '
          'el golpe, el daño será el mismo que el recibido por el primer objetivo, restando 4. Si el primer enemigo defiende satisfactoriamente el '
          'ataque, el segundo objetivo no deberá hacerlo, a menos que dicha Defensa sea con Esquivar. En ese caso el segundo enemigo deberá defender '
          'el ataque, contando el -3 al mismo, pero sin modificador al daño en caso de recibir el golpe.',
  'combinaciones': 'Ataque Feral, Cambio de Agarre, Golpe Bestial'},
 {'nombre': 'Puntos Débiles',
  'costo': 4,
  'carac': 'Prom. Agilidad/Percepción',
  'tipo': 'ataque',
  'armas': ['Armas de Filo de una Mano'],
  'con': 'Filo una Mano (cuchillo, dagas, daga de zurdos, estilete, katar, kukri, espada corta, cimitarra liviana)',
  'desc': 'El ataque es realizado a los puntos débiles de la armadura, tales como articulaciones, flancos, etc. Al atacar con esta maestría reduce 1 '
          'Nivel la armadura del objetivo en ese golpe. Con Espada Corta no pueden realizarse dos ataques seguidos con esta maestría.',
  'combinaciones': 'Amagar, Ataque Feral, Ataque Preciso, Ataque del Héroe, Ataque Sorpresa, Buscar Debilidad, Contraatacar, Esquivar Atacando, '
                   'Golpe Crítico, Golpe Experto, Golpe de Gracia, Incapacitar, Reposicionarse, Tentar'},
 {'nombre': 'Reposicionarse',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Combate sin Armas'],
  'con': 'Armas de Asta (bastón y lanza corta), Combate sin Armas, Filo de una Mano (todas), Pesadas de una Mano (hacha liviana de una mano)',
  'desc': 'Maestría de Interrupción. El personaje debe declarar que utilizará esta maestría en el momento que un enemigo lo ataca cuerpo a cuerpo, '
          'antes de ver la tirada de Ataque del oponente. Debe realizar la tirada normal de Defensa (con cualquier arma o escudo, Esquivar o con '
          'cualquier Maestría de Defensa) y si es exitosa utilizará Reposicionarse para atacar. Si el ataque es satisfactorio, hará el daño del arma '
          'y el personaje podrá moverse 1 traslado (hasta 6 metros) en cualquier dirección. El personaje que realiza Reposicionarse pierde una '
          'acción de su próximo turno, a menos que gaste 1RE; en ese caso, no gastará la acción correspondiente. Esto puede realizarse una única vez '
          'por Ronda Completa de Turnos, y solo si Reposicionarse no se combina con ninguna otra maestría en ese ataque. Esta maestría puede ser '
          'realizada un máximo de dos veces antes que llegue el nuevo turno del personaje, y en dicho caso no actuará pues ya habrá gastado sus dos '
          'acciones en atacar fuera de turno. Si el personaje no defiende el ataque del enemigo no podrá realizar Reposicionarse, por lo que no '
          'perderá la acción correspondiente.',
  'combinaciones': 'Amagar, Ataque Preciso, Desequilibrar, Desgarrar, Dos Armas, Esquivar Atacando, Golpe Crítico, Golpe Crítico sin Armas, Golpe '
                   'Experto, Golpe Sucio, Incapacitar, Puntos Débiles, Tentar, Tropezar'},
 {'nombre': 'Salto',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano'],
  'con': 'Armas de Asta (lanza corta) y Filo de una Mano (espada corta)',
  'desc': 'El personaje toma carrera y salta, ejecutando el ataque en el aire o al momento de caer; el mismo será Punzante, con armas como la lanza '
          'y espada corta. Debe gastar una de sus acciones en trasladarse, a menos que realice la maniobra Acortar Distancia (ver en Sistema de '
          'Combate). El personaje obtiene +3 en ese Ataque y +3 al daño realizado. Si es atacado en esa misma acción por una Maestría de '
          'Interrupción obtiene -3 a dicha Defensa. Esta maestría tendrá limitaciones en lugares cerrados sin espacio para maniobrar o cuando el '
          'enemigo esté combatiendo contra otros aliados.',
  'combinaciones': 'Ataque Feral, Ataque del Héroe, Ataque Preciso, Empalar, Golpe Crítico, Golpe Experto'},
 {'nombre': 'Tentar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Combate sin Armas'],
  'con': 'cualquier arma cuerpo a cuerpo y Combate sin Armas',
  'desc': 'Maestría de Interrupción. El personaje hace creer a su enemigo que su defensa está abierta, y que se encuentra vulnerable al próximo '
          'ataque cuerpo a cuerpo. El personaje debe declarar que utilizará esta maestría en el momento que es atacado cuerpo a cuerpo, antes de '
          'conocer la tirada de Ataque del enemigo. Debe realizar la tirada normal de Defensa con un modificador negativo de -2 (con cualquier arma, '
          'escudo o Esquivar, o con cualquier Maestría de Defensa), y si es exitosa utilizará Tentar para atacar. Este ataque obtiene un modificador '
          'positivo igual a la mitad de la Inteligencia del personaje, redondeado hacia abajo. Como toda Acción de Interrupción, el personaje que '
          'ataca con Tentar pierde una acción de su siguiente turno. Tentar no puede realizarse dos veces seguidas ni más de 3 veces por enemigo. El '
          'jugador con esta maestría puede utilizar una de sus acciones para gastar 1 RE y realizar un chequeo de Coraje enfrentado con un enemigo '
          'humano de su elección que se encuentre a un máximo de 12 metros, y que pueda verlo. Si el personaje gana el chequeo, el objetivo deberá '
          'intentar atacarlo cuerpo a cuerpo en su próximo turno.',
  'combinaciones': 'Agarrar, Amagar, Cambio de Agarre, Controlar, Desgarrar, Dos Armas, Esquivar Atacando, Golpe Crítico, Golpe Crítico sin Armas, '
                   'Golpe Experto, Golpe de Gracia, Golpe Sucio, Half Swording, Puntos Débiles, Reposicionarse, Tropezar'},
 {'nombre': 'Tiro Certero',
  'costo': 4,
  'carac': 'Prom. Agilidad/Percepción',
  'tipo': 'ataque',
  'armas': ['Armas Arrojadizas', 'Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo, arco largo, honda, ballestas, cerbatana) y Arrojadizas (lanza corta, cuchillo, dagas y kukri)',
  'desc': 'Reduce 1 Nivel la armadura del objetivo en ese golpe. El ataque es realizado a los puntos débiles de la armadura, tales como '
          'articulaciones, flancos, etc. El Alcance máximo de Tiro Certero es de 15 metros para arcos, ballestas y lanza corta, y 6 metros para el '
          'resto de las armas arrojadizas.',
  'combinaciones': 'Ataque Sorpresa, Arquería Ecuestre, Disparo Cercano, Disparo Crítico, Incapacitar, Lanzar'},
 {'nombre': 'Tiro Largo',
  'costo': 3,
  'carac': 'Prom. Agilidad/Fuerza',
  'tipo': 'ataque',
  'armas': ['Armas Arrojadizas'],
  'con': 'Arrojadizas (lanza corta)',
  'desc': 'Maestría con la lanza corta como Arma Arrojadiza. Se obtiene +3 al daño en ataques a distancia y el Alcance de la lanza como arma '
          'arrojadiza pasa a ser 25mts.',
  'combinaciones': 'Tiro Certero'},
 {'nombre': 'Tiro Rápido',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Arcos y Ballestas'],
  'con': 'Arcos y Ballestas (arco corto, arco recurvo y arco largo)',
  'desc': 'El personaje puede realizar una tercera acción para atacar a distancia con un arco. Este Ataque obtiene un modificador negativo de -5 y '
          'debe ser hecho luego de la primer o segunda acción del turno. Si se realiza con arco corto el modificador es -3. Tiro Rápido no puede ser '
          'realizado con ballestas.',
  'combinaciones': 'Arquería Ecuestre'},
 {'nombre': 'Tropezar',
  'costo': 3,
  'carac': 'Agilidad',
  'tipo': 'ataque',
  'armas': ['Armas de Asta', 'Combate sin Armas'],
  'con': 'Combate sin Armas y Armas de Asta (alabarda, bastón y lanza corta)',
  'desc': 'El personaje realiza un ataque cuerpo a cuerpo para intentar tirar a su enemigo al suelo. De ser efectivo, el ataque no realiza daño y el '
          'objetivo cae al piso; para levantarse deberá gastar una acción de su turno. Tropezar no puede ser realizada más de dos veces efectivas a '
          'un mismo enemigo, en una misma escena.',
  'combinaciones': 'Amagar, Combate Cercano, Contraatacar, Esquivar Atacando, Reposicionarse, Tentar'},
 {'nombre': 'Absorber Golpe',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'defensa',
  'armas': ['Combate sin Armas'],
  'con': 'Combate sin Armas',
  'desc': 'Utilizada al defender con Combate sin Armas el ataque de un oponente también desarmado. Al defender con esta maestría no se reciben '
          'puntos de daño, a diferencia de la defensa convencional con Combate sin Armas. En su turno, el personaje con Absorber Golpe puede '
          'utilizar 1 RE (sin gastar acción) para que durante una ronda completa (hasta que inicie su turno siguiente) el Valor Crítico 2 a la '
          'cabeza sea igual al Valor Crítico 1. Podrá realizar esta habilidad una sola vez por escena y tendrá efecto solo contra golpes realizados '
          'por un enemigo sin armas.',
  'combinaciones': 'Provocar'},
 {'nombre': 'Defender Aliado',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'defensa',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de dos Manos', 'Escudos'],
  'con': 'Armas de Asta (alabarda, bastón y lanza corta), Escudos, Filo de una Mano (todas) y Pesadas de dos Manos (espadón)',
  'desc': 'El personaje debe gastar la última acción de su turno en elegir un aliado que se encuentre junto a él. Podrá defender el próximo ataque '
          'cuerpo a cuerpo que vaya dirigido al objetivo como si fuese dirigido a sí mismo. Durante la acción gastada podrá realizar una acción '
          'corta, como tomar una poción o hierba, realizar Grito de Guerra, Voz de Comando o colocarse en Posición Defensiva. La tirada de Defensa '
          'debe ser realizada con la maestría Defender Aliado, tomando en cuenta bonificadores de escudo, Posición Defensiva, etc. Si un personaje '
          'posee Defender Aliado y está utilizando un escudo (todos excepto la rodela) podrá dar +3 en Defensa a un aliado que se encuentre junto a '
          'él. Todo ataque a distancia hacia ese aliado obtiene -3 Ataque. No es necesario haber activado la maestría para obtener los beneficios de '
          'este efecto, y el mismo durará mientras el personaje se encuentre combatiendo al lado del aliado.',
  'combinaciones': 'Cambio de Agarre, Defensa Agresiva, Defensa Infranqueable, Muro de Acero, Provocar'},
 {'nombre': 'Defensa Agresiva',
  'costo': 3,
  'carac': 'Fuerza',
  'tipo': 'defensa',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos', 'Combate sin Armas'],
  'con': 'cualquier tipo de arma cuerpo a cuerpo, Combate sin Armas y Escudos',
  'desc': 'El personaje defiende un ataque cuerpo a cuerpo de manera agresiva, golpeando el arma hacia un costado de forma violenta o pegándole al '
          'enemigo para realizar el daño. Para lograr el efecto de Defensa Agresiva el personaje debe estar en Posición Defensiva y bloquear con '
          'esta maestría. Si cualquiera de las dos primeras defensas es satisfactoria, el personaje realiza daño al atacante igual a la mitad de su '
          'Fuerza, sin contar armadura ni tomarse en cuenta para la Tabla de Heridas.',
  'combinaciones': 'Cambio de Agarre, Defender Aliado, Defensa Infranqueable, Provocar'},
 {'nombre': 'Defensa Infranqueable',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'defensa',
  'armas': ['Escudos'],
  'con': 'Escudos (todos)',
  'desc': 'Al gastar puntos de RE para aumentar una tirada de Defensa con Escudo, el personaje obtiene +2 de Defensa por cada punto de RE que '
          'utilice, hasta un máximo de 4 RE (+8 Defensa).',
  'combinaciones': 'Defender Aliado, Defensa Agresiva, Provocar'},
 {'nombre': 'Muro de Acero',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'defensa',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos'],
  'con': 'Filo de una Mano (todas), Armas de Asta (alabarda y lanza corta), Pesadas de una Mano (hachas de una mano) y Pesadas de dos Manos (espadón '
         'y hacha de dos manos)',
  'desc': 'El personaje bloquea con esta maestría, realizando al mismo tiempo una pequeña herida al atacante. Cada vez que bloquee con éxito un '
          'ataque cuerpo a cuerpo, realiza 2 punto de daño al enemigo, sin contar armadura. Para que tenga efecto, el personaje debe utilizar un '
          'arma Filo o Punzante con Alcance igual o mayor al arma del atacante.',
  'combinaciones': 'Cambio de Agarre, Defender Aliado, Provocar'},
 {'nombre': 'Provocar',
  'costo': 4,
  'carac': 'Agilidad',
  'tipo': 'defensa',
  'armas': ['Armas de Asta', 'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos', 'Escudos', 'Combate sin Armas'],
  'con': 'cualquier tipo de arma cuerpo a cuerpo, Combate sin Armas y Escudos',
  'desc': 'El personaje se dedica a tentar y burlar a su adversario con comentarios provocadores, intentando así que pierda concentración y erre sus '
          'ataques. El jugador debe declarar que defenderá con Provocar antes de ver la tirada de Ataque del enemigo. Si la Defensa con Provocar es '
          'satisfactoria, el enemigo obtiene un modificador negativo en su próxima tirada de Ataque o Defensa (la que sea primero) realizada antes '
          'del final de su próximo turno. El modificador negativo será Apariencia/2 (redondeado hacia abajo) del personaje que realiza Provocar. Un '
          'mismo enemigo no puede ser afectado por Provocar más de tres veces en una escena.',
  'combinaciones': 'Absorber Golpe, Cambio de Agarre, Defender Aliado, Defensa Agresiva, Defensa Infranqueable, Dos Armas, Muro de Acero'}]

CANCIONES = [{'nombre': 'Balada de Trian',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Etiqueta o Elocuencia (a elección del bardo) por una escena.'},
 {'nombre': 'Canción de Arween',
  'como': 'Voz e Instrumento',
  'minimo': 5,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 Fuerza o +1 Coraje (a elección del bardo) por una escena. Canción de Arween '
                 'puede ser interpretada con éxito una única vez por día.'},
 {'nombre': 'Canción de Prunn',
  'como': 'Voz e instrumento',
  'minimo': 5,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 Agilidad o +1 Coraje (a elección del bardo) por una escena. Canción de '
                 'Prunn puede ser interpretada con éxito una única vez por día.'},
 {'nombre': 'Canción de Varyamo',
  'como': 'Voz e instrumento',
  'minimo': 5,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 Inteligencia o +1 Sabiduría (a elección del bardo) por una escena. Canción '
                 'de Varyamo puede ser interpretada con éxito una única vez por día.'},
 {'nombre': 'Canción de Taberna Ceotana',
  'como': 'Instrumento',
  'minimo': 3,
  'descripcion': 'Hasta 4 objetivos obtienen +1 al daño realizado con Combate sin Armas. La canción es instrumental, y mantiene su efecto mientras '
                 'el personaje siga tocando.'},
 {'nombre': 'Canto Épico',
  'como': 'Voz',
  'minimo': 5,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Ataque o Defensa (a elección del bardo) por una escena. Si obtiene 3 o más '
                 'éxitos en la tirada de Música: +1RE a un objetivo (puede ser el propio personaje); este punto de RE debe ser utilizado para '
                 'afectar tiradas de Ataque, Defensa, activar Especializaciones o Ventajas de combate, o repetir tiradas en la Tabla de Heridas.'},
 {'nombre': 'Cantos al atardecer',
  'como': 'Voz e instrumento',
  'minimo': 3,
  'descripcion': 'Recupera 1 punto de RE y cura 1d6+4 Puntos de Vida a un objetivo (puede ser el propio personaje); no otorga RE extra, por lo que '
                 'no puede superar la RE máxima del personaje. Cantos al atardecer puede ser interpretada con éxito una única vez por día, y no '
                 'puede ser hecha en combate.'},
 {'nombre': 'Cantos Religiosos',
  'como': 'Voz',
  'minimo': 5,
  'descripcion': 'El personaje y hasta 2 aliados de Fe 4 o más obtienen +1 tiradas de Rezo por una escena, y uno de los objetivos recupera 1 Punto '
                 'de Rezo. Cantos Religiosos puede ser interpretada con éxito una única vez por día.'},
 {'nombre': '¡Cuevas y Trolls!',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Discreción, Atletismo o chequeos de Agilidad (a elección del bardo), por '
                 'una escena.'},
 {'nombre': 'El campesino de Fianna Ban',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 a chequeos de Coraje por una escena.'},
 {'nombre': 'El halcón y el dragón',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a chequeos de Percepción por una escena. Si la tirada de Música resulta en 3 éxitos, el '
                 'personaje interpretó la canción obtiene +2 en lugar de +1.'},
 {'nombre': 'El rey y el curandero',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Medicina o Hierbas y Pociones (a elección del bardo), durante una escena.'},
 {'nombre': 'El último combate de Gurdan-Dur',
  'como': 'Voz',
  'minimo': 7,
  'descripcion': 'El bardo obtiene tantos Dados de Heroísmo como éxitos en la tirada de Música (incluido 1). Puede repartir estos dados entre '
                 'cualquier número de aliados que lo estén escuchando; una misma persona (incluido el bardo), no puede recibir más de 2 dados. '
                 'Durante esa escena, cualquiera que posea un Dado de Heroísmo puede gastarlo para agregar +1d6 a una tirada de daño de un arma '
                 'cuerpo a cuerpo o a distancia; puede utilizar un solo dado por ataque. Los dados que no sean utilizados se pierden al final de la '
                 'escena. El último combate de Gurdan-Dur puede ser interpretada con éxito (al menos 1 éxito) una única vez por día.'},
 {'nombre': 'Furia de Mirwood',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El bardo obtiene +1 a tiradas de Intimidar por una escena, y los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando '
                 'como no-éxitos).'},
 {'nombre': 'La balada del Sombranegra',
  'como': 'Voz e instrumento (cuerda)',
  'minimo': 7,
  'descripcion': 'Esta difícil y compleja canción impresionará a cualquier audiencia que la escuche. Requiere 3 o más éxitos de Música para que '
                 'tenga efecto. El personaje obtiene +2 RE para utilizar en cualquier tirada social durante esa escena; se pierden al final de la '
                 'misma si no son utilizados. Obtiene +1 RE extra por cada éxito obtenido por encima del tercero. La Balada del Sombranegra no puede '
                 'ser realizada en combate.'},
 {'nombre': 'La batalla de Dolmen',
  'como': 'Voz, o voz e instrumento',
  'minimo': 6,
  'descripcion': 'El personaje y hasta 2 objetivos obtienen +1 a los VC1 y VC2 a todas las localizaciones, por una es- cena. Si la tirada de Música '
                 'resulta en 3 o más éxitos, el efecto será +2 a los VC1 y VC2. Si la canción es interpretada con voz e instrumento, además recupera '
                 '1d6+2 Puntos de Vida a cada objetivo. La batalla de Dolmen puede ser interpretada con éxito una única vez por día.'},
 {'nombre': 'La Dama del Bosque',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Conocimiento sobre Animales, Montar, Cetrería o Supervivencia (a elección '
                 'del bardo), por una escena.'},
 {'nombre': 'La Luz de Nilderon',
  'como': 'Voz e instrumento (cuerda o viento)',
  'minimo': 3,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 Apariencia por una escena.'},
 {'nombre': 'La muerte de Drogenrur',
  'como': 'Voz',
  'minimo': 6,
  'descripcion': 'El personaje y tantos aliados como éxitos en la tirada de Música realizan +1 daño contra Dragones y Criaturas Fantásticas, por una '
                 'escena. Si la tirada de Música resulta en 4 o más éxitos, uno de los objetivos realizará +2 daño contra esas criaturas, en lugar '
                 'de +1'},
 {'nombre': 'La Orden de Rogensun',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados pueden repetir gratis un chequeo de Coraje que hayan fallado previamente en esa escena y quedarse '
                 'con el mejor resultado; deben realizar el nuevo chequeo en el momento que el bardo interpreta la canción.'},
 {'nombre': 'La Suerte de un Pookah',
  'como': 'Voz',
  'minimo': 5,
  'descripcion': 'Un objetivo (puede ser el propio personaje) obtiene +1 RE por una escena. La Suerte de un Pookah puede ser interpretada con éxito '
                 'una única vez por escena, y hasta 3 veces por día.'},
 {'nombre': 'Tres Pookahs',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas que requieran algún tipo de motricidad fina, como Manualidades, Herrería, '
                 'Forzar Mecanismos o Trampas (para armarlas o desarmarlas), durante una escena.'},
 {'nombre': 'Versos de biblioteca',
  'como': 'Voz',
  'minimo': 3,
  'descripcion': 'El personaje y hasta 3 aliados obtienen +1 a tiradas de Conocimiento Religioso, Conocimiento sobre Criaturas Fantásticas, '
                 'Conocimiento sobre Dragones, Historias y Leyendas o Teoría de la Magia (a elección del bardo), durante una escena.'},
 {'nombre': 'Versos intimidantes',
  'como': 'Voz',
  'minimo': 6,
  'descripcion': 'El personaje dedica su canto a un objetivo humano que pueda escucharlo y verlo; éste debe realizar un chequeo de Coraje de 3 '
                 'éxitos. Si no lo supera obtiene -2 a toda acción que realice contra el personaje (excepto tiradas de daño o Defensa), durante esa '
                 'escena. Una misma persona no puede ser objetivo de Versos Intimidantes más de una vez por día. Si una persona supera el chequeo de '
                 'Coraje con 4 o más éxitos, no podrá ser objetivo de Versos Intimidantes nuevamente durante una semana.'},
 {'nombre': 'Versos Paganos',
  'como': 'Voz',
  'minimo': 5,
  'descripcion': 'Un objetivo de Fe 1 o 2 (puede ser el propio personaje) obtiene +1 a tiradas de Magia por una escena. Esta canción tiene claros '
                 'componentes de brujería y hechicería, por lo que puede llamar poderosamente la atención en personas muy religiosas. Una misma '
                 'persona no puede ser objetivo de Versos Paganos más de una vez por día.'}]

CANCIONES_POR_NIVEL = {3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 7, 9: 10, 10: 15, 11: 20}

RELIGIONES = {'Dios Único': {'dioses': ['Dios Único']},
 'Dios Blanco': {'dioses': ['Dios Blanco']},
 'Dioses de Snoteikan': {'dioses': ['Blodgur', 'Aerys', 'Holtreinn', 'Veidimar']},
 'Dioses de Gemiland': {'dioses': ['Iverna', 'Yogf', 'Mielath']},
 'Dioses de Ceotenth': {'dioses': ['Mathaire', 'Lightvan', 'Oiche', 'Slainrath']},
 'Dioses del Este': {'dioses': ['Ors', 'Gijnin', 'Gargavvan', 'Hugrr', 'Multure', 'Valathea']}}

RELIGIONES_PUEBLO = {'Antiriano': ['Dios Único', 'Dioses del Este', 'Dioses de Ceotenth', 'Dioses de Gemiland'],
 'Athrian': ['Dios Blanco'],
 'Ceotano': ['Dioses de Ceotenth', 'Dios Único'],
 'Gemilanés': ['Dioses de Gemiland'],
 'Gragdaraz': ['Dioses del Este', 'Dios Único', 'Dios Blanco'],
 'Haerviliano': ['Dios Único'],
 'Montañés': ['Dioses del Este', 'Dioses de Gemiland', 'Dios Único'],
 'Ninniel': ['Dios Único', 'Dioses de Ceotenth'],
 'Snoteikano': ['Dioses de Snoteikan']}

BENDICIONES = [{'id': 'dios_unico_dios_unico_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dios_unico_dios_unico_escudo_divino',
  'nombre': 'Escudo Divino',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje debe estar utilizando un escudo en una de sus manos. Obtiene 2 Dados de Protección Divina, los cuales podrá utilizar '
                 'durante la duración de la bendición para sumar +1d6 a una de sus tiradas de Defensa con el escudo, o para dar -1d6 a una tirada de '
                 'Ataque con un arma a distancia realizada hacia él. Debe decidir el uso de este dado luego de la tirada de Ataque del enemigo, pero '
                 'antes de la tirada de daño. Una vez gastados todos los dados, la bendición se termina. Los dados no utilizados se pierden al '
                 'finalizar la escena. Podrá utilizar un único dado por vez. Un arquero ataca al personaje, y el objetivo de su tirada es 10. '
                 'Realiza el ataque, y obtiene 2, 8 y 9: 3 éxitos. Pero el personaje tiene un Dado de Protección Divina, y decide utilizarlo para '
                 'afectar la tirada de su enemigo. Obtiene un 4 en la tirada con dicho dado, por lo que el objetivo del arquero pasa a ser 6, y su '
                 'tirada resulta finalmente en 1 éxito, errando inofensivamente el flechazo. En otro ejemplo, el personaje es atacado cuerpo a '
                 'cuerpo por un enorme Troll: la criatura obtiene 24 en su tirada total de Ataque, y la Defensa del personaje resulta en 22. Antes '
                 'de conocer el doloroso resultado del golpe, decide utilizar su Dado de Protección Divina: obtiene 3 en el d6, y su Defensa pasa a '
                 'ser 25, deteniendo con su escudo el furioso ataque.'},
 {'id': 'dios_unico_dios_unico_fe_en_dios',
  'nombre': 'Fe en Dios',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en Dios puede realizarse con éxito una sola vez '
                 'por escena.'},
 {'id': 'dios_unico_dios_unico_furia_divina',
  'nombre': 'Furia Divina',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '3',
  'duracion': 'rondas igual al número de éxitos de Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +3 a todo ataque que realice hacia enemigos que hayan atacado a un aliado o a él mismo en esa escena. Puede '
                 'utilizar 1RE o 1 Punto de Rezo para reducir 1 Nivel la armadura del enemigo o sumar +1d6 daño en un ataque cuerpo a cuerpo; debe '
                 'decidir cualquiera de estos efecto luego de la tirada de ataque, antes de la tirada de daño. Esta última habilidad puede ser '
                 'utilizada una única vez por turno.'},
 {'id': 'dios_unico_dios_unico_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dios_unico_dios_unico_justicia_divina',
  'nombre': 'Justicia Divina',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en todo ataque con armas durante una escena; realiza +1 daño adicional a enemigos que hayan utilizado '
                 'cualquier hechizo (de cualquier tipo de magia) contra él o cualquier aliado, en esa escena. Si el personaje tiene Fe 5 podrá '
                 'repetir tiradas de Ataque contra enemigo que utilicen Magia Negra, con 1 RE. El personaje realiza +1 daño adicional a criaturas '
                 'invocadas o controladas por un mago.'},
 {'id': 'dios_unico_dios_unico_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dios_unico_dios_unico_proteccion_del_fiel',
  'nombre': 'Protección del Fiel',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición (costo: 1 Punto de Rezo) o un aliado de Fe 3 o más en un radio de 12 metros (costo: 2 Puntos de '
              'Rezo)',
  'descripcion': 'Durante la duración de la bendición el objetivo podrá repetir una tirada en la Tabla de Heridas y quedarse con el mejor resultado; '
                 'puede gastar 1 RE para anular ambas tiradas luego de ver los resultados. Este efecto puede ser realizado una única vez, y la '
                 'bendición termina cuando eso suceda. Si Protección del Fiel se realiza gastando 1 Punto de Rezo adicional, el efecto pasa a ser el '
                 'siguiente: anula la próxima tirada en la Tabla de Heridas del objetivo en esa escena, y la bendición se termina cuando eso '
                 'suceda.'},
 {'id': 'dios_unico_dios_unico_proteccion_contra_la_oscuridad',
  'nombre': 'Protección contra la Oscuridad',
  'religion': 'Dios Único',
  'dios': 'Dios Único',
  'costo_rezo': '2 o 3',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y todo aliado de Fe 2 o más en un radio de 6 metros '
              '(costo: 3 Puntos de Rezo)',
  'descripcion': 'Los objetivos obtienen +1 Ataque y +1 Defensa contra Criaturas Fantásticas y Dragones y +1 a chequeos de Coraje al enfrentarse a '
                 'dichos enemigos. Reduce 1 Nivel la armadura en todo ataque realizado con armas hacia Criaturas Fantástica y Dragones. El personaje '
                 'que realizó la bendición puede gastar 1 RE para sumar +2 daño en ataques que realice hacia Criaturas Fantásticas y Dragones '
                 'durante una ronda, u obtener +3 Defensa contra estas criaturas, por una ronda. Activar este efecto no gasta acciones, pero debe '
                 'hacerlo en su turno. Puede activar este efecto una única vez (y con una sola opción) durante la duración de la bendición.'},
 {'id': 'dios_blanco_dios_blanco_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dios_blanco_dios_blanco_bendicion_de_la_tranquilidad',
  'nombre': 'Bendición de la Tranquilidad',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje y hasta 4 aliados en un radio de 6 metros',
  'descripcion': 'Los objetivos recuperan 1d6+2 Puntos de Vida y obtienen +1 a tiradas de Leer y Escribir, Herrería, Cocinar, Hierbas y Pociones y '
                 'Manualidades durante una escena. Un único objetivo de Fe 4 o 5 puede realizar un chequeo de Coraje + Sabiduría. Si obtiene 3 o más '
                 'éxitos recupera 1 RE, sin superar su máximo. Bendición de la Tranquilidad no puede ser realizada durante el combate.'},
 {'id': 'dios_blanco_dios_blanco_curacion_del_dios_blanco',
  'nombre': 'Curación del Dios Blanco',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2, 3 o 4',
  'duracion': 'ver descripción',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'ver descripción',
  'descripcion': 'La bendición tiene tres posibles efectos, y se deberá elegir uno de ellos al momento de realizarla: 1. Recupera 1d6+6 Puntos de '
                 'Vida al personaje o a un aliado que pueda tocar. Si el objetivo tiene Fe 2 a 5, otorga +6 al VC2 a cualquier localización, por una '
                 'ronda. Costo: 2 Puntos de Rezo. 2. Puede hacer objetivo a una persona o animal que se esté desangrando: recupera 3d6 Puntos de '
                 'Sangrado (costo: 2 Puntos de Rezo), 4d6 Puntos de Sangrado (costo: 3 Puntos de Rezo) o 5d6 Puntos de Sangrado (costo: 4 Puntos de '
                 'Rezo). El personaje debe estar tocando al objetivo. 3. Puede utilizarse fuera de combate en lugar de la habilidad Medicina, en un '
                 'objetivo cualquiera, para recuperar 5 Puntos de Vida instantáneamente y retirar durante el próximo día un punto de un modificador '
                 'negativo a una Característica. Si el modificador es permanente vuelve a afectar al personaje luego de transcurrido el efecto de la '
                 'bendición. La recuperación de Puntos de Vida de Medicina se hará de la forma habitual (luego del descanso). Costo: 2 Puntos de '
                 'Rezo.'},
 {'id': 'dios_blanco_dios_blanco_escudo_de_fe',
  'nombre': 'Escudo de Fe',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +1 a todas las tiradas de Defensa cuerpo a cuerpo, y todo ataque a distancia hacia él obtiene -1. Durante la '
                 'duración de la bendición puede repetir una tirada de Defensa sin gastar RE y quedarse con el mejor resultado.'},
 {'id': 'dios_blanco_dios_blanco_fe_en_el_dios_blanco',
  'nombre': 'Fe en el Dios Blanco',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en el Dios Blanco puede realizarse con éxito una '
                 'sola vez por escena.'},
 {'id': 'dios_blanco_dios_blanco_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dios_blanco_dios_blanco_proteccion_del_dios_blanco',
  'nombre': 'Protección del Dios Blanco',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': 'ver descripción',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 1 Punto de Rezo) o un aliado de Fe 3 o más en un radio de 12 metros (costo: 2 Puntos de '
              'Rezo)',
  'descripcion': 'Durante la duración de la bendición el objetivo podrá repetir una tirada en la Tabla de Heridas y quedarse con el mejor resultado; '
                 'puede gastar 1 RE para anular ambas tiradas luego de ver los resultados. Este efecto puede ser realizado una única vez, y la '
                 'bendición termina cuando eso suceda. Si la bendición se realiza gastando 1 Puntos de Rezo extra, el objetivo obtiene el siguiente '
                 'efecto adicional: +2 a los Valores Críticos 1 y 2 a todas las localizaciones durante una escena. Este efecto no se termina si el '
                 'objetivo utiliza la habilidad del párrafo anterior.'},
 {'id': 'dios_blanco_dios_blanco_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dios_blanco_dios_blanco_proteccion_contra_la_oscuridad',
  'nombre': 'Protección contra la Oscuridad',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2 o 3',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y todo aliado de Fe 2 o más en un radio de 6 metros '
              '(costo: 3 Puntos de Rezo)',
  'descripcion': 'Los objetivos obtienen +1 Ataque y +1 Defensa contra Criaturas Fantásticas y Dragones y +1 a chequeos de Coraje al enfrentarse a '
                 'dichos enemigos. Reduce 1 Nivel la armadura en todo ataque realizado con armas hacia Criaturas Fantástica y Dragones. El personaje '
                 'que realizó la bendición puede gastar 1 RE para sumar +2 daño en ataques que realice hacia Criaturas Fantásticas y Dragones '
                 'durante una ronda, u obtener +3 Defensa contra estas criaturas, por una ronda. Activar este efecto no gasta acciones, pero debe '
                 'hacerlo en su turno. Puede activar este efecto una única vez (y con una sola opción) durante la duración de la bendición.'},
 {'id': 'dios_blanco_dios_blanco_salvacion_divina',
  'nombre': 'Salvación Divina',
  'religion': 'Dios Blanco',
  'dios': 'Dios Blanco',
  'costo_rezo': '2 o 3',
  'duracion': '1 ronda (2 Puntos de Rezo) o 2 rondas (3 Puntos de Rezo)',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +6 a todas sus tiradas de Defensa. Todo ataque con proyectiles realizado hacia el personaje obtiene -6. El '
                 'efecto de Salvación Divina termina si el personaje realiza daño o una acción hostil contra cualquier enemigo. Salvación Divina '
                 'puede ser utilizada con éxito una única vez por día.'},
 {'id': 'dioses_de_snoteikan_blodgur_fe_en_blodgur',
  'nombre': 'Fe en Blodgur',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Blodgur',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en Blodgur puede realizarse con éxito una sola '
                 'vez por escena.'},
 {'id': 'dioses_de_snoteikan_blodgur_furia_de_blodgur',
  'nombre': 'Furia de Blodgur',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Blodgur',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 1 Punto de Rezo) o a un aliado de Fe 2 o más en un radio de 6 metros (costo: 2 Puntos '
              'de Rezo)',
  'descripcion': 'El objetivo puede repetir una tirada de Ataque cuerpo a cuerpo sin gastar RE, y quedarse con el mejor resultado; puede decidir su '
                 'uso luego de ver la tirada de Defensa del enemigo. Este efecto puede ser realizado una única vez durante la duración de la '
                 'bendición, y ésta se termina cuando eso suceda.'},
 {'id': 'dioses_de_snoteikan_blodgur_ofrenda_de_sangre',
  'nombre': 'Ofrenda de Sangre',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Blodgur',
  'costo_rezo': '3',
  'duracion': 'un día',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje pinta un arma cuerpo a cuerpo con su sangre, quitándose 4 Puntos de Vida. Obtiene +1 Ataque y +1 al daño realizado '
                 'con dicha arma, y repite gratis las tiradas de Ataque que resulten en Pifia. Una vez por escena puede utilizar 1 RE para sumar '
                 '+1d6 al daño en un ataque. Puede decidir este efecto luego de la tirada de daño, pero antes de conocer su efecto.'},
 {'id': 'dioses_de_snoteikan_blodgur_muerte_gloriosa',
  'nombre': 'Muerte Gloriosa',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Blodgur',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Si el personaje llega a 0 Puntos de Vida y comienza a perder Puntos de Sangrado o muere en combate, hasta 5 aliados en un radio de '
                 '20 metros obtienen +3 a tiradas de Ataque y +1 al daño realizado en ataques cuerpo a cuerpo, por 3 rondas. Si los aliados '
                 'objetivos rezan a los dioses de Snoteikan y tienen Fe 4 o 5, la duración de este efecto será por el resto de la escena. La '
                 'bendición no tiene efecto si el personaje se autoinflinge la herida que le provoca llegar a 0 Puntos de Vida. Muerte Gloriosa debe '
                 'realizarse en una de las acciones del personaje, previo a su caída o muerte; en vez de eso, puede realizarse en el mismo momento '
                 'que el personaje cae, con costo de 2 Puntos de Rezo en lugar de 1.'},
 {'id': 'dioses_de_snoteikan_blodgur_sacrificio_a_blodgur',
  'nombre': 'Sacrificio a Blodgur',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Blodgur',
  'costo_rezo': '3 o 4',
  'duracion': 'un día',
  'preparacion': 'media hora',
  'objetivo': 'el personaje que realiza la bendición (costo: 3 Puntos de Rezo) o el personaje o 2 aliados de Fe 3 o más que se participen del ritual '
              '(costo: 4 Puntos de Rezo)',
  'descripcion': 'Se debe sacrificar un animal mediano o grande en honor a Blodgur, o una persona voluntaria debe quitarse 15 Puntos de Vida. Los '
                 'objetivos obtienen +1 o +2 RE (2 o 3 éxitos en la tirada de Rezo, respectivamente), +1 Coraje, los 20 obtenidos en chequeos de '
                 'Coraje no restan éxitos (siguen contando como no-éxitos) y pueden repetirse dichos chequeos con 1 RE. La RE obtenida se pierde si '
                 'no es utilizada al finalizar la bendición. Una vez en la duración de la bendición, los objetivos de Fe 4 o 5 pueden utilizar 1 RE '
                 'para sumar +2 daño a todo ataque que realicen en una ronda hacia Criaturas Fantásticas y Dragones. Activar este efecto no gasta '
                 'acciones, pero debe ser hecho en el turno del personaje. Sacrificio a Blodgur puede ser realizado con éxito una única vez por '
                 'semana.'},
 {'id': 'dioses_de_snoteikan_aerys_amuleto_de_la_diosa',
  'nombre': 'Amuleto de la Diosa',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '4',
  'duracion': 'ver descripción',
  'preparacion': '6 horas',
  'objetivo': 'crea un amuleto que puede ser utilizado por cualquier persona de Fe 3 o más',
  'descripcion': 'El personaje talla un amuleto de piedra, madera o hueso con las runas de Aerys. Luego de terminado el ritual, el efecto en el '
                 'objeto es permanente o hasta que el mismo sea destruido. El amuleto otorga +1 a chequeos de Coraje. Si su portador tiene Fe 4 o 5 '
                 'y es creyente en los dioses snoteikanos, obtiene el siguiente efecto: una vez por día puede hacer repetir a un enemigo una tirada '
                 'de Ataque cuerpo a cuerpo que haya resultado en un Crítico, quedándose con el peor resultado. Este efecto debe realizarse contra '
                 'un ataque que vaya dirigido hacia el personaje que está utilizando el amuleto. El máximo de amuletos que una persona puede '
                 'mantener bendecidos al mismo tiempo es la mitad de su Sabiduría, redondeado hacia abajo.'},
 {'id': 'dioses_de_snoteikan_aerys_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dioses_de_snoteikan_aerys_bendicion_de_la_tranquilidad',
  'nombre': 'Bendición de la Tranquilidad',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje y hasta 4 aliados en un radio de 6 metros',
  'descripcion': 'Los objetivos recuperan 1d6+2 Puntos de Vida y obtienen +1 a tiradas de Leer y Escribir, Herrería, Cocinar, Hierbas y Pociones y '
                 'Manualidades durante una escena. Un único objetivo de Fe 4 o 5 puede realizar un chequeo de Coraje + Sabiduría. Si obtiene 3 o más '
                 'éxitos recupera 1 RE, sin superar su máximo. Bendición de la Tranquilidad no puede ser realizada durante el combate.'},
 {'id': 'dioses_de_snoteikan_aerys_curacion_divina',
  'nombre': 'Curación Divina',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '2',
  'duracion': 'ver descripción',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'ver descripción',
  'descripcion': 'La bendición tiene dos posibles efectos, y se debe elegir uno de ellos al momento de realizarla: 1. Recupera 1d6+6 Puntos de Vida '
                 'y durante una ronda aumenta en +6 el VC2 a cualquier localización. El objetivo puede ser el personaje que realiza la bendición o '
                 'un aliado de Fe 2 o más que el personaje pueda tocar. Costo: 2 Puntos de Rezo. 2. Puede utilizarse fuera de combate en lugar de la '
                 'habilidad Medicina, en un objetivo cualquiera, para recuperar 5 Puntos de Vida instantáneamente y retirar durante el próximo día '
                 'un punto de un modificador negativo a una Característica. Si el modificador es permanente vuelve a afectar al personaje luego de '
                 'transcurrido el efecto de la bendición. La recuperación de Puntos de Vida de Medicina se hará de la forma habitual (luego del '
                 'descanso).'},
 {'id': 'dioses_de_snoteikan_aerys_fe_en_aerys',
  'nombre': 'Fe en Aerys',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en Aerys puede realizarse con éxito una sola vez '
                 'por escena.'},
 {'id': 'dioses_de_snoteikan_aerys_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dioses_de_snoteikan_aerys_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dioses_de_snoteikan_aerys_santuario_de_aerys',
  'nombre': 'Santuario de Aerys',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Aerys',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje realiza un ritual con hierbas y vapores dentro de los límites de una casa (de un tamaño razonable; no podrá bendecir '
                 'todo un castillo o un enorme palacio. En esos casos deberá elegir alguna habitación como objetivo de la bendición). Toda persona '
                 'de Fe 2 o más que descanse al menos media hora en el santuario recupera 1d6+5 Puntos de Vida, una única vez por día. Los '
                 'personajes con Fe 1 que no realicen Magia Negra podrán hacer uso del Santuario superando un chequeo de Coraje de 2 éxitos. Los '
                 'creyentes de los dioses de Snoteikan con Fe 4 y 5 obtienen +1 a chequeos de Coraje y +3 a toda tirada de Defensa mientras se '
                 'encuentren dentro del área bendita. El efecto del santuario es permanente, y un personaje podrá tener bendecidas un máximo de '
                 'áreas igual a la mitad de su Sabiduría, redondeado hacia abajo. La bendición se pierde si un creyente de los dioses snoteikanos '
                 'muere en dicha casa de forma violenta sin haber podido defenderse de forma digna. También puede anularla el propio personaje que '
                 'la realizó, con un ritual de 5 minutos.'},
 {'id': 'dioses_de_snoteikan_holtreinn_abrazo_del_mar',
  'nombre': 'Abrazo del Mar',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Holtreinn',
  'costo_rezo': '1 o 2',
  'duracion': 'ver descripción',
  'preparacion': '10 minutos o instantáneo',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más en un radio de 12 metros',
  'descripcion': 'El objetivo obtiene +3 a tiradas de Atletismo para nadar y los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando '
                 'como no-éxitos). Si el objetivo tiene Fe 4 o 5 y cree en los dioses de Snoteikan obtiene el siguiente efecto adicional: mientras '
                 'esté sumergido en agua de mar, lago o río (en su fuente natural) obtiene 2 puntos extras de RE durante esa escena. Si Abrazo del '
                 'Mar se realiza como ritual, la preparación es de diez minutos, el costo es 1 Punto de Rezo y la duración 1 día. Si se realiza en '
                 'combate o en forma instantánea (en una acción), la duración será de una escena y el costo será 2 Puntos de Rezo.'},
 {'id': 'dioses_de_snoteikan_holtreinn_fe_en_holtreinn',
  'nombre': 'Fe en Holtreinn',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Holtreinn',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en Holtreinn puede realizarse con éxito una sola '
                 'vez por escena.'},
 {'id': 'dioses_de_snoteikan_holtreinn_furia_de_la_tormenta',
  'nombre': 'Furia de la Tormenta',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Holtreinn',
  'costo_rezo': '3',
  'duracion': 'rondas igual al número de éxitos de Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza le bendición',
  'descripcion': 'Esta bendición tiene efecto solo si se realiza durante una tormenta eléctrica. El personaje obtiene +3 a todo Ataque cuerpo a '
                 'cuerpo. Luego de un ataque cuerpo a cuerpo satisfactorio puede realizar 2 puntos de daño extra por cada punto de RE que desee '
                 'utilizar; puede elegir si realizar este daño adicional luego del daño del arma, sin contar armadura ni para Tabla de Heridas, o '
                 'sumarlo al total del ataque (contando armadura y para la Tabla de Heridas de forma normal).'},
 {'id': 'dioses_de_snoteikan_holtreinn_proteccion_de_holtreinn',
  'nombre': 'Protección de Holtreinn',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Holtreinn',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': '1 hora',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje talla símbolos del dios del mar en el casco de un barco. La bendición otorga +2 a tiradas de Navegar a todas las '
                 'personas que viajen en dicha embarcación. A su vez, toda persona con Fe 4 o más obtiene +1 Reacción, +1 chequeos de Coraje y +1 al '
                 'daño realizado mientras se encuentre a bordo de la embarcación. El efecto de la bendición es permanente, hasta que el barco '
                 'naufrague o sea destruido. Un personaje puede mantener bendecida una única embarcación por vez. El personaje que realizó la '
                 'bendición también puede anularla, en un ritual de 10 minutos.'},
 {'id': 'dioses_de_snoteikan_veidimar_bendicion_del_bosque',
  'nombre': 'Bendición del Bosque',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Veidimar',
  'costo_rezo': '2 o 3',
  'duracion': '1 hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados en un radio de 12 metros (costo: 3 '
              'Puntos de Rezo)',
  'descripcion': 'Bendición del Bosque debe ser realizada en bosque, pantano o montaña agreste. Los objetivos obtienen +2 a tiradas de Discreción, '
                 'Emboscar, Supervivencia y Atletismo; los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos). Pueden '
                 'repetir tiradas de Ataque y Defensa utilizando 2 puntos de RE en lugar de 3. Todo enemigo que persiga a los objetivos obtiene -3 '
                 'Atletismo.'},
 {'id': 'dioses_de_snoteikan_veidimar_cazador_bendito',
  'nombre': 'Cazador Bendito',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Veidimar',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 1 Punto de Rezo) o un aliado de Fe 2 o más en un radio de 6 metros (costo: 2 Puntos de '
              'Rezo)',
  'descripcion': 'El objetivo puede sumar +3 daño a un ataque satisfactorio con un arma a distancia o cuerpo a cuerpo que utilice con Agilidad. Este '
                 'efecto puede ser realizado una única vez durante la duración de la bendición, y ésta se termina cuando eso suceda. Una persona no '
                 'puede ser objetivo de Cazador Bendito más de una vez en la misma escena.'},
 {'id': 'dioses_de_snoteikan_veidimar_espiritu_de_veidimar',
  'nombre': 'Espíritu de Veidimar',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Veidimar',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'el personaje bendice un animal que tenga amaestrado y que pueda ayudarlo en cacerías y habilidades de supervivencia, como un perro, '
              'halcón o similar',
  'descripcion': 'Mientras esta bendición esté activa en un animal, el personaje pierde 1 punto a su máximo de Puntos de Rezo. El animal objetivo '
                 'aumenta sus Puntos de Vida totales (+5 si es un animal pequeño y +10 si es un animal mediano, por ejemplo un perro o lobo) y '
                 'obtiene protección Nivel I contra daño no-mágico. El personaje obtiene +2 a tiradas de Conocimiento sobre Animales o Cetrería con '
                 'ese animal y puede repetir dichas tiradas con 1 RE. Dar una Orden Simple al animal no gastará acciones del turno ni se necesitará '
                 'realizar la tirada de la Habilidad (igualmente, la orden debe ser dada en el turno del personaje). Para dar una Orden Compleja se '
                 'necesitan 2 éxitos en la tirada de Conocimiento sobre Animales o Cetrería, en lugar de 3. El personaje puede utilizar sus puntos '
                 'de RE para modificar tiradas del animal. El personaje obtiene +1 a tiradas de Supervivencia mientras utilice la ayuda del animal '
                 '(por ejemplo, para rastrear o cazar) y +1 a chequeos de Percepción en situaciones en las que el animal sea de ayuda. Si una '
                 'persona ingiere comida de una cacería hecha con la ayuda del animal bendito, recupera 1d6+2 Puntos de Vida y obtiene +1 a chequeos '
                 'de Fuerza durante un día. Estos efectos (incluida la recuperación de Puntos de Vida) no son acumulativos: no importa si una misma '
                 'persona ingiere varias raciones de esta comida, obtendrá sus efectos una única vez por día. La bendición es permanente mientras el '
                 'animal esté vivo, o si el personaje la anula en un ritual de 10 minutos; una vez anulada, el personaje recuperará sus Puntos de '
                 'Rezo máximos al día siguiente. Un personaje puede mantener bendecido un único animal a la vez.'},
 {'id': 'dioses_de_snoteikan_veidimar_fe_en_veidimar',
  'nombre': 'Fe en Veidimar',
  'religion': 'Dioses de Snoteikan',
  'dios': 'Veidimar',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esta RE no puede sumarse a la adquirida con Rezar. Fe en Veidimar puede realizarse con éxito una sola '
                 'vez por escena.'},
 {'id': 'dioses_de_gemiland_iverna_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dioses_de_gemiland_iverna_bendicion_del_bosque',
  'nombre': 'Bendición del Bosque',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '2 o 3',
  'duracion': '1 hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados en un radio de 12 metros (costo: 3 '
              'Puntos de Rezo)',
  'descripcion': 'Bendición del Bosque debe ser realizada en bosque, pantano o montaña agreste. Los objetivos obtienen +2 a tiradas de Discreción, '
                 'Emboscar, Supervivencia y Atletismo; los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos). Pueden '
                 'repetir tiradas de Ataque y Defensa utilizando 2 puntos de RE en lugar de 3. Todo enemigo que persiga a los objetivos obtiene -3 '
                 'Atletismo.'},
 {'id': 'dioses_de_gemiland_iverna_circulo_de_proteccion',
  'nombre': 'Círculo de Protección',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje crea un círculo bendito de 12 metros de diámetro, utilizando piedras o troncos marcados con las runas de Iverna; '
                 'puede ser realizado en una casa de tamaño similar, trazando las runas en las paredes y piso. Toda persona de Fe 2 o más que se '
                 'encuentre dentro del área bendita obtiene +1 a tiradas de Medicina, Hierbas y Pociones, Supervivencia, y chequeos de Percepción, y '
                 'gastando 1RE o 1 Punto de Rezo recupera 2d6 Puntos de Vida instantáneamente. Este último efecto puede utilizarse una única vez por '
                 'día. Toda persona de Fe 4 o 5 creyente de los Dioses de Gemiland obtiene +2 Defensa mientras se encuentre dentro del círculo, y '
                 'todo ataque con armas a distancia hacia ella obtiene -2. La bendición es permanente, a menos que las runas sean modificadas de '
                 'forma o lugar. El máximo de lugares que un personaje puede mantener bendecidos al mismo tiempo es la mitad de su Sabiduría, '
                 'redondeado hacia abajo.'},
 {'id': 'dioses_de_gemiland_iverna_espiritu_de_iverna',
  'nombre': 'Espíritu de Iverna',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'el personaje bendice un animal que tenga amaestrado',
  'descripcion': 'Mientras esta bendición esté activa en un animal, el personaje pierde 1 punto a su máximo de Puntos de Rezo. El animal objetivo '
                 'aumenta sus Puntos de Vida totales (+5 si es un animal pequeño y +10 si es un animal mediano, por ejemplo un perro o lobo) y '
                 'obtiene protección Nivel I contra daño no-mágico. El personaje obtiene +2 a tiradas de Conocimiento sobre Animales o Cetrería con '
                 'ese animal y puede repetir dichas tiradas con 1 RE. Dar una Orden Simple al animal no gastará acciones del turno ni se necesitará '
                 'realizar la tirada de la Habilidad (igualmente, la orden debe ser dada en el turno del personaje). Para dar una Orden Compleja se '
                 'necesitan 2 éxitos en la tirada de Conocimiento sobre Animales o Cetrería, en lugar de 3. El personaje puede utilizar sus puntos '
                 'de RE para modificar tiradas del animal. Mientras el animal bendito se encuentre cerca del personaje, éste obtiene cierta empatía '
                 'con los otros animales de la escena; parecen no temerle y no serán hostiles hacia él, siempre y cuando el personaje no los ataque '
                 'o éstos no hayan recibido la orden de atacarlo. Con Fe 5 se obtiene la siguiente habilidad: mientras el animal bendito se '
                 'encuentre cerca, el personaje puede gastar 1 RE o 1 Punto de Rezo para comunicarse con un animal que se encuentre en la escena; el '
                 'animal no le hablará, pero comprenderá toda palabra que éste le diga, e intentará responder de la mejor forma posible. La '
                 'bendición es permanente mientras el animal esté vivo, o si el personaje la anula en un ritual de 10 minutos; una vez anulada, el '
                 'personaje recuperará sus Puntos de Rezo máximos al día siguiente. Un personaje puede mantener bendecido un único animal a la vez.'},
 {'id': 'dioses_de_gemiland_iverna_fe_en_iverna',
  'nombre': 'Fe en Iverna',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Iverna puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_de_gemiland_iverna_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dioses_de_gemiland_iverna_proteccion_de_la_tierra',
  'nombre': 'Protección de la Tierra',
  'religion': 'Dioses de Gemiland',
  'dios': 'Iverna',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más que el personaje pueda tocar',
  'descripcion': 'El personaje dibuja el símbolo de Iverna con tierra o barro en cualquier parte del cuerpo del objetivo. Aumenta en +3 el Valor '
                 'Crítico 1 y Valor Crítico 2 a todas las localizaciones durante la duración de la bendición. El objetivo obtiene armadura Nivel I '
                 'contra daño realizado por fuego.'},
 {'id': 'dioses_de_gemiland_yogf_bendicion_de_yogf',
  'nombre': 'Bendición de Yogf',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo y a distancia. Si la bendición se realiza durante el día obtiene +1 '
                 'Ataque, +1 a chequeos de Coraje y podrá repetir tiradas de Ataque con 2 puntos de RE.'},
 {'id': 'dioses_de_gemiland_yogf_fe_en_yogf',
  'nombre': 'Fe en Yogf',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Yogf puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_de_gemiland_yogf_fuego_sagrado',
  'nombre': 'Fuego Sagrado',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo (mínimo: 2 éxitos)',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Se necesita una pequeña cantidad de aceite especial que el personaje sabrá preparar con ingredientes básicos. El personaje empapa '
                 'la hoja de un arma cuerpo a cuerpo con el aceite y la prende fuego, emitiendo una cálida luz y calor en un radio de 3 metros. '
                 'Durante la duración de la bendición, realizará 1d6 daño de Fuego luego de cada ataque cuerpo a cuerpo satisfactorio; este daño se '
                 'adjudicará luego del realizado por el arma, por lo que no contará para la Tabla de Heridas. Al momento de realizar la tirada de '
                 'Rezo, puede gastar 1 Punto de Rezo adicional para aumentar en 1 Ronda la duración de la bendición.'},
 {'id': 'dioses_de_gemiland_yogf_luz_bendita',
  'nombre': 'Luz Bendita',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más en un radio de 6 metros',
  'descripcion': 'Reduce 1 Nivel la armadura en todo ataque realizado hacia Criaturas Fantástica y Dragones. El objetivo obtiene +1 a chequeos de '
                 'Coraje al enfrentarse a dichos enemigos. Si el objetivo tiene Fe 4 o 5 y cree en los Dioses de Gemiland obtendrá el siguiente '
                 'efecto adicional: al realizar un ataque satisfactorio contra una Criatura Fantástica o Dragón puede sumar +1 daño por cada punto '
                 'de RE que gaste. Si la luz natural del día está tocando alguna parte del enemigo el daño extra pasa a ser +2 por cada punto de RE '
                 'utilizado. El daño extra se suma al realizado por el arma (debe considerarse la armadura) y cuenta para el chequeo de los Valores '
                 'Críticos y la tirada en la Tabla de Heridas.'},
 {'id': 'dioses_de_gemiland_yogf_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dioses_de_gemiland_yogf_vitalidad',
  'nombre': 'Vitalidad',
  'religion': 'Dioses de Gemiland',
  'dios': 'Yogf',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'ver descripción',
  'descripcion': 'La bendición tiene dos posibles efectos, y se deberá elegir uno de ellos utilizar al momento de realizarla: 1. El personaje que '
                 'realiza la bendición obtiene +3 a tiradas de Medicina para recuperar Puntos de Vida, durante una escena. Al realizar Medicina '
                 'sobre un objetivo, éste recupera 1d6+2 Puntos de Vida instantáneamente, además de obtener los beneficios habituales de la '
                 'habilidad. Una persona podrá ser objetivo de este efecto una única vez por escena. No puede realizarse en turnos de combate. '
                 'Costo: 1 Punto de Rezo. 2. Puede hacer objetivo a una persona o animal que se esté desangrando: recupera 2d6 Puntos de Sangrado '
                 'por cada éxito obtenido al realizar la bendición (incluso al obtener un solo éxito). Este efecto puede utilizarse si es de día y '
                 'el cuerpo del objetivo se encuentra al aire libre. Costo: 2 Puntos de Rezo.'},
 {'id': 'dioses_de_gemiland_mielath_bendicion_de_mielath',
  'nombre': 'Bendición de Mielath',
  'religion': 'Dioses de Gemiland',
  'dios': 'Mielath',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo y a distancia. Si la bendición se realiza durante la noche el personaje '
                 'obtiene +1 Defensa, +1 a chequeos de Coraje y podrá repetir tiradas de Defensa con 2 puntos de RE.'},
 {'id': 'dioses_de_gemiland_mielath_fe_en_mielath',
  'nombre': 'Fe en Mielath',
  'religion': 'Dioses de Gemiland',
  'dios': 'Mielath',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Mielath puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_de_gemiland_mielath_guia_de_la_luna',
  'nombre': 'Guía de la Luna',
  'religion': 'Dioses de Gemiland',
  'dios': 'Mielath',
  'costo_rezo': '2 o 3',
  'duracion': 'una hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados de Fe 2 o más en un radio de 12 '
              'metros (costo: 3 Puntos de Rezo)',
  'descripcion': 'Guía de la Luna debe realizarse de noche y tiene efecto mientras los objetivos se mantengan al aire libre. Los objetivos no '
                 'obtienen penalizadores al Ataque en ambientes con poca luz. En ambientes con oscuridad total disminuye en 3 puntos los '
                 'modificadores negativos a los Ataques. Estos efectos no se suman a los de la ventaja Sexto Sentido. Disminuye en 3 puntos los '
                 'modificadores negativos a chequeos de Percepción de los objetivos. Al momento de realizar la bendición se debe elegir a un único '
                 'objetivo de Fe 3 o más, quien obtiene el siguiente efecto adicional: una vez durante la duración de la bendición puede repetir '
                 'gratis un chequeo de Percepción o de Supervivencia para rastrear, y quedarse con el mejor resultado.'},
 {'id': 'dioses_de_gemiland_mielath_plegaria_a_la_luna',
  'nombre': 'Plegaria a la Luna',
  'religion': 'Dioses de Gemiland',
  'dios': 'Mielath',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje y hasta 3 aliados de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El personaje reza a su Diosa por una noche tranquila y pacífica. Si durante esa noche los objetivos entran en combate, obtienen +3 '
                 'a la primer tirada de Defensa que realicen, y los 20 obtenidos en Chequeos de Coraje durante dicho combate no restarán éxitos '
                 '(siguen contando como no-éxitos). Si los objetivos descansan sin mayores inconvenientes y no entran en combate durante la noche, '
                 'al amanecer cada uno podrá elegir uno de los siguientes efectos: • Curarse en ese momento 1d6 Puntos de Vida (sumado a la curación '
                 'normal del descanso nocturno) • Obtener +3 a la primer tirada de Defensa que realice en ese día • Elegir una Habilidad que no sea '
                 'Rezo, Magia, Ataque ni Defensa: durante ese día, en la primer tirada de esa Habilidad los 20 no restarán éxitos (seguirán contando '
                 'como no-éxitos) Si Plegaria a la Luna se realiza durante la luna llena y la tirada de Rezo resulta en 3 o más éxitos, el personaje '
                 'que la realizó recupera 1 RE en ese momento.'},
 {'id': 'dioses_de_gemiland_mielath_proteccion_de_la_noche',
  'nombre': 'Protección de la Noche',
  'religion': 'Dioses de Gemiland',
  'dios': 'Mielath',
  'costo_rezo': '2 o 3',
  'duracion': 'una escena o rondas',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Esta bendición debe ser utilizada durante la noche, y tiene dos efectos posibles (se debe elegir uno de ellos al realizarla): Con '
                 '2 Puntos de Rezo, duración de 1 escena: el personaje obtiene +2 a tiradas de Discreción y los 20 obtenido en dichas tiradas no '
                 'restan éxitos (siguen contando como no-éxitos). No es necesario que se encuentre al aire libre para obtener este efecto. Con 3 '
                 'Puntos de Rezo, duración de tantas Rondas como éxitos en la tirada de Rezo (incluido 1): el personaje obtiene +2 a toda tirada de '
                 'Defensa y todo ataque con armas a distancia hacia él obtiene -2 extra, sumado a modificadores por oscuridad de la escena. El '
                 'personaje debe estar al aire libre para poder utilizar este efecto.'},
 {'id': 'dioses_de_ceotenth_mathaire_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dioses_de_ceotenth_mathaire_bendicion_del_bosque',
  'nombre': 'Bendición del Bosque',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '2 o 3',
  'duracion': '1 hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados en un radio de 12 metros (costo: 3 '
              'Puntos de Rezo)',
  'descripcion': 'Bendición del Bosque debe ser realizada en bosque, pantano o montaña agreste. Los objetivos obtienen +2 a tiradas de Discreción, '
                 'Emboscar, Supervivencia y Atletismo; los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos). Pueden '
                 'repetir tiradas de Ataque y Defensa utilizando 2 puntos de RE en lugar de 3. Todo enemigo que persiga a los objetivos obtiene -3 '
                 'Atletismo.'},
 {'id': 'dioses_de_ceotenth_mathaire_circulo_de_proteccion',
  'nombre': 'Círculo de Protección',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje crea un círculo bendito de 12 metros de diámetro, utilizando piedras o troncos marcados con las runas de Mathaire; '
                 'puede ser realizado en una casa de tamaño similar, trazando las runas en las paredes y piso. Toda persona de Fe 2 o más que se '
                 'encuentre dentro del área bendita obtiene +1 a tiradas de Medicina, Hierbas y Pociones, Supervivencia, y chequeos de Percepción, y '
                 'gastando 1RE o 1 Punto de Rezo recupera 2d6 Puntos de Vida instantáneamente. Este último efecto puede utilizarse una única vez por '
                 'día. Toda persona de Fe 4 o 5 creyente de los Dioses de Ceotenth obtiene +2 Defensa mientras se encuentre dentro del círculo, y '
                 'todo ataque con armas a distancia hacia ella obtiene -2. La bendición es permanente, a menos que las runas sean modificadas de '
                 'forma o lugar. El máximo de lugares que un personaje puede mantener bendecidos al mismo tiempo es la mitad de su Sabiduría, '
                 'redondeado hacia abajo.'},
 {'id': 'dioses_de_ceotenth_mathaire_espiritu_de_mathaire',
  'nombre': 'Espíritu de Mathaire',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '3',
  'duracion': 'ver descripción',
  'preparacion': 'media hora',
  'objetivo': 'el personaje bendice un animal que tenga amaestrado',
  'descripcion': 'Mientras esta bendición esté activa en un animal, el personaje pierde 1 punto a su máximo de Puntos de Rezo. El animal objetivo '
                 'aumenta sus Puntos de Vida totales (+5 si es un animal pequeño y +10 si es un animal mediano, por ejemplo un perro o lobo) y '
                 'obtiene protección Nivel I contra daño no-mágico. El personaje obtiene +2 a tiradas de Conocimiento sobre Animales o Cetrería con '
                 'ese animal y puede repetir dichas tiradas con 1 RE. Dar una Orden Simple al animal no gastará acciones del turno ni se necesitará '
                 'realizar la tirada de la Habilidad (igualmente, la orden debe ser dada en el turno del personaje). Para dar una Orden Compleja se '
                 'necesitan 2 éxitos en la tirada de Conocimiento sobre Animales o Cetrería, en lugar de 3. El personaje puede utilizar sus puntos '
                 'de RE para modificar tiradas del animal. Mientras el animal bendito se encuentre cerca del personaje, éste obtiene cierta empatía '
                 'con los otros animales de la escena; parecen no temerle y no serán hostiles hacia él, siempre y cuando el personaje no los ataque '
                 'o éstos no hayan recibido la orden de atacarlo. Con Fe 5 se obtiene la siguiente habilidad: mientras el animal bendito se '
                 'encuentre cerca, el personaje puede gastar 1 RE o 1 Punto de Rezo para comunicarse con un animal que se encuentre en la escena; el '
                 'animal no le hablará, pero comprenderá toda palabra que éste le diga, e intentará responder de la mejor forma posible. La '
                 'bendición es permanente mientras el animal esté vivo, o si el personaje la anula en un ritual de 10 minutos; una vez anulada, el '
                 'personaje recuperará sus Puntos de Rezo máximos al día siguiente. Un personaje puede mantener bendecido un único animal a la vez.'},
 {'id': 'dioses_de_ceotenth_mathaire_fe_en_mathaire',
  'nombre': 'Fe en Mathaire',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Mathaire puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_de_ceotenth_mathaire_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dioses_de_ceotenth_mathaire_proteccion_de_la_tierra',
  'nombre': 'Protección de la Tierra',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Mathaire',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más que el personaje pueda tocar',
  'descripcion': 'El personaje dibuja el símbolo de Mathaire con tierra o barro en cualquier parte del cuerpo del objetivo. Aumenta en +3 el Valor '
                 'Crítico 1 y Valor Crítico 2 a todas las localizaciones durante la duración de la bendición. El objetivo obtiene armadura Nivel I '
                 'contra daño realizado por fuego.'},
 {'id': 'dioses_de_ceotenth_lightvan_bendicion_de_lightvan',
  'nombre': 'Bendición de Lightvan',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Lightvan',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo y a distancia. Si la bendición se realiza durante el día el personaje '
                 'obtiene +1 Ataque, +1 a Chequeos de Coraje y podrá repetir tiradas de Ataque con 2 puntos de RE.'},
 {'id': 'dioses_de_ceotenth_lightvan_fuego_sagrado',
  'nombre': 'Fuego Sagrado',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Lightvan',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo (mínimo: 2 éxitos)',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Se necesita una pequeña cantidad de aceite especial que el personaje sabrá preparar con ingredientes básicos. El personaje empapa '
                 'la hoja de un arma cuerpo a cuerpo con el aceite y la prende fuego, emitiendo una cálida luz y calor en un radio de 3 metros. '
                 'Durante la duración de la bendición, realizará +1d6 daño de Fuego luego de cada ataque cuerpo a cuerpo satisfactorio; este daño se '
                 'adjudicará luego del realizado por el arma, por lo que no contará para la Tabla de Heridas. Al momento de realizar la tirada de '
                 'Rezo, puede gastar 1 Punto de Rezo adicional para aumentar en 1 Ronda la duración de la bendición.'},
 {'id': 'dioses_de_ceotenth_lightvan_fe_en_lightvan',
  'nombre': 'Fe en Lightvan',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Lightvan',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Lightvan puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_de_ceotenth_lightvan_luz_bendita',
  'nombre': 'Luz Bendita',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Lightvan',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más en un radio de 6 metros',
  'descripcion': 'Reduce 1 Nivel la armadura en todo ataque realizado hacia Criaturas Fantástica y Dragones. El objetivo obtiene +1 a chequeos de '
                 'Coraje al enfrentarse a dichos enemigos. Si el objetivo tiene Fe 4 o 5 y cree en los Dioses de Gemiland obtendrá el siguiente '
                 'efecto adicional: al realizar un ataque satisfactorio contra una Criatura Fantástica o Dragón puede sumar +1 daño por cada punto '
                 'de RE que gaste. Si la luz natural del día está tocando alguna parte del enemigo el daño extra pasa a ser +2 por cada punto de RE '
                 'utilizado. El daño extra se suma al realizado por el arma (debe considerarse la armadura) y cuenta para el chequeo de los Valores '
                 'Críticos y la tirada en la Tabla de Heridas.'},
 {'id': 'dioses_de_ceotenth_lightvan_vitalidad',
  'nombre': 'Vitalidad',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Lightvan',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'ver descripción',
  'descripcion': 'La bendición tiene dos posibles efectos, y se deberá elegir uno de ellos utilizar al momento de realizarla: 1. El personaje que '
                 'realiza la bendición obtiene +3 a tiradas de Medicina para recuperar Puntos de Vida, durante una escena. Al realizar Medicina '
                 'sobre un objetivo, éste recupera 1d6+2 Puntos de Vida instantáneamente, además de obtener los beneficios habituales de la '
                 'habilidad. Una persona podrá ser objetivo de este efecto una única vez por escena. No puede realizarse en turnos de combate. '
                 'Costo: 1 Punto de Rezo. 2. Puede hacer objetivo a una persona o animal que se esté desangrando: recupera 2d6 Puntos de Sangrado '
                 'por cada éxito obtenido al realizar la bendición (incluso al obtener un solo éxito). Este efecto puede utilizarse si es de día y '
                 'el cuerpo del objetivo se encuentra al aire libre. Costo: 2 Puntos de Rezo.'},
 {'id': 'dioses_de_ceotenth_oiche_bendicion_de_oiche',
  'nombre': 'Bendición de Oiche',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Oiche',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo y a distancia. Si la bendición se realiza durante la noche el personaje '
                 'obtiene +1 Defensa, +1 a Chequeos de Coraje y podrá repetir tiradas de Defensa con 2 puntos de RE.'},
 {'id': 'dioses_de_ceotenth_oiche_fe_en_oiche',
  'nombre': 'Fe en Oiche',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Oiche',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Oiche puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_de_ceotenth_oiche_guia_de_la_luna',
  'nombre': 'Guía de la Luna',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Oiche',
  'costo_rezo': '2 o 3',
  'duracion': 'una hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados de Fe 2 o más en un radio de 12 '
              'metros (costo: 3 Puntos de Rezo)',
  'descripcion': 'Guía de la Luna debe realizarse de noche y tiene efecto mientras los objetivos se mantengan al aire libre. Los objetivos no '
                 'obtienen penalizadores al Ataque en ambientes con poca luz. En ambientes con oscuridad total disminuye en 3 puntos los '
                 'modificadores negativos a los Ataques. Estos efectos no se suman a los de la ventaja Sexto Sentido. Disminuye en 3 puntos los '
                 'modificadores negativos a chequeos de Percepción de los objetivos. Al momento de realizar la bendición se debe elegir a un único '
                 'objetivo de Fe 3 o más, quien obtiene el siguiente efecto adicional: una vez durante la duración de la bendición puede repetir '
                 'gratis un chequeo de Percepción o de Supervivencia para rastrear, y quedarse con el mejor resultado.'},
 {'id': 'dioses_de_ceotenth_oiche_plegaria_a_la_luna',
  'nombre': 'Plegaria a la Luna',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Oiche',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje y hasta 3 aliados de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El personaje reza a su Diosa por una noche tranquila y pacífica. Si durante esa noche los objetivos entran en combate, obtienen +3 '
                 'a la primer tirada de Defensa que realicen, y los 20 obtenidos en Chequeos de Coraje durante dicho combate no restarán éxitos '
                 '(siguen contando como no-éxitos). Si los objetivos descansan sin mayores inconvenientes y no entran en combate durante la noche, '
                 'al amanecer cada uno podrá elegir uno de los siguientes efectos: • Curarse en ese momento 1d6 Puntos de Vida (sumado a la curación '
                 'normal del descanso nocturno) • Obtener +3 a la primer tirada de Defensa que realice en ese día • Elegir una Habilidad que no sea '
                 'Rezo, Magia, Ataque ni Defensa: durante ese día, en la primer tirada de esa Habilidad los 20 no restarán éxitos (seguirán contando '
                 'como no-éxitos) Si Plegaria a la Luna se realiza durante la luna llena y la tirada de Rezo resulta en 3 o más éxitos, el personaje '
                 'que la realizó recupera 1 RE en ese momento.'},
 {'id': 'dioses_de_ceotenth_oiche_proteccion_de_la_noche',
  'nombre': 'Protección de la Noche',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Oiche',
  'costo_rezo': '2 o 3',
  'duracion': 'una escena o rondas',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Esta bendición debe ser utilizada durante la noche, y tiene dos efectos posibles (se debe elegir uno de ellos al realizarla): Con '
                 '2 Puntos de Rezo, duración de 1 escena: el personaje obtiene +2 a tiradas de Discreción y los 20 obtenido en dichas tiradas no '
                 'restan éxitos (siguen contando como no-éxitos). No es necesario que se encuentre al aire libre para obtener este efecto. Con 3 '
                 'Puntos de Rezo, duración de tantas Rondas como éxitos en la tirada de Rezo (incluido 1): el personaje obtiene +2 a toda tirada de '
                 'Defensa y todo ataque con armas a distancia hacia él obtiene -2 extra, sumado a modificadores por oscuridad de la escena. El '
                 'personaje debe estar al aire libre para poder utilizar este efecto.'},
 {'id': 'dioses_de_ceotenth_slainrath_bendicion_de_slainrath',
  'nombre': 'Bendición de Slainrath',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '1 minuto',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza un corto ritual derramando vino, cerveza o cualquier bebida espirituosa sobre el piso. Obtiene un modificador '
                 'positivo de Apariencia/2 a toda tirada de Música, Comercio, Elocuencia, Etiqueta y Teatro. Todo 20 obtenido en dichas tiradas no '
                 'resta éxitos (sigue contando como no-éxito).'},
 {'id': 'dioses_de_ceotenth_slainrath_espiritu_de_slainrath',
  'nombre': 'Espíritu de Slainrath',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '1 a 4',
  'duracion': 'ver descripción',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje bendice un recipiente con una bebida alcohólica (botella, bota, pequeño barril, etc.)',
  'descripcion': 'Si el personaje o cualquier persona bebe al menos una medida de dicho brebaje obtendrá +1 RE por una escena. El objetivo tiene que '
                 'beber al menos una medida para que la bendición tenga efecto, por lo que deberá realizar el Chequeo de Fuerza correspondiente a la '
                 'toma de alcohol (estas reglas están explicadas en el capítulo Hierbas y Pociones). Un personaje podrá bendecir un volumen máximo '
                 'de cuatro medidas de alcohol por vez, contenidas todas en el mismo recipiente. El costo de la bendición es de tantos Puntos de '
                 'Rezo como medidas de alcohol se quieran bendecir. El efecto sobre dicha bebida dura un día, luego se pierde. Una misma persona no '
                 'puede obtener los beneficios de la bebida bendita más de una vez por escena, a menos que crea en los antiguos dioses de Ceotenth y '
                 'posea Fe 4 o 5. En dicho caso no tendrá límite de la cantidad de medidas por escena, pero deberá realizar un chequeo de Fuerza por '
                 'cada medida que tome para no obtener los modificadores propios del alcohol.'},
 {'id': 'dioses_de_ceotenth_slainrath_fe_en_slainrath',
  'nombre': 'Fe en Slainrath',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Slainrath puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_de_ceotenth_slainrath_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dioses_de_ceotenth_slainrath_proteccion_de_la_musica',
  'nombre': 'Protección de la Música',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '1',
  'duracion': 'una ronda',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Durante una ronda, los próximos 2 ataques que hagan objetivo al personaje (cuerpo a cuerpo, a distancia o con Magia) obtienen un '
                 'modificador negativo igual a la mitad del nivel de la habilidad Música del personaje, redondeado hacia abajo.'},
 {'id': 'dioses_de_ceotenth_slainrath_suerte_de_slainrath',
  'nombre': 'Suerte de Slainrath',
  'religion': 'Dioses de Ceotenth',
  'dios': 'Slainrath',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje deja su suerte en las manos de Slainrath: al momento de realizar la bendición el jugador debe tirar 1d6 y el efecto '
                 'de la bendición dependerá del resultado: 1- Durante la duración de la bendición puede repetir una única tirada de Ataque cuerpo a '
                 'cuerpo sin gastar puntos de RE, y quedarse con el mejor resultado; puede decidir su uso luego de la tirada de Defensa del enemigo. '
                 'La bendición se termina una vez utilizado el efecto. 2- Durante la duración de la bendición puede repetir una única tirada de '
                 'Defensa sin gastar puntos de RE, y quedarse con el mejor resultado; debe declarar su uso antes de ver la tirada de daño del '
                 'enemigo. En vez de esto, puede otorgar -6 al Ataque a un enemigo que esté atacando al personaje con un arma a distancia. La '
                 'bendición se termina una vez utilizado el efecto elegido. 3- El personaje obtiene un modificador positivo de Apariencia/2 para '
                 'utilizar una única vez en cualquier tirada de Habilidad o chequeo de Característica (no afecta Ataque, Defensa ni Rezo), durante '
                 'la duración de la bendición. Puede decidir su uso luego de ver la tirada que quiere afectar, pero antes de conocer su efecto. La '
                 'bendición se termina una vez utilizado el efecto. 4- El personaje recupera 2d6+2 Puntos de Vida y durante esa escena puede repetir '
                 'una única tirada en la Tabla de Heridas con 1 punto de RE, y quedarse con el mejor resultado. 5- El personaje obtiene +2 puntos de '
                 'RE; se pierden al finalizar la escena. Estos puntos pueden sumarse a los obtenidos con Fe en Slainrath o con Rezar. 6- Puede '
                 'elegir el efecto que desee de las cinco opciones previas, pero no puede volver a realizar Suerte de Slainrath nuevamente ese día. '
                 'Suerte de Slainrath no puede ser realizada nuevamente mientras cualquier de sus efectos aún esté activo (no pueden acumularse '
                 'efectos).'},
 {'id': 'dioses_del_este_ors_armadura_divina',
  'nombre': 'Armadura Divina',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Armadura Divina se realiza como una Acción de Interrupción en el momento que el personaje reciba daño de una única fuente (ataque, '
                 'hechizo, trampa, fuego, etc.), pero antes de conocer los efectos del mismo (por ejemplo, tirada en la Tabla de Heridas). Se '
                 'realiza la tirada de Rezo, y el daño absorbido dependerá de los éxitos obtenidos: 1 éxito: anula 3 puntos del daño recibido luego '
                 'de contar armadura. 2 éxitos: anula 5 puntos del daño recibido luego de contar armadura. 3 éxitos: anula 10 puntos del daño '
                 'recibido luego de contar armadura. 4 o más éxitos: anula 15 puntos del daño recibido luego de contar armadura. Por ser una Acción '
                 'de Interrupción, el personaje pierde su próxima acción de combate. Armadura Divina no puede ser utilizada si el daño proviene de '
                 'un ataque que tomó al personaje por sorpresa. Un personaje recibe 18 puntos de daño del ataque de un enemigo, y su armadura '
                 'absorbe 5 de esos puntos. Si realiza Armadura Divina con 3 éxitos, anulará 10 de los 13 puntos restantes, por lo que en total '
                 'recibirá 3 puntos de daño.'},
 {'id': 'dioses_del_este_ors_bendicion_de_ors',
  'nombre': 'Bendición de Ors',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '3',
  'duracion': 'un día',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 5 Puntos de Vida extra, pudiendo superar el máximo para su Fuerza. Aumenta los Valores Críticos 1 y 2 de '
                 'igual forma a cualquier aumento de los Puntos de Vida totales. Si el personaje no tiene todos sus Puntos de Vida al momento de '
                 'realizar la bendición, aumenta en 5 los Puntos de Vida actuales y los Puntos de Vida totales. El personaje obtiene +1 a chequeos '
                 'de Fuerza y los 20 obtenidos en dichos chequeos no restan éxitos (siguen contando como no-éxitos). Puede repetir chequeos de '
                 'Fuerza utilizando 1 puntos de RE. Una vez en la duración de la bendición el personaje puede repetir una tirada en la Tabla de '
                 'Heridas utilizando 1 punto de RE, quedándose con el mejor resultado. Si posee la Ventaja Hard to Kill puede anular esa primera '
                 'tirada en la Tabla de Heridas con 1 punto de RE, antes de ver su resultado.'},
 {'id': 'dioses_del_este_ors_fe_en_ors',
  'nombre': 'Fe en Ors',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Ors puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_del_este_ors_furia_de_la_montana',
  'nombre': 'Furia de la Montaña',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Reduce 1 Nivel la armadura en un ataque satisfactorio cuerpo a cuerpo Filo o Contundente, y el enemigo debe realizar un chequeo de '
                 'Fuerza enfrentado con el personaje: si el enemigo pierde es empujado 3 metros hacia atrás y cae al piso. Si empatan en éxitos, el '
                 'enemigo es empujado 3 metros, pero no caerá. Si el enemigo gana el chequeo no hay ningún efecto adicional. El efecto de empujar no '
                 'afecta a objetivos de más de 250kg (algunos animales, Criaturas Fantásticas grandes y Dragones). Si el personaje gasta 1 RE al '
                 'utilizar el efecto de Furia de la Montaña, la reducción de armadura puede sumarse a otra reducción, hasta un máximo 2 niveles de '
                 'armadura. Esta reducción doble puede ser realizada una única vez por escena. La tirada de Rezo de esta bendición debe ser '
                 'realizada en una acción previa al Ataque que se quiere afectar. Su efecto puede ser utilizado una única vez durante la duración de '
                 'la bendición, y ésta se termina cuando eso suceda. Se puede declarar el uso de Furia de la Montaña luego de conocer la tirada de '
                 'Defensa del enemigo, pero antes de la tirada de daño del personaje.'},
 {'id': 'dioses_del_este_ors_proteccion_contra_la_magia',
  'nombre': 'Protección contra la Magia',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '2',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado de Fe 3 o más en un radio de 6 metros',
  'descripcion': 'El objetivo obtiene +2 Defensa Pasiva y armadura Nivel II contra daño mágico. Si tiene Fe 5 esta protección pasa a ser Nivel III, '
                 'y obtiene +1 a chequeos de Coraje frente a efectos de hechizos de cualquier tipo de magia.'},
 {'id': 'dioses_del_este_ors_proteccion_de_la_montana',
  'nombre': 'Protección de la Montaña',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '2 o 3',
  'duracion': 'una hora',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 2 Puntos de Rezo) o el personaje y hasta 4 aliados de Fe 2 o más en un radio de 12 '
              'metros (costo: 3 Puntos de Rezo)',
  'descripcion': 'Protección de la Montaña debe ser realizada en ambiente montañoso y al aire libre. Los objetivos obtienen +2 a tiradas de '
                 'Discreción, Emboscar, Supervivencia y Atletismo. Los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como '
                 'no-éxitos). Si el personaje que realizó la bendición tiene Fe 5, obtiene el siguiente efecto adicional: puede gastar 1 RE sumar +3 '
                 'a una de sus tiradas de Defensa; puede activar este efecto luego de la tirada de Ataque del enemigo, pero antes de la tirada de '
                 'daño. Puede utilizar esta habilidad una única vez por Ronda Completa de turnos.'},
 {'id': 'dioses_del_este_ors_proteccion_de_la_piedra',
  'nombre': 'Protección de la Piedra',
  'religion': 'Dioses del Este',
  'dios': 'Ors',
  'costo_rezo': '2 o 3',
  'duracion': 'rondas igual al número de éxitos de Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (2 Punto de Rezo) o un aliado de Fe 3 o más que el personaje pueda tocar (3 Puntos de Rezo)',
  'descripcion': 'El objetivo obtiene armadura Nivel II contra un tipo de daño a elección (Filo, Punzante o Contundente) a todas las localizaciones. '
                 'Esta armadura no puede ser reducida por efectos de maestrías, bendiciones, Críticos, hechizos ni habilidades propias de algunas '
                 'armas o criaturas. El objetivo obtiene armadura Nivel II contra daño realizado por fuego.'},
 {'id': 'dioses_del_este_gijnin_bendicion_de_gijnin',
  'nombre': 'Bendición de Gijnin',
  'religion': 'Dioses del Este',
  'dios': 'Gijnin',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 a chequeos de Atletismo, y los 20 en dichas tiradas no restan éxitos (siguen contando como no-éxitos). Una '
                 'vez por turno, puede gastar 1 RE para obtener una acción extra, solo para realizar 1 traslado (hasta 6 metros). Puede utilizar '
                 'este último efecto solo si se encuentra al aire libre, y un máximo de 3 veces en la duración de la bendición.'},
 {'id': 'dioses_del_este_gijnin_fe_en_gijnin',
  'nombre': 'Fe en Gijnin',
  'religion': 'Dioses del Este',
  'dios': 'Gijnin',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Gijnin puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_del_este_gijnin_flecha_bendita',
  'nombre': 'Flecha Bendita',
  'religion': 'Dioses del Este',
  'dios': 'Gijnin',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 1 Punto de Rezo) o un aliado de Fe 2 o más en un radio de 6 metros (costo: 2 Puntos de '
              'Rezo)',
  'descripcion': 'El objetivo obtiene +3 a un Ataque a distancia de su elección, y puede repetir esa tirada con 1 RE, quedándose con el mejor '
                 'resultado. Aumenta en 12 metros el Alcance de ese ataque con Arcos y Ballestas y 6 metros con Armas Arrojadizas y lanza corta. '
                 'Debe decidir el uso del efecto de Flecha Bendita antes a ver el resultado de la tirada que quiere afectar. El efecto de la '
                 'bendición puede ser utilizado una única vez durante la duración de la misma, y ésta se termina cuando eso suceda.'},
 {'id': 'dioses_del_este_gijnin_hoja_de_gijnin',
  'nombre': 'Hoja de Gijnin',
  'religion': 'Dioses del Este',
  'dios': 'Gijnin',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Reduce 1 Nivel la armadura en todo ataque realizado con armas cuerpo a cuerpo de tipo Filo y Punzante cuya Fuerza Necesaria sea 4 '
                 'o menor. El personaje puede gastar 1 RE para sumar la reducción de armadura a otra reducción (hasta un máximo de 2 niveles de '
                 'armadura), en un único golpe, una única vez por escena.'},
 {'id': 'dioses_del_este_gijnin_proteccion_del_viento',
  'nombre': 'Protección del Viento',
  'religion': 'Dioses del Este',
  'dios': 'Gijnin',
  'costo_rezo': '3',
  'duracion': 'rondas igual al número de éxitos en Rezo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene +2 a tiradas de Defensa con Esquivar, y puede repetir gratis los d20 de Defensa con Esquivar que resulten en '
                 '1; debe quedarse con el segundo resultado. Protección del Viento no puede ser activada si el personaje está usando cualquier pieza '
                 'de armadura que otorgue modificadores negativos en Atletismo o chequeos de Agilidad, y debe estar utilizando armas con Fuerza '
                 'Necesaria 6 o menor. Si Protección del Viento se realiza al aire libre, todo ataque con armas a distancia hacia el personaje '
                 'necesita 3 o más éxitos para impactar.'},
 {'id': 'dioses_del_este_gargavvan_bendicion_de_gargavvan',
  'nombre': 'Bendición de Gargavvan',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '3',
  'duracion': '1 día',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 3 o mayor',
  'descripcion': 'El personaje realiza un ritual rezando a Gargavvan, dibujando símbolos con sangre en el cuerpo y cara del objetivo. El personaje u '
                 'otra persona debe quitarse 8 Puntos de Vida de forma voluntaria como parte del costo de la bendición. El objetivo obtiene +1 RE y '
                 'puede repetir tiradas en la Tabla de Heridas y quedarse con el mejor resultado, sin gastar RE. Puede realizar este efecto un '
                 'número de veces igual a los éxitos obtenidos en la tirada de Rezo al momento de realizar la bendición. Una única vez durante la '
                 'duración de la bendición puede utilizar 1RE para anular una tirada en la Tabla de Heridas luego de ver su resultado. El punto de '
                 'RE obtenido se pierde si no es utilizado al finalizar la bendición, y no se recupera una vez gastado.'},
 {'id': 'dioses_del_este_gargavvan_curacion_de_gargavvan',
  'nombre': 'Curación de Gargavvan',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '2',
  'duracion': 'instantáneo',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (efecto 1) o un aliado que pueda tocar (efecto 2)',
  'descripcion': 'Efecto 1: el personaje recupera 1d6+5PV. Puede utilizar este efecto si en ese turno o en su turno anterior realizó al menos 6 '
                 'puntos de daño a un enemigo con un arma cuerpo a cuerpo. Efecto 2: el personaje hace un corte en su cuerpo realizándose daño, y '
                 'cura a un objetivo que pueda tocar: • 2 puntos de daño: cura 7 Puntos de Vida • 4 puntos de daño: cura 2d6+3 Puntos de Vida '
                 'Curación de Gargavvan no tiene efecto si el objetivo está perdiendo Puntos de Sangrado.'},
 {'id': 'dioses_del_este_gargavvan_fe_en_gargavvan',
  'nombre': 'Fe en Gargavvan',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Gargavvan puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_del_este_gargavvan_hoja_de_gargavvan',
  'nombre': 'Hoja de Gargavvan',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo. Si con uno de estos ataques mata a un enemigo, lo deja en Puntos de '
                 'Sangrado o realiza una Herida Crítica, obtiene +1RE. Podrá acumular hasta 2 de estos puntos, y los perderá al final de la partida '
                 'si no son utilizados; no los recuperará una vez gastados.'},
 {'id': 'dioses_del_este_gargavvan_oracion_de_la_vida_y_la_muerte',
  'nombre': 'Oración de la Vida y la Muerte',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje que realiza la bendición obtiene +3 a tiradas de Medicina por una escena. Luego de cada tirada de dicha habilidad '
                 'para recuperar Puntos de Sangrado de un objetivo, el personaje puede quitarse hasta 5 Puntos de Vida para recuperar hasta 5 Puntos '
                 'de Sangrado extra (recupera tantos Puntos de Sangrados como Puntos de Vida quiera utilizar). Este efecto no cuesta acciones extra '
                 'del turno y puede realizarlo aunque haya obtenido 1 solo éxito en la tirada de Medicina. Si un aliado muere en presencia del '
                 'personaje y Oración de la Vida y la Muerte está activa, este último puede gastar 1 Punto de Rezo adicional y 3 Puntos de Vida para '
                 'realizar un ritual (1 acción de preparación si se realiza en combate) y obtener +3 RE. Esta RE puede ser utilizada por el propio '
                 'personaje que realiza la bendición o puede ser repartida entre aliados que se encuentren en un radio de 12 metros. El personaje '
                 'que realiza Oración de la Vida y la Muerte debe estar tocando el cuerpo para que la bendición tenga efecto. Si la bendición ya '
                 'estaba activa en esa escena no es necesario realizar la tirada de Rezo para este efecto. Estos puntos de RE se mantienen hasta la '
                 'próxima sesión de juego si no son utilizados, pero no se recuperan si son gastados. Si un aliado muere en presencia del personaje '
                 'y Oración de la Vida y la Muerte no está activa, puede realizar la bendición con 2 Puntos de Rezo para obtener el efecto explicado '
                 'en el párrafo anterior. En este caso sí es necesario realizar la tirada correspondiente de Rezo.'},
 {'id': 'dioses_del_este_gargavvan_poder_de_la_sangre',
  'nombre': 'Poder de la Sangre',
  'religion': 'Dioses del Este',
  'dios': 'Gargavvan',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza un corte en su cuerpo, perdiendo entre 1 a 4 Puntos de Vida (a elección del jugador): obtiene un modificador '
                 'positivo a una única tirada de Habilidad, Ataque, Defensa o chequeo de Característica, igual al valor de Puntos de Vida quitados '
                 'al realizar el ritual (1 Punto de Vida = +1, 2 Puntos de Vida= +2, etc.). Este modificador puede ser utilizado una única vez '
                 'durante la duración de la bendición, y ésta se termina cuando eso suceda. Puede utilizar el modificador luego de la tirada que '
                 'quiere afectar, pero antes de conocer su efecto. Si la tirada de Rezo falla, igual se pierden los Puntos de Vida de su costo. Si '
                 'el personaje se quita 3 o 4 Puntos de Vida como costo, la tirada de Rezo será satisfactoria con 1 éxito.'},
 {'id': 'dioses_del_este_hugrr_bendicion_de_hugrr',
  'nombre': 'Bendición de Hugrr',
  'religion': 'Dioses del Este',
  'dios': 'Hugrr',
  'costo_rezo': '3 o 4',
  'duracion': '1 día',
  'preparacion': 'media hora',
  'objetivo': 'el personaje que realiza la bendición (costo: 3 Puntos de Rezo) o el personaje o 2 aliados de Fe 2 o más que participen del ritual '
              '(costo: 4 Puntos de Rezo)',
  'descripcion': 'Se debe sacrificar un animal mediano o grande en honor a Hugrr, o una persona voluntaria debe quitarse 15 Puntos de Vida. Los '
                 'objetivos obtienen +1 o +2 RE (2 o 3 éxitos en la tirada de Rezo, respectivamente), +1 Coraje, los 20 obtenidos en chequeos de '
                 'Coraje no restan éxitos (siguen contando como no-éxitos) y pueden repetirse dichos chequeos con 1 RE. La RE obtenida se pierde si '
                 'no es utilizada al finalizar la bendición. Una vez en la duración de la bendición, los objetivos de Fe 4 o 5 pueden utilizar 1 RE '
                 'para sumar +2 daño a todo ataque que realicen en una ronda hacia Criaturas Fantásticas y Dragones. Activar este efecto no gasta '
                 'acciones, pero debe ser hecho en el turno del personaje. Bendición de Hugrr puede ser realizada con una única vez por semana.'},
 {'id': 'dioses_del_este_hugrr_fe_en_hugrr',
  'nombre': 'Fe en Hugrr',
  'religion': 'Dioses del Este',
  'dios': 'Hugrr',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Hugrr puede realizarse con éxito '
                 'una sola vez por escena.'},
 {'id': 'dioses_del_este_hugrr_furia_de_hugrr',
  'nombre': 'Furia de Hugrr',
  'religion': 'Dioses del Este',
  'dios': 'Hugrr',
  'costo_rezo': '1 o 2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición (costo: 1 Punto de Rezo) o un aliado de Fe 2 o más en un radio de 6 metros (costo: 2 Puntos de '
              'Rezo)',
  'descripcion': 'El objetivo puede sumar +1d6 daño en un ataque cuerpo a cuerpo de su elección; puede decidir su uso luego de ver la tirada de '
                 'Defensa del enemigo pero antes de la tirada de daño. El efecto puede ser realizado una única vez durante la duración de la '
                 'bendición, y ésta se termina cuando eso suceda.'},
 {'id': 'dioses_del_este_hugrr_poder_de_la_sangre',
  'nombre': 'Poder de la Sangre',
  'religion': 'Dioses del Este',
  'dios': 'Hugrr',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza un corte en su cuerpo, perdiendo entre 1 a 4 Puntos de Vida (a elección del jugador): obtiene un modificador '
                 'positivo a una única tirada de Habilidad, Ataque, Defensa o chequeo de Característica, igual al valor de Puntos de Vida quitados '
                 'al realizar el ritual (1 Punto de Vida = +1, 2 Puntos de Vida= +2, etc.). Este modificador puede ser utilizado una única vez '
                 'durante la duración de la bendición, y ésta se termina cuando eso suceda. Se debe declarar su uso antes de ver el resultado de la '
                 'tirada que se quiere afectar. Si la tirada de Rezo falla, igual se pierden los Puntos de Vida de su costo. Si el personaje se '
                 'quita 3 o 4 Puntos de Vida como costo, la tirada de Rezo será satisfactoria con 1 éxito.'},
 {'id': 'dioses_del_este_hugrr_sangre_de_hugrr',
  'nombre': 'Sangre de Hugrr',
  'religion': 'Dioses del Este',
  'dios': 'Hugrr',
  'costo_rezo': '3',
  'duracion': 'un día',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje pinta un arma cuerpo con su sangre, quitándose 4 Puntos de Vida. Obtiene +1 Ataque y +1 al daño realizado con dicha '
                 'arma, y repite gratis las tiradas de Ataque que hayan resultado en una Pifia, quedándose con el segundo resultado. Si el personaje '
                 'tiene Fe 5 obtiene el siguiente efecto adicional: cuando derrote a un enemigo utilizando el arma bendita, realiza +1 daño '
                 'adicional en ataques posteriores durante esa escena. Este efecto no es acumulativo: al activarse se mantiene, pero no aumenta por '
                 'cada enemigo derrotado.'},
 {'id': 'dioses_del_este_multure_circulo_de_miedo',
  'nombre': 'Círculo de Miedo',
  'religion': 'Dioses del Este',
  'dios': 'Multure',
  'costo_rezo': '3 o 4',
  'duracion': 'ver descripción',
  'preparacion': '10 minutos',
  'objetivo': 'ver descripción',
  'descripcion': 'El personaje pinta símbolo de Multure en columnas, paredes, rocas o árboles, ocupando un área de hasta 10 metros de diámetro. Si '
                 'cualquier persona diferente al personaje entra en el círculo deberá realizar un Chequeo de Coraje. Si la bendición fue realizada '
                 'con 3 Puntos de Rezo, dicho chequeo se supera con 2 éxitos; si fue hecha con 4 Puntos de Rezo se necesitarán 3 éxitos. Si es de '
                 'noche se obtiene un modificador negativo de -2 al chequeo de Coraje. Toda persona que no supere el chequeo de Coraje caerá presa '
                 'de un terror inexplicable: obtendrá -2 a toda acción que realice durante 1 hora (Habilidades, Ataque, Defensa y chequeos de '
                 'Características). Si entra en combate con este efecto, puede gastar 1 acción de su turno para intentar superar el chequeo de '
                 'Coraje: si lo hace, anula los efectos del Círculo por una ronda; al inicio de su próximo turno, si quiere mantenerse sin '
                 'modificadores negativos, deberá gastar una acción para realizar nuevamente el Chequeo. Círculo de Miedo no afecta a objetivos que '
                 'tengan a Multure como su dios principal. Tampoco afecta a animales, Criaturas Fantásticas ni Dragones. El personaje puede nombrar '
                 'hasta 2 aliados al momento de realizar la bendición; dichos aliados no se verán afectados por el círculo. Círculo de Miedo es '
                 'permanente hasta que los símbolos sean borrados. Un personaje puede mantener activo un único círculo a la vez.'},
 {'id': 'dioses_del_este_multure_fe_en_multure',
  'nombre': 'Fe en Multure',
  'religion': 'Dioses del Este',
  'dios': 'Multure',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Multure puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_del_este_multure_hoja_del_miedo',
  'nombre': 'Hoja del Miedo',
  'religion': 'Dioses del Este',
  'dios': 'Multure',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje realiza +1 daño en ataques cuerpo a cuerpo. Todo enemigo humano que reciba daño de un ataque cuerpo a cuerpo del '
                 'personaje debe realizar un chequeo de Coraje: • 3 o más éxitos: sin efecto. • 2 éxitos: -3 al próximo ataque que realice antes del '
                 'final de su próximo turno. • 1 éxito: -3 a todo ataque que realice hasta el final de su próximo turno, y -2 al próximo chequeo de '
                 'Coraje que deba realizar en esa escena. • Ningún éxito: el enemigo se encuentra paralizado por el miedo y pierde una acción de su '
                 'próximo turno. Obtiene -2 al próximo chequeo de Coraje que deba realizar en esa escena. Un mismo enemigo debe realizar el chequeo '
                 'de Coraje una única vez por escena, aunque sea herido varias veces por el mismo personaje.'},
 {'id': 'dioses_del_este_multure_ritual_de_pesadillas',
  'nombre': 'Ritual de Pesadillas',
  'religion': 'Dioses del Este',
  'dios': 'Multure',
  'costo_rezo': '3',
  'duracion': '1 día',
  'preparacion': 'ver descripción',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'Previo a descansar en la noche, el personaje pide a Multure que se le aparezca en sus sueños en forma de múltiples pesadillas, con '
                 'el fin de batallarlas y obtener los beneficios de la bendición al inicio del día. Durante ese descanso (que no puede ser realizado '
                 'con la hierba Anku) no recuperará los Puntos de Rezo utilizados para realizar Ritual de Pesadillas. Luego de completar el descanso '
                 'de ocho horas, debe realizar un chequeo de Coraje (este chequeo no puede ser modificado por ningún efecto, excepto Ventajas o RE): '
                 '193 3 o más éxitos: si tiene que realizar un chequeo de Coraje ese día, podrá obtener 3 éxitos automáticamente, sin necesidad de '
                 'realizar la tirada. Podrá utilizar este efecto una única vez, y no podrá hacerlo para un nuevo intento de Ritual de Pesadillas. El '
                 'personaje obtiene un modificador positivo de Coraje/2 para utilizar en cualquier tirada de Habilidad, chequeo de Característica, '
                 'Ataque o Defensa. Puede decidir su uso luego de ver la tirada que quiere afectar, pero antes de conocer su efecto. Este '
                 'modificador podrá ser utilizado 3 veces durante ese día (una única vez por tirada). Su cálculo no puede ser afectados por ningún '
                 'factor que afecte Coraje, como amuletos, hierbas, bendiciones o hechizos. • 2 éxitos: si tiene que realizar un chequeo de Coraje '
                 'ese día, podrá obtener 2 éxitos automáticamente, sin necesidad de realizar la tirada. Podrá utilizar este efecto una única vez, y '
                 'no podrá hacerlo para un nuevo intento de Ritual de Pesadillas. El personaje obtiene un modificador positivo de Coraje/2 para '
                 'utilizar en cualquier tirada de Habilidad, chequeo de Característica, Ataque o Defensa. Puede decidir su uso luego de ver la '
                 'tirada que quiere afectar, pero antes de conocer su efecto. Este modificador podrá ser utilizado 2 veces durante ese día (una '
                 'única vez por tirada). Su cálculo no puede ser afectados por ningún factor externo que afecte Coraje, como amuletos, hierbas, '
                 'bendiciones o hechizos. • 1 éxito: no obtiene los beneficios de la bendición, pero recupera los Puntos de Rezo de su costo. • '
                 'Ningún éxito: el personaje es superado por el contenido de las pesadillas. Obtiene -1 a todo chequeo de Coraje que realice el '
                 'próximo día. • Éxitos negativos: el personaje cae presa del terror ocasionado por las pesadillas. No recuperará Puntos de Vida ni '
                 'Puntos de Rezo en ese descanso y obtiene -2 a todo chequeo de Coraje que realice el próximo día. Si el personaje desea realizar '
                 'Ritual de Pesadillas varias noches seguidas, obtiene -3 acumulativo al chequeo de Coraje por cada noche previa en que haya '
                 'intentado la Bendición (segunda noche: -3, tercer noche: -6, etc.) Estos modificadores desaparecen al descansar una noche completa '
                 'sin realizar la bendición.'},
 {'id': 'dioses_del_este_multure_sueno_reparador',
  'nombre': 'Sueño Reparador',
  'religion': 'Dioses del Este',
  'dios': 'Multure',
  'costo_rezo': '1',
  'duracion': 'ver descripción',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje que realiza la bendición o un aliado de Fe 2 o más en un radio de 3 metros',
  'descripcion': 'Previo a descansar en la noche el personaje reza a Multure para que nada perturbe el descanso del objetivo. Si el objetivo logra '
                 'dormir una noche entera recuperará 1d6 Puntos de Vida extra y podrá repetir el d20 de recuperación de Puntos de Vida y quedarse '
                 'con el mejor resultado. Si el objetivo descansa cuatro horas este efecto no se consigue, pero se considera que descansa como una '
                 'noche entera, recuperando los Puntos de Rezo y los Puntos de Vida correspondientes.'},
 {'id': 'dioses_del_este_valathea_bendicion_de_valathea',
  'nombre': 'Bendición de Valathea',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': '1 minuto',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje reza a su Diosa y obtiene 1 Dado de la Persuasión. Durante esa escena, puede gastar dicho dado y tirar 1d6 para dar '
                 'ese modificador positivo a una tirada de Comercio o Elocuencia que realice; puede decidir su uso luego de ver el resultado de la '
                 'tirada que quiere afectar. El personaje realiza una tirada de Comercio y su objetivo es 12: en los 3d20 obtiene 10, 14 y 18, un '
                 'solo éxito, mala cosa…pero tiene un Dado de la Persuasión, y decide tirarlo para intentar lograr más éxitos. Obtiene 3 en dicho '
                 'dado, por lo que su objetivo en esa tirada para a ser 15 (12+3), ¡y el resultado final son 2 éxitos! Las cosas pintan mejor para '
                 'obtener un precio adecuado por esa espada….'},
 {'id': 'dioses_del_este_valathea_escudo_divino',
  'nombre': 'Escudo Divino',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje debe estar utilizando un escudo en una de sus manos. Obtiene 2 Dados de Protección Divina, los cuales podrá utilizar '
                 'durante la duración de la bendición para sumar +1d6 a una de sus tiradas de Defensa con el escudo, o para dar -1d6 a una tirada de '
                 'Ataque con un arma a distancia realizada hacia él. Debe decidir el uso de este dado luego de la tirada de Ataque del enemigo, pero '
                 'antes de la tirada de daño. Una vez gastados todos los dados, la bendición se termina. Los dados no utilizados se pierden al '
                 'finalizar la escena. Podrá utilizar un único dado por vez. Un arquero ataca al personaje, y el objetivo de su tirada es 10. '
                 'Realiza el ataque, y obtiene 2, 8 y 9: 3 éxitos. Pero el personaje tiene un Dado de Protección Divina, y decide utilizarlo para '
                 'afectar la tirada de su enemigo. Obtiene un 4 en la tirada con dicho dado, por lo que el objetivo del arquero pasa a ser 6, y su '
                 'tirada resulta finalmente en 1 éxito, errando inofensivamente el flechazo. En otro ejemplo, el personaje es atacado cuerpo a '
                 'cuerpo por un Troll: la criatura obtiene 24 en su tirada de Ataque, y la Defensa del personaje resulta en 22. Antes de conocer el '
                 'resultado del golpe, decide utilizar su Dado de Protección Divina: obtiene 3 en el d6, y su Defensa pasa a ser 25, deteniendo el '
                 'ataque con su escudo.'},
 {'id': 'dioses_del_este_valathea_fe_en_valathea',
  'nombre': 'Fe en Valathea',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición',
  'descripcion': 'El personaje obtiene 2 puntos de RE durante una escena; estos puntos se pierden si no son utilizados al finalizar la misma y no se '
                 'recuperan una vez gastados. Esto no puede sumarse a los puntos de RE adquiridos con Rezar. Fe en Valathea puede realizarse con '
                 'éxito una sola vez por escena.'},
 {'id': 'dioses_del_este_valathea_inspiracion_divina',
  'nombre': 'Inspiración Divina',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'personaje que realiza la bendición o un aliado en un radio de 9 metros',
  'descripcion': 'El objetivo obtiene +3 en una tirada de Habilidad o chequeo de Característica de su elección, y los 20 obtenidos en esa tirada no '
                 'restan éxitos (siguen contando como no-éxitos); debe decidir el uso de este efecto antes a ver el resultado de la tirada que '
                 'quiere afectar. Si posee Fe 3 a 5 puede gastar 1 RE para convertir un dado de éxito en un 1. Puede realizar este último efecto una '
                 'única vez por tirada. El efecto de Inspiración Divina puede ser realizado una única vez en la duración de la bendición, y ésta '
                 'termina cuando eso suceda. Inspiración Divina no afecta tiradas de Ataque, Defensa, Rezo o Magia. No puede realizarse sobre un '
                 'objetivo en el que está activo el hechizo Inspirar.'},
 {'id': 'dioses_del_este_valathea_bendicion_de_la_tranquilidad',
  'nombre': 'Bendición de la Tranquilidad',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '2',
  'duracion': 'una escena',
  'preparacion': '5 minutos',
  'objetivo': 'el personaje y hasta 4 aliados en un radio de 6 metros',
  'descripcion': 'Los objetivos recuperan 1d6+2 Puntos de Vida y obtienen +1 a tiradas de Leer y Escribir, Herrería, Cocinar, Hierbas y Pociones y '
                 'Manualidades durante una escena. Un único objetivo de Fe 4 o 5 puede realizar un chequeo de Coraje + Sabiduría. Si obtiene 3 o más '
                 'éxitos recupera 1 RE, sin superar su máximo. Bendición de la Tranquilidad no puede ser realizada durante el combate.'},
 {'id': 'dioses_del_este_valathea_suerte_de_valathea',
  'nombre': 'Suerte de Valathea',
  'religion': 'Dioses del Este',
  'dios': 'Valathea',
  'costo_rezo': '1',
  'duracion': 'una escena',
  'preparacion': 'instantáneo (puede realizarse en una acción)',
  'objetivo': 'el personaje que realiza la bendición o un aliado en un radio de 6 metros',
  'descripcion': 'Durante esa escena, la próxima vez que el objetivo obtenga un 1 en un d20 de Ataque o Defensa cuerpo a cuerpo, podrá repetir dicho '
                 'dado y quedarse con.'}]

HECHIZOS_BLANCA = [{'nombre': 'Detectar Esencia',
  'nivel': 1,
  'em': '4',
  'dificultad': '-',
  'disimulo': '4',
  'texto': 'El mago realiza un corto ritual de 1 minuto sobre un pequeño objeto de metal, como una moneda.\n'
           'Durante la próxima hora, si cualquier persona en un radio de 10 metros realiza un hechizo de Magia Arcana, Blanca o Negra que tenga como '
           'costo 8 o más de EM, el objeto metálico comenzará a vibrar levemente, siempre y cuando se mantenga en las manos del mago. Si se obtienen '
           '4 o más éxitos en la tirada de Magia al realizar Detectar Esencia, este efecto se dará frente a hechizos que tengan como costo 6 o más '
           'de EM, siempre y cuando no tengan Disimulo 5. Detectar Esencia no detecta maldiciones, encantamientos ni hechizos activos que no estén '
           'siendo lanzados exactamente en ese momento (por ejemplo Dominación o Lazo Mortal)'},
 {'nombre': 'Localizar Objeto',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '2 al momento de realizar el encantamiento.',
  'texto': 'Encantamiento. Dificultad para Detectar: 5. Dificultad para Anular: 1.\n'
           'El personaje realiza un ritual de minutos de duración sobre un objeto que tenga en sus manos. Mientras el encantamiento esté activo el '
           'mago sabrá la localización exacta de dicho objeto siempre y cuando se encuentre a 1km o menos de él. El encantamiento se mantiene el '
           'tiempo que el personaje desee, quitándose 4 puntos a su máximo de EM; puede anular el encantamiento en cualquier momento, recuperando '
           'dichos puntos. Un personaje no puede mantener encantado más de un objeto a la vez.'},
 {'nombre': 'Luz',
  'nivel': 1,
  'em': '2/5min',
  'dificultad': '-',
  'disimulo': '1',
  'texto': 'Ilumina un radio de 6 metros alrededor de la mano del mago, o éste puede tocar una superficie sólida y dejar la fuente de luz en dicho '
           'lugar, con el mismo costo de EM. No puede mantener encendido más de un punto de luz a la vez.'},
 {'nombre': 'Luz Repentina',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '0',
  'texto': 'Una esfera de intensa luz aparece delante del mago, afectando a los enemigos que lo estén viendo en un radio de 12 metros. Todo enemigo '
           'afectado obtiene -3 en el próximo Ataque que realice antes del inicio del próximo turno del mago; afecta un único ataque por enemigo. La '
           'Defensa Pasiva de los afectados no afecta la Dificultad del hechizo. Si luz Repentina se realiza a plena luz del día, en un ambiente con '
           'mucha luz natural, solo afectará a enemigos en un radio de 6 metros.'},
 {'nombre': 'Manipular Cerradura',
  'nivel': 1,
  'em': '4',
  'dificultad': '-',
  'disimulo': '4',
  'texto': 'El mago susurra unas palabras y modifica el mecanismo de una cerradura o candado que esté tocando. Debe elegir uno de los siguientes '
           'efectos:\n'
           '1. Mejora el mecanismo de seguridad de la cerradura: -3 a las tiradas de Forzar Mecanismo sobre esa cerradura, durante un día.\n'
           '2. Debilita el mecanismo de la cerradura, y la hace más vulnerable a ser abierta: +3 a las tiradas de Forzar Mecanismo sobre esa '
           'cerradura, durante un día.\n'
           'Manipular Cerradura requiere una acción de preparación si se realiza en combate.'},
 {'nombre': 'Oído Traductor',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '5',
  'texto': 'El mago entenderá a cualquier persona que esté hablando (sin importar el idioma) durante una escena. El hechizo no permite hablar un '
           'idioma que el personaje no posea.'},
 {'nombre': 'Pasos sin Huellas',
  'nivel': 1,
  'em': '3',
  'dificultad': '-',
  'disimulo': '3',
  'texto': 'El personaje no dejará huellas por una distancia de 500 metros; todo enemigo que quiera rastrearlo obtiene un modificador negativo de -4 '
           'a tiradas de Supervivencia y chequeos de Percepción. El mago puede gastar 2 puntos adicionales de EM por cada aliado que quiera hacer '
           'objetivo del hechizo, siempre y cuando caminen cerca de él. La Dificultad del hechizo aumenta en +1 por cada objetivo extra. Pasos sin '
           'Huellas no otorga modificadores a Discreción ni hará que el mago se mueva de forma más silenciosa.'},
 {'nombre': 'Protección de la Esencia',
  'nivel': 1,
  'em': '2',
  'dificultad': '1',
  'disimulo': '5',
  'texto': 'El mago utiliza su Esencia Mágica para disminuir la letalidad de una futura herida. Durante una ronda (hasta el inicio de su próximo '
           'turno), la próxima vez que reciba daño de un ataque deberá tirar 1d6: restará el resultado al daño recibido luego de contar armadura, y '
           'también restará ese valor a su EM; si no posee la EM necesaria, restará el valor de la EM que posea. Protección de la Esencia no puede '
           'ser utilizado contra daño de venenos ni hechizos de Magia Negra de Nivel 4 o mayor. El efecto del hechizo podrá ser utilizado una única '
           'vez en su duración. Billen realiza Protección de la Esencia en su turno, gastando 2 EM por su costo. Antes de su próximo turno es '
           'impactado por una flecha, que le realizaría 12 puntos de daño. Sin embargo, tira 1d6 del hechizo, y obtiene 4: el flechazo le realiza un '
           'total de 8 puntos de daño (12-4), y Billen debe quitarse en ese momento 4 extra de EM como costo final del hechizo.'},
 {'nombre': 'Sonoridad', 'nivel': 1, 'em': '3', 'dificultad': '-', 'disimulo': '0', 'texto': 'Triplica el volumen de voz del mago por una escena.'},
 {'nombre': 'Aura de Discreción',
  'nivel': 2,
  'em': '5',
  'dificultad': '1',
  'disimulo': '5',
  'texto': 'El mago obtiene +3 a tiradas de Discreción y los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos), '
           'durante una escena. Aura de Discreción no tiene efecto si el personaje ya realizó cualquier ataque o acción ofensiva contra un enemigo '
           'en esa escena, y su efecto termina si eso sucede. La Defensa Pasiva de los enemigos no afecta la Dificultad del hechizo.'},
 {'nombre': 'Camuflarse',
  'nivel': 2,
  'em': '4',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El personaje pasa totalmente desapercibido para los animales por una escena, mientras no ataque o realice alguna acción contra ellos. '
           'Camuflarse no tendrá efecto si el personaje ya realizó alguna acción hostil contra dichos animales. No afecta animales controlados por '
           'magos, ni a un mago transformado en animal. No afecta a Criaturas Fantásticas ni Dragones.'},
 {'nombre': 'Curar',
  'nivel': 2,
  'em': '5',
  'dificultad': '2',
  'disimulo': '2',
  'texto': 'Puede hacer objetivo al propio personaje o un objetivo que se encuentre a un máximo de 6 metros de distancia. Cura instantáneamente al '
           'objetivo, dependiendo los éxitos obtenidos en la tirada de Magia:\n'
           '• 2 éxitos: 7 Puntos de Vida\n'
           '• 3 éxitos: 10 Puntos de Vida\n'
           '• 4 éxitos: 14 Puntos de Vida\n'
           '• 5 o más éxitos: 20 Puntos de Vida Si el personaje está tocando al objetivo la Dificultad pasa a ser 1 y el Disimulo 3. Curar no tiene '
           'efecto si el objetivo se encuentra perdiendo Puntos de Sangrados.'},
 {'nombre': 'Dedos Mágicos',
  'nivel': 2,
  'em': '3',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'El personaje puede maniobrar un objeto como si lo tuviese en su mano, a una distancia máxima de 6 metros. El objeto tiene que ser '
           'relativamente pequeño, como una llave, una cuerda liviana, monedas, una cerradura o candado. Si el objeto se encuentra a menos de 3 '
           'metros puede ser atraído hacia el mago. Dedos Mágicos no puede ser utilizado para atacar con el objeto agarrado.'},
 {'nombre': 'Desviar',
  'nivel': 2,
  'em': '3',
  'dificultad': '1',
  'disimulo': '1',
  'texto': 'Desvía un proyectil (ataque a distancia con flecha, lanza o similar) que esté dirigido hacia el personaje. El mago debe ganar una tirada '
           'de Reacción Enfrentada contra el enemigo y luego realizar el hechizo, sin gastar acciones de combate. En lugar de esto puede realizar '
           'Desviar como una Acción de Interrupción: el mago pierde su próxima acción de combate y se considera que gana automáticamente el chequeo '
           'de Reacción Enfrentada. La Defensa Pasiva del enemigo no se toma en cuenta al realizar Desviar. El mago puede utilizar Desviar luego de '
           'conocer el resultado de la tirada de Ataque del enemigo, pero antes de la tirada de daño.'},
 {'nombre': 'Detectar',
  'nivel': 2,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': 'depende de la maldición',
  'texto': 'Detecta una maldición o encantamiento de un objeto o persona que se encuentre a un máximo de 3 metros de distancia. Todas las '
           'maldiciones y algunos encantamientos poseen una Dificultad para Detectar; ésta es un modificador negativo que se resta al objetivo de la '
           'tirada de Magia al realizar Detectar. Algunos encantamientos no poseen esta dificultad; se considera que son visibles sin necesidad de '
           'ser detectados, aunque puede utilizarse este hechizo o la habilidad Teoría de la Magia para conocer las características exactas del '
           'encantamiento. Un personaje quiere investigar si una daga de apariencia muy sospechosa está maldita: el objetivo de su tirada de Magia '
           'es 15, y obtiene en los dados 3, 12 y 18… ¿2 éxitos? Tu como Director de Juego sabes que esa hermosa pero traicionera daga está '
           'encantada con Maldición del Ladrón, maldición de Magia Negra cuya Dificultad para ser detectada es 6…por lo tanto, el objetivo de la '
           'tirada del personaje es 9 (aunque él no lo sepa con exactitud), y su tirada resulta en 1 solo éxito…'},
 {'nombre': 'Detectar Criatura',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'El mago realiza un corto ritual de unos minutos sobre un pequeño trozo de hierro, y debe elegir una especie de Criatura Fantástica o '
           'Dragón (por ejemplo Troll, Vukrolak, Berbitz, Dragones, etc.). Durante la próxima hora, el hierro emitirá un leve brillo azul cuando al '
           'menos una criatura del tipo elegido se encuentre en un radio de 100 metros. El mago no sabrá el número ni la localización exacta de las '
           'criaturas detectadas. Detectar Criatura no sirve para detectar Pookahs, pero mientras el efecto esté activo, ninguna de esas criaturas '
           'se acercará al hierro, o intentará alejarse lo antes posible.'},
 {'nombre': 'Encantar Libro I',
  'nivel': 2,
  'em': '8',
  'dificultad': '2',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '8 horas',
  'texto': 'Encantamiento. La Dificultad para Detectar y Anular estará dada según el efecto elegido. El mago encanta su libro de magia con uno de '
           'los efectos explicados a continuación. El encantamiento elegido se mantiene activo hasta que sea anulado o el libro sea destruido. No '
           'pueden mantenerse activos dos o más efectos de Encantar Libro I al mismo tiempo; si el mago desea cambiar de efecto deberá anular el '
           'encantamiento y volver a realizarlo con el nuevo efecto elegido. No podrá encantar otro libro que no sea el propio.\n'
           'Sed de Poder. El libro estará muy dispuesto a aprender nuevos hechizos y conocimiento. El personaje obtiene +1 a Leer y Escribir para '
           'aprender nuevos hechizos, y el tiempo necesario para hacerlo disminuye 1 día (mínimo 1). Dificultad para Detectar: 2. Dificultad para '
           'Anular: 1 Camuflaje. A simple vista el libro parece un tomo de historia o hierbas. Se requiere un chequeo de Percepción, Inteligencia o '
           'Teoría de la Magia de 3 éxitos con un modificador de -4 para detectar que se trata de un libro de magia. Si el libro es inspeccionado '
           'con detalle y leído, la ilusión se rompe y el lector se dará cuenta enseguida que no es un libro común y corriente. Dificultad para '
           'Detectar: 4. Dificultad para Anular: -.\n'
           'Candado. El libro no puede ser abierto por otra persona que no sea el mago. Dificultad para Detectar: 1. Dificultad para Anular: 2.\n'
           'Preparación. Al comienzo de cada día el mago puede elegir un hechizo de su lista. Dicho hechizo disminuye su Dificultad en 1 punto '
           'durante ese día. Dificultad para Detectar: 4. Dificultad para Anular: 1.'},
 {'nombre': 'Gran Oído',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '5',
  'texto': 'El mago obtiene +3 a chequeos de Percepción en los que el oído sea el principal sentido involucrado, durante una escena.'},
 {'nombre': 'Largo Susurro',
  'nivel': 2,
  'em': '3',
  'dificultad': '-',
  'disimulo': '5',
  'texto': 'Un único objetivo en el rango de visión del mago a un máximo de 20 metros escuchará perfectamente lo que éste diga, como un susurro. Las '
           'palabras provendrán del mago pero apenas moverá sus labios para pronunciarlas, sin emitir ningún sonido.'},
 {'nombre': 'Luz Total',
  'nivel': 2,
  'em': '5',
  'dificultad': '1',
  'disimulo': '0',
  'texto': 'Ilumina completamente una habitación o ambiente cerrado de un máximo de 25x25 metros, durante una escena.'},
 {'nombre': 'Mensaje',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '3 al momento de escribir el mensaje',
  'texto': 'El mago escribe un mensaje de hasta 20 palabras en un idioma que conozca, en una superficie de papel, madera o piedra, mientras '
           'pronuncia en voz alta el hechizo. Luego de escritas las letras desaparecerán, sin dejar rastro de su existencia. Cualquier persona que '
           'realice el hechizo Detectar (Dificultad: 3) sobre la superficie revelará las palabras y podrá leerlas; luego, el mensaje se borrará para '
           'siempre. Un mago puede mantener un único mensaje escrito; éste desaparecerá cuando sea leído, o la superficie destruida.\n'
           'Si alguien realiza la habilidad Detectar Maldición de la especialidad en Rezo Exorcista, revelará que hay algo mágico escrito, pero no '
           'podrá leerlo.'},
 {'nombre': 'Ojo de Halcón',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '5',
  'texto': 'El mago obtiene +3 a chequeos de Percepción en los que la vista sea el principal sentido involucrado, durante una escena.'},
 {'nombre': 'Protección I',
  'nivel': 2,
  'em': 'var',
  'dificultad': '*',
  'disimulo': '2',
  'em_texto': 'Nivel del hechizo objetivo + 1',
  'texto': 'Anula completamente un hechizo que vaya dirigido directamente al mago. El personaje debe ganar un chequeo de Reacción Enfrentada contra '
           'el mago enemigo y luego realizar Protección I, sin gastar acciones de su turno. Si Protección I es realizado con éxito, el hechizo '
           'enemigo no tendrá ningún efecto sobre el personaje.\n'
           'La Dificultad de Protección I es la misma que la del hechizo del que se desea proteger. Protección I no puede realizarse contra un '
           'hechizo que vaya dirigido hacia otro objetivo diferente al personaje.'},
 {'nombre': 'Rayo de Descarga',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '0',
  'texto': 'Un rayo de energía mágica se desprende de una de las manos del mago, impactando en el objetivo. Alcance de 12 metros. Realiza 1d6+2 daño '
           'mágico, sumando +1 de daño por cada éxito por encima del segundo (3 éxitos: 1d6+3, 4 éxitos 1d6+4, etc.). Si el objetivo posee armadura '
           'de metal en la mayoría de su cuerpo suma +2 al daño realizado.'},
 {'nombre': 'Valor',
  'nivel': 2,
  'em': '5',
  'dificultad': '-',
  'disimulo': '4',
  'texto': 'Afecta al mago y hasta 2 aliados en un radio de 12 metros. Durante una escena, los objetivos pueden repetir un único chequeo de Coraje '
           'sin necesidad de gastar puntos de RE, quedándose con el segundo resultado.'},
 {'nombre': 'Anular',
  'nivel': 3,
  'em': 'var',
  'dificultad': '*',
  'disimulo': '2',
  'em_texto': 'Dificultad para Anular del objetivo + 2',
  'dificultad_texto': 'depende de la maldición o encantamiento',
  'texto': 'Anula la maldición o encantamiento de un objeto que se encuentre a un máximo de 3 metros del mago. Todas las maldiciones y algunos '
           'encantamientos poseen una Dificultad para Anular; ésta es un modificador negativo que afectará la tirada de Magia al realizar el '
           'hechizo. Si no se reconoció la maldición previamente se obtiene +4 a la Dificultad de Anular.\n'
           'Si Anular se realiza en combate requerirá una acción de preparación. Este hechizo no puede ser utilizado para anular una maldición de '
           'una persona (ver el hechizo Exorcizar).'},
 {'nombre': 'Arma de la Esencia',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'El mago transfiere parte de su Esencia Mágica a un arma cuerpo a cuerpo que esté utilizando en ese momento. Obtiene 1 Dado de Esencia '
           'por cada éxito de la tirada de Magia. Durante esa escena, cuando realice daño con dicha arma en un ataque cuerpo a cuerpo, puede gastar '
           '1 Dado de Esencia para realizar 1d6 daño mágico. Este daño se adjudica luego del realizado por el arma, por lo que no cuenta para el '
           'Valor Crítico del enemigo. Puede gastar hasta 2 Dados de Esencia por golpe.\n'
           'Arma de la Esencia no puede ser realizado nuevamente mientras el arma aun posea algún Dado de Esencia. El efecto del hechizo podrá ser '
           'utilizado solo por el mago que lo realizó.'},
 {'nombre': 'Armadura I',
  'nivel': 3,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'texto': 'El objetivo puede ser el mago u otra persona a una distancia máxima de 6 metros. Aumenta 1 Nivel la armadura del objetivo contra Filo, '
           'Punzante o Contundente (uno a elección), por tantas rondas como éxitos se obtuvieron al realizar el hechizo. Afecta todas las '
           'localizaciones del cuerpo. Si el objetivo ya posee armadura Nivel III contra el tipo de daño elegido, agrega Resistente 4 a dicha '
           'protección. Si el objetivo ya posee armadura Nivel III Resistente contra el tipo de daño elegido, el hechizo no tendrá efecto.\n'
           'Armadura I puede realizarse en un objetivo sin armadura, obteniendo Nivel I de protección contra el tipo de daño elegido.\n'
           'La Dificultad del hechizo depende del mayor Nivel de armadura que posea el objetivo contra el tipo de daño elegido, en cualquier '
           'localización:\n'
           '• Ninguna: Dificultad 1\n'
           '• Nivel I: Dificultad 2\n'
           '• Nivel II: Dificultad 3\n'
           '• Nivel III: Dificultad 5'},
 {'nombre': 'Armadura II',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'El mago o un aliado a un máximo de 6 metros obtiene armadura Nivel I contra daño mágico y contra fuego, por tantas rondas como éxitos '
           'obtuvo al realizar Armadura II.'},
 {'nombre': 'Atracción',
  'nivel': 3,
  'em': '6',
  'dificultad': '*',
  'disimulo': '1 mientras el mago está preparando el hechizo; luego Disimulo 5.',
  'dificultad_texto': 'Coraje del objetivo -2',
  'texto': 'El hechizo requiere 5 minutos de preparación y un objeto, prenda de ropa o representación física (una estatua, pintura, dibujo, etc.) de '
           'la persona objetivo; se deber tener en cuenta la Defensa Pasiva del objetivo al realizar la tirada de Magia. El mago obtiene +4 a '
           'tiradas de Elocuencia hacia el objetivo y los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos). La '
           'duración de Atracción será de tantas horas como éxitos se obtuvieron al realizar el hechizo.'},
 {'nombre': 'Aura de Discreción II',
  'nivel': 3,
  'em': '7',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El mago y hasta 4 objetivos obtienen +3 a tiradas de Discreción durante una escena y los 20 obtenidos en dichas tiradas no restan éxitos '
           '(siguen contando como no-éxitos). El efecto sobre los aliados se mantiene mientras se encuentren relativamente cerca del mago.\n'
           'Si el mago posee este hechizo se considera que también puede realizar Aura de Discreción I.'},
 {'nombre': 'Aura de Vitalidad',
  'nivel': 3,
  'em': '5',
  'dificultad': '*',
  'disimulo': '2',
  'dificultad_texto': '2 o 3',
  'texto': 'Aumenta 3 puntos los Valores Críticos 1 y 2 a cualquier localización del mago y hasta 3 aliados en un radio de 6 metros, por tantas '
           'rondas como éxitos se obtuvieron en la tirada de Aura de Vitalidad. Dificultad 2 si el objetivo es solo el mago y Dificultad 3 si hace '
           'objetivo al menos a un aliado.'},
 {'nombre': 'Barrera de Energía',
  'nivel': 3,
  'em': '5-15',
  'dificultad': '2',
  'disimulo': '2 al momento de realizar el hechizo; luego la barrera es completamente invisible.',
  'texto': 'El mago traza una línea imaginaria en el piso, delante de él, con forma de semicírculo de 3 metros de diámetro. Sobre esta línea se '
           'levantará una barrera de energía invisible, cubriendo la parte de adelante y los flancos del personaje. Cualquier enemigo o aliado que '
           'atraviese dicha barrera recibirá tantos puntos de daño mágico como puntos de EM se utilizaron al momento de realizar el hechizo (mínimo '
           '5 y máximo 15), y deberá realizar un Chequeo de Fuerza de 2 éxitos. Si no lo supera obtiene -3 a todo Ataque que realice, por una ronda; '
           'el hechizo se termina cuando la barrera sea atravesada por cualquier persona o criatura (nunca afectará a más de un objetivo). La '
           'Defensa Pasiva de los enemigos no se toma en cuenta al realizar el hechizo.\n'
           'El mago puede atravesar la barrera sin recibir daño, pero el hechizo también terminará si eso sucede. La barrera no es afectada por '
           'ataques a distancia ni por hechizos que la atraviesen. El mago puede anular la barrera en el momento que desee, sin necesidad de gastar '
           'una acción, pero debe ser realizado en su turno. Si nadie activa la barrera, la misma desaparecerá en tantas rondas como éxitos se '
           'obtuvieron al realizar la tirada de Magia.'},
 {'nombre': 'Calmar',
  'nivel': 3,
  'em': '8',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': '2 o 3',
  'texto': 'Afecta a un objetivo humano a un máximo de 12 metros de distancia, quien debe realizar un Chequeo de Coraje:\n'
           '• 3 o más éxitos: hechizo sin efecto. El costo de Calmar será 5 EM en esa tirada.\n'
           '• 2 éxitos: el objetivo obtiene -3 a todo Ataque o acción ofensiva que realice hacia el mago, durante esa escena.\n'
           '• 1 éxito o menos: el objetivo queda en un trance pacífico durante esa escena, sin ganas de combatir, pero consciente de su entorno; se '
           'defenderá si es atacado.\n'
           'Cualquier efecto de Calmar se anula instantáneamente si el objetivo es atacado, y se defenderá normalmente si esto sucede.\n'
           'Si Calmar es realizado durante un combate, tendrá Dificultad 3.'},
 {'nombre': 'Confundir Mente',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El mago invade la mente de su objetivo, confundiéndolo momentáneamente: afecta a un humano que pueda ver, a un máximo de 12 metros de '
           'distancia. El objetivo debe superar un chequeo de Inteligencia de 3 éxitos. De no hacerlo, deberá tirar 1d6 para conocer el resultado '
           'del hechizo: 1-2: Obtiene -6 al próximo Ataque que realice 3-4: Debe realizar inmediatamente 1 traslado (6 metros) en una dirección al '
           'azar, siempre y cuando no implique un riesgo obvio para su vida (como caminar hacia un precipicio); si esta opción es imposible (por '
           'ejemplo, objetivo agarrado), utilizará la opción anterior. 5: No podrá utilizar Acciones de Interrupción hasta el final de su próximo '
           'turno, y pierde 1 acción de su próximo turno. 6: Debe realizar inmediatamente un ataque contra su aliado más cercano, con el arma que '
           'tenga en sus manos en ese momento, sin utilizar ninguna maestría.\n'
           'Confundir Mente puede ser realizado con éxito una única vez por objetivo en una misma escena.'},
 {'nombre': 'Curar II',
  'nivel': 3,
  'em': '8',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'Cura 1d6+5 Puntos de Vida al mago y hasta 3 aliados en un radio de 6 metros.'},
 {'nombre': 'Escudo',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '0',
  'texto': 'El mago crea un escudo anti-proyectiles delante de él, por tantas rondas como éxitos obtuvo al realizar el hechizo. Otorga -6 a todo '
           'ataque con proyectiles o armas arrojadizas que tengan como objetivo al mago y a una persona que se encuentre exactamente detrás de él. '
           'La Defensa Pasiva de los enemigos no afecta este hechizo. El escudo se ve de un color dorado pálido, y se mueve en la misma dirección '
           'que la visión del mago.'},
 {'nombre': 'Hablar en Sueños',
  'nivel': 3,
  'em': '8',
  'dificultad': '4',
  'disimulo': '0 (mientras el mago prepara el hechizo)',
  'texto': 'Se necesita un recipiente lleno de agua, un pelo del objetivo y una pluma de halcón o búho. El ritual dura 1 hora, durante el cual el '
           'mago recitará las palabras correspondientes al hechizo y el mensaje que quiere hacer llegar al objetivo (al que debe haber visto cara a '
           'cara al menos una vez en su vida). En la próxima noche que el objetivo duerma soñará con el mensaje del mago. Se puede intentar realizar '
           'el hechizo sin alguno de los componentes necesarios (el pelo y la pluma). De ser así, costará 5 EM extra por cada componente faltante. '
           'Si falta la pluma de halcón, la distancia máxima entre el mago y el objetivo al realizar el ritual será de 50km. Si falta el pelo, no '
           'podrá hacer objetivo a una persona que no tenga algún tipo de relación de amistad o confianza con el mago.'},
 {'nombre': 'Impacto',
  'nivel': 3,
  'em': '5/objetivo',
  'dificultad': '*',
  'disimulo': '1',
  'texto': 'El hechizo afecta hasta 3 objetivos que se encuentren en un área delante del mago de 6 metros de largo por 3 metros de ancho.\n'
           'La Dificultad del hechizo depende del número de objetivos elegidos:\n'
           '• 1 objetivo: Dificultad 1\n'
           '• 2 objetivos: Dificultad 2\n'
           '• 3 objetivos: Dificultad 3 Si algún objetivo es humano con Fuerza 9 o más, aumenta la Dificultad en +1.\n'
           'Se tomará en cuenta la Defensa Pasiva del objetivo que tenga mayor valor de la misma. Empuja a los objetivos en una dirección opuesta al '
           'mago una distancia de 3 a 6 metros (2 éxitos: 3 metros, 3 o más éxitos: 6 metros). Los objetivos deben superar un chequeo de Agilidad de '
           '2 éxitos o caen al suelo. No realiza daño, a menos que los objetivos impacten contra alguna superficie sólida o caigan desde una altura '
           'considerable. Si el número de objetivos iniciales eran 3 pero el mago obtiene 2 éxitos en la tirada de Magia, podrá hacer objetivo '
           'solamente a dos de ellos, a elección. Si el número de objetivos iniciales eran 2 pero el mago obtiene 1 éxito, podrá hacer objetivo a '
           'uno de ellos, siempre y cuando posea Fuerza 5 o menor.\n'
           'Impacto no afecta objetivos de más de 200kg (algunos animales, muchas Criaturas Fantásticas y todos los Dragones).'},
 {'nombre': 'Invocar lo Etéreo',
  'nivel': 3,
  'em': '4/8',
  'dificultad': '*',
  'disimulo': '2',
  'dificultad_texto': '2/4',
  'texto': 'Se debe realizar cuando el mago es atacado por un arma cuerpo a cuerpo, luego de la tirada de Ataque del enemigo, pero antes de la '
           'tirada de daño. El personaje debe ganar una tirada de Reacción Enfrentada contra el enemigo y luego realizar el hechizo, sin gastar '
           'acciones de su turno. En lugar de esto puede realizar Invocar lo Etéreo como una Acción de Interrupción: pierde su próxima acción de '
           'combate y se considera que gana automáticamente el chequeo de Reacción Enfrentada.\n'
           'Si Invocar lo Etéreo se realiza con éxito, el arma del enemigo se transforma momentáneamente en un objeto fantasma y no realizará daño '
           'en ese golpe, atravesando al mago inofensivamente. Este hechizo no podrá ser realizado si el mago ya intentó detener o esquivar ese '
           'ataque de otra forma. A su vez, si intenta defender con el hechizo y falla, no podrá realizar tirada de Defensa con armas ni Esquivar.\n'
           'Al realizar Invocar lo Etéreo debe tomarse en cuenta la Defensa Pasiva del enemigo.\n'
           'Invocar lo Etéreo puede utilizarse para detener un ataque que vaya dirigido a un aliado que se encuentre a 6 metros o menos del mago, '
           'utilizando 8 de EM y 4 de Dificultad. En este caso el mago deberá realizar si o si el chequeo de Reacción Enfrentada con el enemigo y '
           'lanzar Invocar lo Etéreo como una Acción de Interrupción, perdiendo su próxima acción de combate.\n'
           'Invocar lo Etéreo no puede ser realizado contra ataques hechos con armas naturales (puños, patadas, garras, dientes, etc).'},
 {'nombre': 'Invocar lo Elocuente',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '5',
  'texto': 'El mago obtiene un modificador positivo de Apariencia/2 a tiradas sociales (Elocuencia, Etiqueta, Comercio y Teatro) durante una '
           'escena.'},
 {'nombre': 'Levitar Arma',
  'nivel': 3,
  'em': '6',
  'dificultad': '*',
  'disimulo': '1',
  'dificultad_texto': 'Fuerza Necesaria del arma objetivo -2',
  'texto': 'Alcance de 9 metros. El mago levita un arma que este siendo utilizada por un enemigo, quitándola de sus manos. Si el hechizo se realiza '
           'con éxito el objetivo debe realizar un chequeo de Fuerza + Coraje, debiendo igualar o superar los éxitos obtenidos en la tirada de '
           'Magia. Al momento de realizar el hechizo, el mago puede decidir (previo a ver el resultado de la tirada) gastar EM extra como parte del '
           'costo, con un máximo de 5 puntos extra. Por cada punto extra gastado otorga -1 al chequeo del objetivo. Si el objetivo no supera el '
           'chequeo, el arma se escapará de sus manos y caerá al piso (cerca, a menos de un traslado) cuando termine el turno del mago.'},
 {'nombre': 'Proteger al Caído',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '2',
  'texto': 'Debe realizarse en el momento que un objetivo a un máximo de 12 metros recibe daño a una localización que iguala o supera su Valor '
           'Crítico: cancela la tirada en la Tabla de Heridas del objetivo, previo a conocer su resultado. Proteger al Caído se considera una Acción '
           'de Interrupción, por lo que el mago pierde su próxima acción de combate.\n'
           'El mago no puede hacerse objetivo de este hechizo.'},
 {'nombre': 'Luz Protectora',
  'nivel': 3,
  'em': '4',
  'dificultad': '1',
  'disimulo': '1',
  'texto': 'Una mística luz aparece en una de las manos del mago, iluminando brevemente un radio de 12 metros. El personaje y todo aliado en el área '
           'de la luz obtiene +3 Defensa contra Criaturas Fantásticas y Dragones, por una ronda (hasta el inicio del nuevo turno del mago).'},
 {'nombre': 'Silencio',
  'nivel': 3,
  'em': '6',
  'dificultad': '3',
  'disimulo': '3',
  'texto': 'Maldición. Dificultad para Detectar: 6. Dificultad para Anular: 2.\n'
           'Un objetivo a un máximo de 10 metros pierde la capacidad de hablar en voz alta por 5d6 horas. Al intentar hablar quedará afónico, '
           'pudiendo solamente emitir palabras en voz baja. El objetivo obtiene algunos penalizadores menores (a consideración del Director de '
           'Juego) en acciones que requieran utilizar tono de voz elevado, como Grito de Guerra, Música, Voz de Comando, algunos hechizos, etc.\n'
           'Si se realiza durante el combate Silencio tiene una acción de preparación.'},
 {'nombre': 'Aura Draconiana',
  'nivel': 4,
  'em': '5',
  'dificultad': '*',
  'disimulo': '2',
  'dificultad_texto': '2/3',
  'texto': 'Un aura de protección contra fuego rodea al mago durante una ronda (hasta el comienzo de su próximo turno), otorgándole armadura Nivel '
           'III- Resistente 4 contra daño realizado por fuego. Puede realizar este hechizo como una Acción de Interrupción en respuesta a un ataque, '
           'gastando su próxima acción de combate; en este caso la Dificultad será 3, y el efecto del hechizo se termina inmediatamente después del '
           'ataque enemigo.'},
 {'nombre': 'Calmar II',
  'nivel': 4,
  'em': '12',
  'dificultad': '*',
  'disimulo': '2',
  'dificultad_texto': '3 o 5',
  'texto': 'Igual que Calmar I, pero en 2 objetivos que se encuentren a un máximo de 12 metros. La Defensa Pasiva será la del objetivo que posea '
           'mayor valor. Si ya se entabló combate con los objetivos la Dificultad será 5. Si en la tirada de Calmar II se obtienen 2 éxitos el '
           'hechizo afectará a uno solo de los objetivos, a elección del mago.\n'
           'Si el mago posee este hechizo se considera que también puede realizar Calmar I.'},
 {'nombre': 'Cambio Vital',
  'nivel': 4,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'texto': 'El objetivo puede ser el mago o un aliado a un máximo de 6 metros de distancia. Otorga +1 a cualquier Característica (Agilidad, Fuerza, '
           'etc.) por tantas rondas como éxitos se obtuvieron en la tirada de Magia.\n'
           'Si la Característica afectada es Fuerza, los Puntos de Vida y VC del objetivo no cambian. Si la Característica afectada es Sabiduría, el '
           'objetivo no obtiene Puntos de Cultura.\n'
           'Si la Característica afectada es Sabiduría o Inteligencia, el objetivo no obtiene puntos de Esencia Mágica.\n'
           'La Dificultad es el valor de la Característica objetivo previo al cambio, -3. Mientras Cambio Vital esté activo en una persona, esta no '
           'puede ser objetivo del mismo hechizo nuevamente. Si se quiere realizar Cambio Vital en un segundo objetivo mientras el hechizo está '
           'activo en otra persona, la EM aumenta al doble. Si se quiere realizar en un tercer objetivo, al triple, y así sucesivamente.'},
 {'nombre': 'Cartas del Destino',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '1 (no hay ningún efecto mágico visible más que una inocente lectura de cartas...)',
  'texto': 'El mago vislumbra una pizca de su destino o el de una persona de Fe 4 o menor utilizando un mazo de cartas, en un ritual de 10 minutos '
           'de duración. Durante un día, el objetivo puede obtener 2 éxitos automáticos en una única tirada de 3d20 o 15 en un d20 de una tirada de '
           'Reacción, Defensa o Ataque cuerpo a cuerpo. Debe decidir utilizar el efecto de Cartas del Destino previo a conocer el resultado real de '
           'la tirada que quiere afectar. El efecto de Cartas del Destino se perderá si no es utilizado al finalizar el día.\n'
           'Si en la tirada de Magia se obtienen 4 éxitos, el efecto pasa a ser: el objetivo obtiene 3 éxitos automáticos en una única tirada de '
           '3d20 o 18 en un d20 de una tirada de Reacción, Defensa o Ataque. El resto del texto se mantiene igual.\n'
           'Este hechizo puede ser realizado con éxito una única vez por día, y una misma persona (el mago incluido) podrá ser objetivo del mismo '
           'hechizo una vez cada 1d6-3 días (mínimo 1)'},
 {'nombre': 'Encantar Libro II',
  'nivel': 4,
  'em': '12',
  'dificultad': '4',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '8 horas',
  'texto': 'Encantamiento. La Dificultad para Detectar y Anular estará dada según el efecto elegido.\n'
           'El mago encanta su libro de magia con uno de los efectos explicados a continuación. El encantamiento elegido se mantiene activo hasta '
           'que sea anulado o el libro sea destruido. No pueden mantenerse activos dos o más efectos de Encantar Libro II al mismo tiempo; si el '
           'mago desea cambiar de efecto deberá anular el encantamiento y volver a realizarlo con el nuevo efecto elegido. No podrá encantar otro '
           'libro que no sea el propio.\n'
           'Fuga de Esencia. Si una persona diferente al mago toca el libro con su mano perderá toda la EM que posea en ese momento (aunque no sea '
           'practicante de la magia), y deberá realizar un chequeo de Coraje + Fuerza de 3 éxitos; de no superarlo caerá inconsciente 1d6 horas. La '
           'EM perdida se recupera de la forma habitual. Una vez activada Fuga de Esencia, el encantamiento se anula automáticamente. Dificultad '
           'para Detectar: 10. Dificultad para Anular: 2.\n'
           'Desorientar. Toda persona diferente al mago que toque el libro debe superar un chequeo de Coraje de 3 éxitos, con un modificador '
           'negativo de -3. Si no supera el chequeo, olvidará momentáneamente el libro, redirigiendo su atención a otro objeto y a otro asunto; no '
           'intentará agarrar el libro nuevamente en la misma escena, a menos que alguien se lo ordene o recuerde. Dificultad para Detectar: 3. '
           'Dificultad para Anular: 5.\n'
           'Preparación II. Al comienzo de cada día el mago puede elegir un hechizo de su lista. Dicho hechizo disminuye su Dificultad en 2 puntos y '
           'su costo de EM en 3 puntos (mínimo 1). Si el hechizo elegido es de Nivel 3 o menor y no hace objetivo a un enemigo, una vez por día '
           'puede realizarlo automáticamente con 2 éxitos, gastando la EM necesaria. Si el libro ya está encantado con Preparación I, éste se anula '
           'y pasa a tomarse en cuenta Preparación II. Dificultar para Detectar: 2. Dificultad para Anular: 2.\n'
           'Candado II. El libro no puede ser abierto por otra persona que no sea el mago. Dificultad para Detectar: 2. Dificultad para Anular: 10. '
           'Candado II no puede ser utilizado si el libro ya está encantado con Candado I.'},
 {'nombre': 'Exorcizar',
  'nivel': 4,
  'em': 'var',
  'dificultad': '*',
  'disimulo': '0',
  'em_texto': 'Dificultad para Anular de la maldición +4',
  'dificultad_texto': 'depende de la maldición',
  'texto': 'Tiempo de preparación: de media hora a 2 horas. Anula completamente la maldición de una persona. Todas las maldiciones poseen una '
           'Dificultad para Anular; ésta es un modificador negativo que afectará la tirada de Magia al realizar Exorcizar. Si no se reconoció la '
           'maldición antes de intentar anularla (con Detectar) se obtiene +5 a la Dificultad de Exorcizar.'},
 {'nombre': 'Impacto II',
  'nivel': 4,
  'em': '8',
  'dificultad': '*',
  'disimulo': '1',
  'dificultad_texto': 'Fuerza del objetivo – 4',
  'texto': 'El hechizo afecta a un objetivo único que se encuentre a un máximo de 6 metros del mago. El objetivo es empujado 3 a 6 metros en '
           'dirección contraria al mago y recibe 1d6+1 daño Contundente al cuerpo por cada éxito obtenido en la tirada de Magia. Este daño no se '
           'considera mágico, por lo que se tomará en cuenta la armadura del objetivo y se deberá chequear en la Tabla de Heridas si dicho daño '
           'llega al VC del cuerpo. Si en la tirada de Impacto II se obtienen 3 o más éxitos el objetivo pierde una acción de su próximo turno. El '
           'daño de Impacto II no puede ser dirigido a la cabeza ni miembros del enemigo.\n'
           'Si el objetivo es un animal o una Criatura Fantástica pequeña, se considerará que posee entre 4 a 8 de Fuerza, a discreción del Director '
           'de Juego. Impacto II no afecta objetivos de más de 200kg (algunos animales, muchas Criaturas Fantásticas y todos los Dragones).'},
 {'nombre': 'Inspirar',
  'nivel': 4,
  'em': '6',
  'dificultad': '2',
  'disimulo': '5',
  'texto': 'El objetivo puede ser el propio mago o un aliado al que esté tocando al momento de realizar el hechizo. En la próxima tirada de '
           'Habilidad, chequeo de Característica o chequeo de Reacción que realice el objetivo, uno de los éxitos obtenidos pasa a ser un 1 (o sea, '
           '2 éxitos en vez de 1). No puede utilizarse para tiradas de Ataque, Defensa, Magia ni Rezo. Una misma persona puede ser objetivo de '
           'Inspirar una sola vez al día.'},
 {'nombre': 'Protección II',
  'nivel': 4,
  'em': 'var',
  'dificultad': '*',
  'disimulo': '2',
  'em_texto': 'Nivel del hechizo objetivo +2',
  'texto': 'Anula completamente un hechizo que vaya dirigido a un aliado. El mago debe ganar un chequeo de Reacción enfrentada con el mago enemigo, '
           'y luego realizar Protección II; perderá una acción de su próximo turno, independientemente de la tirada de Magia. Por ser una Acción de '
           'Interrupción, Protección II puede ser utilizada como máximo dos veces antes del nuevo turno del mago, y en ese caso no tendrá acciones '
           'actuar en su turno.\n'
           'La Dificultad de Protección II es 1 + la Dificultad del hechizo del que se quiere proteger. La distancia máxima entre el mago y el '
           'objetivo a defender es 9 metros.\n'
           'El personaje puede decidir utilizar Protección II luego de conocer el resultado de la tirada de Magia del enemigo, pero antes saber el '
           'efecto final del hechizo.\n'
           'Si el mago posee este hechizo se considera que también puede realizar Protección I.'},
 {'nombre': 'Psicometría',
  'nivel': 4,
  'em': '5',
  'dificultad': '3',
  'disimulo': '4',
  'texto': 'Al tocar un objeto el mago percibirá y recreará emociones y sentimientos fuertes vividos por las personas que portaron ese objeto en el '
           'pasado. Incluso puede recrear una situación entera, con 3 o más éxitos de la tirada de Magia.'},
 {'nombre': 'Reanimar',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '1',
  'texto': 'Requiere una acción de preparación, y el mago debe estar tocando al objetivo. Recupera todos los Puntos de Sangrado del objetivo, '
           'quedando éste en tantos Puntos de Vida como nivel de Magia Blanca del mago. Reanimar no tiene efecto si el objetivo ya no tiene ningún '
           'Punto de Sangrado para perder (no reanima a un objetivo muerto).'},
 {'nombre': 'Resistencia Heroica',
  'nivel': 4,
  'em': '8',
  'dificultad': '*',
  'disimulo': '3',
  'texto': 'Afecta al mago y a cualquier número de aliados de Fe 4 o menor en un radio de 12 metros. La Dificultad del hechizo es el número de '
           'objetivos +1. Durante tantas rondas como éxitos se obtuvieron en la tirada de Magia, los objetivos aumentan su VC2 y lo igualan a su '
           'VC1, en cada localización. Cada objetivo podrá utilizar una acción de su turno para curarse 1d6 Puntos de Vida; podrá realizar esto en '
           'cada turno mientras el hechizo se mantenga activo, una única vez por turno. Si mi personaje posee VC1: 12 y VC2: 6 a la cabeza, pasará a '
           'tener VC1:12 y VC2: 12 en dicha localización, mientras Resistencia Heroica esté activo.'},
 {'nombre': 'Agotar',
  'nivel': 5,
  'em': '8',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': 'Coraje del objetivo – 4 (mínimo 0)',
  'texto': 'Un objetivo humano a 9 metros o menos pierde una acción de cada uno de sus turnos por tantas rondas como éxitos se obtuvieron al '
           'realizar Agotar, incluyendo 1 éxito. En cada uno de sus turnos puede recuperar la acción perdida recibiendo 8 puntos de daño; este daño '
           'no se considera mágico, por lo que la armadura contra ese tipo de daño no se tomará en cuenta.'},
 {'nombre': 'Curar III',
  'nivel': 5,
  'em': 'var',
  'dificultad': '4',
  'disimulo': '0',
  'texto': 'Cura al personaje y a todo aliado en un radio de 6 metros tantos Puntos de Vida como puntos de EM utilice el mago al realizar el '
           'hechizo, hasta un máximo de 20. Si este valor es 15 o más elimina modificadores negativos transitorios de Fuerza, Agilidad y Coraje '
           'durante esa escena.'},
 {'nombre': 'Encantar Libro III - Fuga Segura',
  'nivel': 5,
  'em': '16',
  'dificultad': '5',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '8 horas',
  'texto': 'Encantamiento. Dificultad para Detectar: 6. Dificultad para Anular: 8.\n'
           'Si una persona diferente al mago intenta abrir el libro, este último desaparecerá instantáneamente y reaparecerá en otro lugar al azar, '
           'dentro del continente o isla donde se encuentren. Si el mago dueño del libro está vivo, hay un 50% de posibilidad que el libro aparezca '
           'en un radio de 50km de él/ella, y sabrá aproximadamente donde encontrarlo. El efecto de Encantar Libro III se activará '
           'independientemente de otros hechizos de protección que tenga el libro en ese momento. Una vez activado el efecto de Encantar Libro III, '
           'el encantamiento se anulará.'},
 {'nombre': 'Redirigir',
  'nivel': 5,
  'em': '8',
  'dificultad': '*',
  'disimulo': '1',
  'texto': 'Redirigir debe realizarse en el momento que el personaje es objetivo directo de un hechizo, con el correspondiente chequeo de Reacción '
           'Enfrentada contra el mago enemigo. Si el personaje gana ese chequeo podrá realizar Redirigir como una Acción de Interrupción (pierde su '
           'próxima acción de combate). Si Redirigir es realizado con éxito, el hechizo del enemigo no afecta a su objetivo original y es redirigido '
           'hacia el mago que lo ejecutó, causando el mismo efecto que hubiese hecho en el objetivo primario.\n'
           'La Dificultad de Redirigir es la misma que la del hechizo objetivo +1.'},
 {'nombre': 'Regeneración',
  'nivel': 5,
  'em': 'var',
  'dificultad': '*',
  'disimulo': '0',
  'texto': 'Regenera cualquier parte del cuerpo de un objetivo humano, desde piel y músculos hasta miembros completos. El objetivo del hechizo debe '
           'estar vivo; no afecta heridas incompatibles con la vida. La EM necesaria para realizar el hechizo será el doble de su Dificultad (ver '
           'más abajo).\n'
           'El hechizo se completa en 1d6 horas y el objetivo debe superar un chequeo de Coraje de 2 éxitos para soportar el dolor.\n'
           '• Cicatrices: Dificultad 2 a 4\n'
           '• Músculo y tendones: Dificultad 3 a 6\n'
           '• Mano / Pie: Dificultad 7\n'
           '• Miembro Completo: Dificultad 10 Si el objetivo del hechizo es regenerar un miembro o parte de él (por ejemplo, una mano), el resultado '
           'final dependerá de los éxitos obtenidos en la tirada de Magia. Con 3 éxitos el miembro es plenamente funcional y el objetivo no obtiene '
           'penalizadores al utilizarlo, pero gran parte de la piel de la zona no será normal; una inspección detallada dejará en evidencia que la '
           'magia ha dejado su marca en esa persona. Con 4 o más éxitos será casi imposible notar que el miembro fue regenerado de forma mágica. Si '
           'el resultado de Regenerar son 2 éxitos, el objetivo obtiene -1 permanente a toda acción o chequeo de Característica que involucre dicho '
           'miembro, y no será difícil darse cuenta que esa parte del cuerpo fue afectada por la magia. Regeneración no puede aplicarse para remover '
           'Defectos elegidos durante la creación de personaje ni heridas de más de 1 año de antigüedad.'},
 {'nombre': 'Relámpago',
  'nivel': 5,
  'em': '10',
  'dificultad': '4',
  'disimulo': '0',
  'texto': 'Requiere una acción de preparación. Un relámpago cae del cielo impactando sobre un objetivo. Alcance de 50 metros y radio de acción de 3 '
           'metros. Realiza 5d6+15 puntos de daño mágico al objetivo y a todo el que se encuentre en el área de acción del hechizo. Realiza +1d6 '
           'daño adicional a los objetivos con armadura metálica en la mayoría de su cuerpo. Si el daño realizado es 30 o más el objetivo directo '
           'del hechizo pierde una acción de su próximo turno. Si Relámpago se realiza durante una tormenta eléctrica el costo de EM será 6 y la '
           'Dificultad 3. Relámpago no puede realizarse en ambientes cerrados o bajo tierra, donde será muy difícil que el relámpago alcance al '
           'objetivo.\n'
           'Se debe tomar en cuenta la Defensa Pasiva del objetivo directo del hechizo, no del resto de las personas en su radio de acción.'},
 {'nombre': 'Telepatía',
  'nivel': 5,
  'em': '14',
  'dificultad': '*',
  'disimulo': '5',
  'dificultad_texto': 'Coraje del objetivo -2',
  'texto': 'El mago es capaz de leer los pensamientos de un objetivo humano a una distancia máxima de 6 metros. El efecto de Telepatía dependerá de '
           'los éxitos obtenidos en la tirada de Magia:\n'
           '• 4 o más éxitos: el mago sabrá lo que está pensando el objetivo en ese mismo momento, y podrá obtener alguna información extra, a '
           'discreción del Director de Juego (recuerdos, secretos, etc.).\n'
           '• 3 éxitos: el mago sabrá lo que está pensando el objetivo en ese momento, durante un corto período de tiempo.\n'
           '• 2 éxitos: el mago obtendrá palabras y conceptos sueltos sobre lo que está pensando el objetivo, sin poder descifrar una idea '
           'completa.\n'
           '• 1 éxito: no consigue ninguna información, y la Dificultad de Telepatía aumentará en +3 la próxima vez que quiera afectar al mismo '
           'objetivo.\n'
           '• Ningún éxito: no consigue ninguna información, y el objetivo sabrá que algo ha intentado afectar su mente. La Dificultad de Telepatía '
           'aumentará en +6 la próxima vez que el mago quiera afectar al mismo objetivo.'}]

HECHIZOS_NEGRA = [{'nombre': 'Controlar Fuego',
  'nivel': 1,
  'em': '3',
  'dificultad': '-',
  'disimulo': '3',
  'texto': 'Controla durante unos segundos una llama ya creada, desde una distancia máxima de 6 metros. La llama tiene que moverse siempre sobre una '
           'superficie combustible, y será imposible crear un rayo de fuego o similar utilizando este hechizo. Puede apagar completamente una '
           'llamarada pequeña, como una antorcha o similar.'},
 {'nombre': 'Energía Vital',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '3',
  'texto': 'El mago debe estar tocando un animal relativamente pequeño, como una rata o pájaro chico, y realizar un corto ritual de segundos de '
           'duración. Debe elegir uno de los siguientes efectos: si el animal está enfermo o al borde de la muerte, el mago puede quitarse 1d6 '
           'Puntos de Vida para estabilizarlo. Si el animal está sano, el mago puede curarse 1d6 Puntos de Vida, y el animal quedará muy débil e '
           'incapacitado, con 50% de posibilidad de fallecer ese día; no podrá ser estabilizado con este mismo hechizo. Energía Vital no puede ser '
           'realizada en combate. Si el personaje utiliza Energía Vital más de una vez por día para curarse, obtiene el siguiente efecto: la próxima '
           'vez que deba utilizar RE, deberá gastar +1RE adicional.'},
 {'nombre': 'Jinx',
  'nivel': 1,
  'em': '4',
  'dificultad': '-',
  'disimulo': '4',
  'texto': 'El mago señala a una persona en un radio de 20 metros. La próxima vez que el objetivo obtenga un Crítico en una tirada de Ataque o '
           'Defensa cuerpo a cuerpo, o un 1 en cualquier dado de una tirada de 3d20 de Habilidad, chequeo de Característica, Reacción o un Ataque a '
           'distancia, deberá repetir dicha tirada y quedarse con el segundo resultado. Si esto resultó en una tirada de 3d20, deberá repetir solo '
           'el dado que resultó en 1; si en una tirada obtiene varios 1s, deberá repetir un único dado. La duración de Jinx es de 1 hora o hasta que '
           'el objetivo tenga que repetir la tirada del dado; luego de esto el efecto se termina. No afecta animales, Criaturas Fantásticas ni '
           'Dragones.'},
 {'nombre': 'Luz',
  'nivel': 1,
  'em': '2/5min',
  'dificultad': '-',
  'disimulo': '1',
  'texto': 'Ilumina un radio de 6 metros alrededor de la mano del mago, o éste puede tocar una superficie sólida y dejar la fuente de luz en dicho '
           'lugar, con el mismo costo de EM. No puede mantener encendido más de un punto de luz a la vez.'},
 {'nombre': 'Oído Traductor',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '5',
  'texto': 'El mago entenderá a cualquier persona que esté hablando (sin importar el idioma) durante una escena. El hechizo no permite hablar un '
           'idioma que el personaje no posea.'},
 {'nombre': 'Rostro Putrefacto',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '0',
  'texto': 'Utilizando el poder de la ilusión, el rostro del personaje se transforma en una repugnante calavera durante una escena. Los enemigos que '
           'se encuentren cerca y puedan verlo deben realizar un chequeo de Coraje de 2 éxitos. Todo enemigo que no supere dicho chequeo obtiene -3 '
           'a Ataques cuerpo a cuerpo dirigidos al mago por el resto de la escena. Una persona que supera el chequeo no deberá repetirlo en esa '
           'misma escena. La Defensa Pasiva de los enemigos no se tomará en cuenta al realizar Rostro Putrefacto. Los afectados pueden gastar '
           'acciones de su turno para repetir el chequeo de Coraje.'},
 {'nombre': 'Sonoridad', 'nivel': 1, 'em': '3', 'dificultad': '-', 'disimulo': '0', 'texto': 'Triplica el volumen de voz del mago por una escena.'},
 {'nombre': 'Aumentar Daño',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'Un arma cuerpo a cuerpo que el mago esté utilizando realiza +1 de daño, por tantas rondas como éxitos obtuvo en la tirada de Magia. Este '
           'daño no se considera mágico, por lo que se suma al total del daño realizado por el arma. La Defensa Pasiva de los enemigos no modifica '
           'la Dificultad de Aumentar Daño.'},
 {'nombre': 'Círculo Flamígero',
  'nivel': 2,
  'em': '6',
  'dificultad': '2',
  'disimulo': '0',
  'texto': 'El mago invoca un círculo de fuego a su alrededor, de 2 metros de altura y 3 metros de radio. Cualquier enemigo o aliado que se '
           'encuentre en la línea donde aparecerá el fuego o la atraviese recibe 2d6+5 (2) daño de fuego. El daño de Círculo Flamígero se considera '
           'de fuego y mágico, por lo que se tomará en cuenta la mayor armadura contra cualquiera de esos daños (la protección contra fuego y daño '
           'mágico no se suman, se tomará en cuenta la mayor de ambas). El círculo se mantendrá prendido tantas rondas como éxitos se obtuvieron al '
           'realizar Círculo Flamígero. La Defensa Pasiva de los enemigos no afecta la Dificultad del hechizo.'},
 {'nombre': 'Detectar',
  'nivel': 2,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': 'depende de la maldición',
  'texto': 'Detecta una maldición o encantamiento de un objeto o persona que se encuentre a un máximo de 3 metros de distancia. Todas las '
           'maldiciones y algunos encantamientos poseen una Dificultad para Detectar; ésta es un modificador negativo que se resta al objetivo de la '
           'tirada de Magia al realizar Detectar. Algunos encantamientos no poseen esta dificultad; se considera que son visibles sin necesidad de '
           'ser detectados, aunque puede utilizarse este hechizo o la habilidad Teoría de la Magia para conocer las características exactas del '
           'encantamiento. Un personaje quiere investigar si una daga de apariencia muy sospechosa está maldita: el objetivo de su tirada de Magia '
           'es 15, y obtiene en los dados 3, 12 y 18… ¿2 éxitos? Tu como Director de Juego sabes que esa hermosa pero traicionera daga está '
           'encantada con Maldición del Ladrón, maldición de Magia Negra cuya Dificultad para ser detectada es 6…por lo tanto, el objetivo de la '
           'tirada del personaje es 9 (aunque él no lo sepa con exactitud), y su tirada resulta en 1 solo éxito…'},
 {'nombre': 'Encantar Libro I',
  'nivel': 2,
  'em': '8',
  'dificultad': '2',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '8 horas',
  'texto': 'Encantamiento. La Dificultad para Detectar y Anular estará dada según el efecto elegido. El mago encanta su libro de magia con uno de '
           'los efectos explicados a continuación. El encantamiento elegido se mantiene activo hasta que sea anulado o el libro sea destruido. No '
           'pueden mantenerse activos dos o más efectos de Encantar Libro I al mismo tiempo; si el mago desea cambiar de efecto deberá anular el '
           'encantamiento y volver a realizarlo con el nuevo efecto elegido. No podrá encantar otro libro que no sea el propio.\n'
           'Sed de Poder. El libro estará muy dispuesto a aprender nuevos hechizos y conocimiento. El personaje obtiene +1 a Leer y Escribir para '
           'aprender nuevos hechizos, y el tiempo necesario para hacerlo disminuye 1 día (mínimo 1). Dificultad para Detectar: 2. Dificultad para '
           'Anular: 1 Cadenas del Terror. Toda persona diferente al mago que intente abrir el libro debe realizar un chequeo de Coraje de 3 éxitos. '
           'Si no lo supera no podrá abrir el libro, y obtendrá -1 a todo chequeo de Coraje que realice por el resto del día. Dificultad para '
           'Detectar: 1. Dificultad para Anular: 7. Preparación. Al comienzo de cada día el mago puede elegir un hechizo de su lista. Dicho hechizo '
           'disminuye su Dificultad en 1 punto durante ese día. Dificultad para Detectar: 4. Dificultad para Anular: 1.\n'
           'Vínculo de Sangre. Al comienzo de cada día el mago puede alimentar al libro con su sangre, quitándose hasta 4 Puntos de Vida. El '
           'personaje obtiene tantos puntos de EM extra como Puntos de Vida dio al libro, superando su máximo. Esta EM se pierde al final del día si '
           'no es utilizada, y no se recupera luego de gastada. Dificultad para Detectar:\n'
           '1. Dificultad para Anular: 1.'},
 {'nombre': 'Gran Oído',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '5',
  'texto': 'El mago obtiene +3 a chequeos de Percepción en los que el oído sea el principal sentido involucrado, durante una escena.'},
 {'nombre': 'Grito Espeluznante',
  'nivel': 2,
  'em': '5',
  'dificultad': '1',
  'disimulo': '0',
  'texto': 'Todo enemigo humano en un radio de 10 metros debe realizar un chequeo de Coraje:\n'
           '• 3 o más éxitos: sin efecto\n'
           '• 2 éxitos: -1 al próximo chequeo de Coraje en esa escena\n'
           '• 1 éxito: -2 al próximo chequeo de Coraje en esa escena, y obtiene -3 a la próxima tirada de Defensa que realice antes del inicio de su '
           'próximo turno\n'
           '• Ningún éxito: -2 a todo chequeo de Coraje en esa escena, obtiene -3 a la próxima tirada de Defensa que realice antes del inicio de su '
           'próximo turno, y pierde una acción de su próximo turno La Defensa Pasiva de los objetivos no afecta la Dificultad del hechizo. Grito '
           'Espeluznante no puede realizarse nuevamente mientras cualquier enemigo aún esté afectado por él. Los objetivos afectados pueden utilizar '
           'las acciones de su turno para repetir el chequeo de Coraje, quedándose con el último resultado. Si una persona supera el efecto del '
           'hechizo con 3 éxitos no podrá ser afectado por él nuevamente durante ese día.'},
 {'nombre': 'Invocar Llamas',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '1',
  'texto': 'El mago invoca llamas en un área máxima de un metro cuadrado y a una distancia máxima de 6 metros de él. Si el fuego no es alimentado o '
           'la superficie no es combustible, la llama se apagará en tantas rondas como éxitos obtuvo en la tirada de Magia. Si alguien pasa por el '
           'área encendida o se encuentra en ella al momento de encenderse las llamas, recibe 1d6+3 (1) daño de fuego. Si Invocar Llamas se realiza '
           'en un punto donde se encuentra un enemigo, debe tomarse en cuenta su Defensa Pasiva.'},
 {'nombre': 'Mano Ardiente',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '1',
  'texto': 'Una de las manos del mago es rodeada por un fuego mágico hasta el inicio de su próximo turno: realiza 2d6+1 (1) daño de fuego a todo '
           'enemigo que agarre o toque con la palma de su mano mientras el hechizo esté activo. El daño realizado por Mano Ardiente se considera '
           'tanto mágico como de fuego, por lo que se tomará en cuenta la mayor armadura contra cualquiera de esos daños (la protección contra fuego '
           'y daño mágico no se suman, se tomará en cuenta la mayor de ambas). La Defensa Pasiva de los enemigos no afecta la Dificultad del '
           'hechizo.'},
 {'nombre': 'Ojo de Halcón',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '5',
  'texto': 'El mago obtiene +3 a chequeos de Percepción en los que la vista sea el principal sentido involucrado, durante una escena.'},
 {'nombre': 'Rayo Ígneo',
  'nivel': 2,
  'em': '6',
  'dificultad': '1',
  'disimulo': '0',
  'texto': 'Una llamarada se desprende de una de las manos del mago impactando en un objetivo único a un máximo de 9 metros de distancia. Realiza '
           '1d6 daño de fuego por cada éxito de la tirada de Magia (mínimo 2 éxitos), hasta un máximo de 4d6. El daño realizado por Rayo Ígneo se '
           'considera tanto mágico como de fuego, por lo que se tomará en cuenta la mayor armadura contra cualquiera de esos daños (la protección '
           'contra fuego y daño mágico no se suman, se tomará en cuenta la mayor de ambas).'},
 {'nombre': 'Runas de Protección',
  'nivel': 2,
  'em': '2/nivel',
  'dificultad': '*',
  'disimulo': '1 al momento de realizar el hechizo; luego depende de la ropa y armadura con las que se cubran las runas',
  'dificultad_texto': 'Nivel 1: 2, Nivel 2: 3, Nivel 3: 4, Nivel 4: 6, Nivel 5: 9, Nivel 6: 11',
  'preparacion': '5 minutos/nivel',
  'texto': 'El objetivo podrá ser solo el mago. Debe elegir un tipo de magia (Blanca, Negra o Arcana) y el nivel de hechizos del que se quiere '
           'proteger. Las runas consisten en símbolos de protección grabados a fuego y sangre en el cuerpo del mago, cuyo varía según su nivel. La '
           'preparación de las runas también requiere de la sangre del mago, perdiendo 2 Puntos de Vida por Nivel al que preparará el hechizo. El '
           'mago obtiene Defensa Pasiva contra hechizos del nivel de las runas y menores, del tipo de magia elegida. El valor de esta Defensa Pasiva '
           'depende de los éxitos obtenidos en la tirada de Magia al realizar las runas:\n'
           '• 2 éxitos: 1 DP\n'
           '• 3 éxitos: 2 DP\n'
           '• 4 o más éxitos: 3 DP El mago obtiene armadura Nivel I contra daño mágico causado por hechizos del nivel de las runas y menores, del '
           'tipo de magia que eligió.\n'
           'La duración de las runas es de un día.'},
 {'nombre': 'Visiones',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'Una persona a un máximo de 20 metros de distancia es objetivo de una ilusión visual de poca duración, máximo 3 segundos. La ilusión '
           'puede tener un componente auditivo si se utilizan 2 puntos extra de EM.\n'
           'Si se realiza en combate, el objetivo debe realizar un chequeo de Percepción + Inteligencia, superando los éxitos de la tirada de Magia '
           'del mago. Si no lo supera, perderá una acción de su próximo turno, distraído por la ilusión. Si no obtiene ningún éxito en el chequeo, '
           'perderá las dos acciones de su turno.\n'
           'La Dificultad de Visiones aumenta en 3 puntos por cada vez que se realizó con éxito en un mismo objetivo, en la misma escena.'},
 {'nombre': 'Arma Flamígera',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '1',
  'texto': 'La hoja de un arma cuerpo a cuerpo es rodeada por un intenso fuego azulado: obtiene 1 Dado de Fuego por cada éxito de la tirada de '
           'Magia. Durante esa escena, cuando esa arma realice daño a un enemigo, podrá gastar 1 Dado de Fuego para realizar 1d6 daño de fuego. Este '
           'daño se adjudica luego del realizado por el arma, por lo que no cuenta para el Valor Crítico del enemigo. El daño no se considera '
           'mágico.\n'
           'Arma Flamígera no puede ser realizado nuevamente mientras el arma posea algún Dado de Fuego. El efecto del hechizo podrá ser utilizado '
           'solo por el mago que lo realizó.'},
 {'nombre': 'Bola de Fuerza Vital',
  'nivel': 3,
  'em': '7',
  'dificultad': '2',
  'disimulo': '0',
  'texto': 'Requiere una acción de preparación, y debe hacer objetivo un enemigo a un máximo de 12 metros de distancia. Realiza tantos puntos de '
           'daño mágico como Puntos de Vida quiera quitarse el mago (hasta 30), al objetivo y a todo el que se encuentre en un radio de 3 metros de '
           'él. Si el daño realizado al objetivo principal es 20 o más (previo a contar armadura contra daño mágico), perderá una acción de su '
           'próximo turno. Este último efecto no afecta a Dragones ni Criaturas Fantásticas de más de 200kg, como Trolls o similar.\n'
           'El mago debe decidir el costo de Puntos de Vida antes conocer el resultado de la tirada de Magia. Solo se tomará en cuenta la Defensa '
           'Pasiva del objetivo directo del hechizo.\n'
           'Si la tirada de Magia no es satisfactoria, el mago no perderá los Puntos de Vida del costo, excepto que no obtenga ningún éxito; en este '
           'caso perderá la mitad de los Puntos de Vida que iba a utilizar.'},
 {'nombre': 'Burlar a la Bestia',
  'nivel': 3,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'El mago es capaz de comunicarse mentalmente con una criatura, para distraerla y burlarse de ella durante un corto período de tiempo. '
           'Afecta a una Criatura Fantástica que el mago pueda ver y que se encuentre a un máximo de 12 metros. La criatura objetivo obtiene -3 todo '
           'Ataque que realice durante una ronda (hasta el inicio del próximo turno del mago). La Dificultad del hechizo aumenta en 2 puntos por '
           'cada vez que se realizó con éxito a la misma criatura, en la misma escena. No afecta Dragones ni criaturas controladas por otro mago.'},
 {'nombre': 'Controlar Llamarada',
  'nivel': 3,
  'em': '4',
  'dificultad': '2',
  'disimulo': '1',
  'texto': 'Controlar Llamarada se realiza como respuesta a un ataque de fuego dirigido hacia el personaje. El mago debe ganar una tirada de '
           'Reacción Enfrentada contra el enemigo y luego realizar el hechizo, sin gastar acciones del turno. En lugar de esto puede realizar '
           'Controlar Llamarada como una Acción de Interrupción: pierde su próxima acción de combate y se considera que gana automáticamente el '
           'chequeo de Reacción Enfrentada.\n'
           'El mago controla parcialmente el fuego dirigido hacia él, obteniendo protección Nivel III contra ese ataque. Si en su próximo turno '
           'luego de realizar este hechizo utiliza Rayo Ígneo, la EM del mismo disminuye a 4 y la Dificultad a 0.\n'
           'Controlar Llamarada no puede realizarse si el área del ataque de fuego es demasiado grande o es una fuente mantenida de fuego, como un '
           'incendio o el ataque Inferno de un Dragón de Fuego.'},
 {'nombre': 'Corromper Carne',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'El mago se autoinflige una herida en una localización de su elección (cabeza, brazo, cuerpo o pierna) y hace objetivo a un enemigo que '
           'pueda ver, a un máximo de 12 metros (humano, animal o Criatura Fantástica; no afecta Dragones). El mago y el objetivo disminuyen en 1, 2 '
           'o 3 puntos (a elección del mago) su Valor Crítico 1 en dicha localización, durante una ronda. No pueden sumarse efectos de Corromper '
           'Carne sobre el mismo objetivo.'},
 {'nombre': 'Corromper Fe',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'El mago hace objetivo a una persona a un máximo de 12 metros de distancia, gritando blasfemias e insultos a su Fe. El objetivo debe '
           'realizar un chequeo de Coraje + Sabiduría:\n'
           '• 4 o más éxitos: sin efecto\n'
           '• 3 éxitos: disminuye 1 punto la Defensa Pasiva del objetivo, durante una ronda.\n'
           '• 2 éxitos o menos: disminuye 1 punto la Defensa Pasiva y 1 Nivel la armadura contra daño mágico del objetivo, durante una ronda.\n'
           'Una misma persona podrá ser objetivo de Corromper Fe una única vez por escena.'},
 {'nombre': 'Corromper al Guerrero',
  'nivel': 3,
  'em': '5',
  'dificultad': '1',
  'disimulo': '3',
  'texto': 'El mago señala a un objetivo único a una distancia máxima de 12 metros. Durante la próxima ronda (hasta el inicio del nuevo turno del '
           'mago) siempre que el objetivo obtenga más de 10 en un d20 de Ataque cuerpo a cuerpo o 2 o más éxitos en una tirada de Ataque a '
           'distancia, deberá repetir dicha tirada y quedarse con el peor resultado; no deberá repetir esta segunda tirada, sin importar su '
           'resultado. Afecta a humanos y animales; puede afectar a Criaturas Fantásticas y Dragones con 4 éxitos en la tirada de Magia.'},
 {'nombre': 'Debilitar',
  'nivel': 3,
  'em': '7',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El mago hace objetivo a un humano que se encuentre a un máximo de 12 metros de distancia. El objetivo debe realizar un chequeo de Fuerza '
           'de 3 éxitos. Si no lo supera, obtiene -1 Ataque, -1 Defensa y -2 a chequeos de Fuerza por tantas rondas como éxitos se obtuvieron en la '
           'tirada de Magia.'},
 {'nombre': 'Dominar Proyectil',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '1',
  'texto': 'Dominar Proyectil se realiza como respuesta a un ataque a distancia con arco, ballesta o un arma arrojadiza hecho hacia el mago; éste '
           'debe ganar una tirada de Reacción Enfrentada contra el enemigo y luego realizar el hechizo, sin gastar acciones de su turno.\n'
           'El mago desvía el proyectil dirigido a él, haciendo que el enemigo falle el ataque. El jugador puede utilizar Dominar Proyectil luego de '
           'conocer el resultado de la tirada de Ataque del enemigo, pero antes de la tirada de daño.\n'
           'Si en la tirada de Magia obtiene 3 o más éxitos, el mago puede redirigir el proyectil hasta un enemigo que se encuentre a un máximo de 9 '
           'metros de distancia. El daño realizado por este ataque será el del arma del enemigo, sin contar bonificadores por maestrías, '
           'especializaciones, bendiciones, etc. La Defensa Pasiva del enemigo no afecta la Dificultad de Dominar Proyectil.\n'
           'No puede hacer objetivo a proyectiles pesados, como una lanza, hacha o flecha de balista.'},
 {'nombre': 'Envenenar Mente',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El mago invade la mente de su objetivo, confundiéndolo y mostrándole imágenes de caos y pesadillas: afecta a un objetivo humano que el '
           'mago pueda ver, a un máximo de 12 metros de distancia. El objetivo debe superar un chequeo de Inteligencia de 3 éxitos. De no hacerlo, '
           'deberá tirar 1d6 para conocer el resultado del hechizo: 1-2: Obtiene -6 a la próxima Defensa cuerpo a cuerpo que realice 3-4: Imágenes '
           'insoportables de pesadillas y terror le provocan 2d6 daño mágico, y pierde 1 acción de su próximo turno. 5: No podrá utilizar Acciones '
           'de Interrupción hasta el final de su próximo turno, y pierde 1 acción de su próximo turno. 6: Debe realizar inmediatamente un ataque '
           'contra su aliado más cercano, con el arma que tenga en sus manos en ese momento, sin utilizar ninguna maestría.\n'
           'Envenenar Mente puede ser realizado con éxito una única vez por objetivo en una misma escena.'},
 {'nombre': 'Invocar Diablillos',
  'nivel': 3,
  'em': '8',
  'dificultad': '3',
  'disimulo': '0',
  'texto': 'Varios Diablillos de Semisombra se materializarán alrededor del mago, de muy mal humor y con ganas de pelear (encontrarás las '
           'características de los diablillos en el capítulo sobre Criaturas Fantásticas). Aparecerán tantos diablillos como éxitos obtenga en la '
           'tirada de Magia, mínimo 2. Éstos no son controlados por el personaje, sino que pelearán por sí solos, y es muy probable que terminen '
           'atacando al mago o alguno de sus aliados si no encuentran a otro enemigo en la cercanía. Los diablillos se desvanecerán en una nube de '
           'humo y cenizas al finalizar la escena (si no son eliminados previamente). Invocar Diablillos no puede ser realizado nuevamente mientras '
           'haya al menos un diablillo vivo.'},
 {'nombre': 'Lengua Bífida',
  'nivel': 3,
  'em': '5',
  'dificultad': '1',
  'disimulo': '5',
  'texto': 'El mago obtiene un modificador positivo de Apariencia/2 a tiradas de Elocuencia para mentir durante una escena. Los 20 obtenidos en '
           'dichas tiradas no restan éxitos (siguen contando como no- éxitos).'},
 {'nombre': 'Levantar Muerto',
  'nivel': 3,
  'em': '7',
  'dificultad': '2',
  'disimulo': '0',
  'texto': 'Levantar Muerto hace objetivo a un cadáver de humano o animal que se encuentre a un máximo de 6 metros del mago (no afecta Criaturas '
           'Fantásticas ni Dragones). El cadáver se levanta de su lecho y obedecerá las órdenes del mago. Durante el combate, el mago puede utilizar '
           'la misma acción en la que realizó el hechizo para dar una orden a su nuevo aliado. Esta orden será ejecutada hasta finalizada (por '
           'ejemplo, atacar a un enemigo) o hasta que el mago de una orden diferente, lo cual debe ser hecho en su turno, sin gastar acciones. El '
           'muerto-viviente tiene dos acciones, y actuará inmediatamente después del mago.\n'
           'El cadáver se levantará con la ropa o armadura que tenga en ese momento, considerando que la misma puede no ser funcional debido al '
           'estado de putrefacción. Si posee armadura de metal (por ejemplo, Peto de Metal) la Dificultad el hechizo pasa a ser 3 y la EM 8. No se '
           'podrá reanimar a un objetivo con armadura de placas (el hechizo funcionará, pero el cadáver quedará atrapado entre el metal sin poder '
           'levantarse).\n'
           'Si el cadáver reanimado no es destruido, volverá a caer al terminar la escena.\n'
           'Las características del muerto pueden variar ampliamente, pero en el capítulo Animales, Criaturas Fantásticas y Dragones figura un '
           'ejemplo de esta criatura.'},
 {'nombre': 'Maldecir',
  'nivel': 3,
  'em': '8',
  'dificultad': '3',
  'disimulo': '0',
  'texto': 'Maldición. Dificultad para Detectar: -. Dificultad para Anular: 7.\n'
           'El mago hace objetivo a una persona que pueda escucharlo, señalándola y gritando las palabras de la maldición para que todos los '
           'presentes sean testigos. Si se realiza en combate requiere una acción de preparación.\n'
           'La maldición estará dirigida a una Habilidad en particular del objetivo. Una única vez por día, si el objetivo obtiene un 1 en un dado '
           'de una tirada de 3d20 de la Habilidad maldita, deberá repetir dicho dado y quedarse con el segundo resultado. Maldecir no puede hacer '
           'objetivo a habilidades de armas, Magia ni Rezo.\n'
           'Durante la duración de la maldición el mago obtiene -4 a su máximo de EM. Puede anular la maldición en el momento que quiera, '
           'recuperando estos puntos. Un personaje no puede tener más de un objetivo maldito al mismo tiempo.\n'
           'Si hay diez o más personas escuchando al mago al momento de realizar la maldición la Dificultad baja a 1. Un ejemplo de esta maldición '
           'podría ser: “que vuestra lengua se marchite y la voz se envenene cada vez que intente pronunciar palabra, de aquí hasta que muera” '
           '(habilidad objetivo: Elocuencia), o “de esto estoy segura, morirá cada ser que toque y se pudrirá cada herida que trate, de aquí a '
           'muchos años por venir” (habilidad objetivo: Medicina).'},
 {'nombre': 'Maldición del Ladrón',
  'nivel': 3,
  'em': '10',
  'dificultad': '3',
  'disimulo': '0 (mientras está preparando el hechizo)',
  'texto': 'Maldición. Dificultad para Detectar: 6. Dificultad para Anular: 3.\n'
           'El tiempo de preparación de esta maldición es de dos horas, en las cuales el mago debe estar enfocando todos sus pensamientos en el '
           'objeto a maldecir. Finalizado el ritual, dejará caer sobre el objeto una gota de la sangre de un ladrón. El objeto debe ser de un tamaño '
           'razonable, posible de agarrar y cargar con una sola mano (por ejemplo una daga, una piedra preciosa, una pequeña escultura, un amuleto, '
           'etc.)\n'
           'Si una persona diferente al mago agarra el objeto maldito no podrá soltarlo a menos que supere un chequeo de Coraje de 3 éxitos, con un '
           'modificador negativo de -2; sentirá un calambre y dolor sobrehumano en su mano, y los músculos parecerán no responderle. Recibirá 1d6 '
           'puntos de daño mágico por cada chequeo de Coraje que no supere; si llega a 0 Puntos de Vida por este daño no morirá, pero caerá '
           'inconsciente 3d6 horas. El chequeo de Coraje puede intentarse un máximo de tres veces por día, en diferentes escenas. La Defensa Pasiva '
           'no modifica la Dificultad el hechizo. Un mago puede mantener malditos un número máximo de objetos igual a su Sabiduría/2.'},
 {'nombre': 'Tormento del Héroe',
  'nivel': 3,
  'em': '5',
  'dificultad': '1',
  'disimulo': '3',
  'texto': 'El mago señala a una persona a una distancia máxima de 20 metros. La próxima vez que el objetivo quiera utilizar Reserva de Experiencia, '
           'deberá gastar 1 punto de RE extra. No afecta el uso de RE para repetir tiradas en la Tabla de Heridas. Duración de 1 hora o hasta que el '
           'objetivo utilice RE; luego de esto el efecto del hechizo termina. Tormento del Héroe no se considera una maldición, no puede ser '
           'anulado.'},
 {'nombre': 'Sombras Aliadas',
  'nivel': 3,
  'em': '6',
  'dificultad': '1',
  'disimulo': '4',
  'texto': 'El objetivo podrá ser solo el mago. Las sombras del ambiente se alían con el personaje para protegerlo: todo ataque que lo haga objetivo '
           '(cuerpo a cuerpo y a distancia) obtiene -3, por tantas rondas como éxitos obtuvo en la tirada de Magia. Sombras Aliadas no puede '
           'realizarse en ambientes con abundante luz (por ejemplo, al aire libre en pleno día). La Defensa Pasiva de los enemigos no afecta la '
           'Dificultad del hechizo.'},
 {'nombre': 'Ver Muerte',
  'nivel': 3,
  'em': '7',
  'dificultad': '2',
  'disimulo': '4',
  'texto': 'El mago sabrá como murió una persona y revivirá dicho momento con lujo de detalles. El mago debe estar unos minutos concentrado en el '
           'cadáver del objetivo; tiene que estar muy cerca del cuerpo, viendo a sus ojos (u órbitas del cráneo, si es lo único que queda). Luego de '
           'realizar el hechizo debe superar un chequeo de Coraje de 2 éxitos; de no hacerlo obtiene -2 al próximo chequeo de Coraje que realice ese '
           'día.'},
 {'nombre': 'Aura Draconiana',
  'nivel': 4,
  'em': '6',
  'dificultad': '*',
  'disimulo': '2',
  'dificultad_texto': '2/3',
  'texto': 'Un aura de protección contra fuego rodea al mago durante una ronda (hasta el comienzo de su próximo turno), otorgándole armadura Nivel '
           'III- Resistente 4 contra daño realizado por fuego. Puede realizar este hechizo como una Acción de Interrupción en respuesta a un ataque, '
           'gastando su próxima acción de combate; en este caso la Dificultad será 3, y el efecto del hechizo se termina inmediatamente después del '
           'ataque enemigo.'},
 {'nombre': 'Encantar Libro II',
  'nivel': 4,
  'em': '12',
  'dificultad': '4',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '8 horas',
  'texto': 'Encantamiento. La Dificultad para Detectar y Anular estará dada según el efecto elegido. El mago encanta su libro de magia con uno de '
           'los efectos explicados a continuación. El encantamiento elegido se mantiene activo hasta que sea anulado o el libro sea destruido. No '
           'pueden mantenerse activos dos o más efectos de Encantar Libro II al mismo tiempo; si el mago desea cambiar de efecto deberá anular el '
           'encantamiento y volver a realizarlo con el nuevo efecto elegido. No se podrá encantar otro libro que no sea el propio.\n'
           'Fuego Maldito. Si una persona diferente al mago toca el libro con su mano, una enorme llamarada de fuego se desprenderá hacia él, y '
           'deberá superar un Chequeo de Reacción de 3 éxitos. Fuego Maldito realizará 6d6+4 daño de fuego al objetivo, o 3d6+2 si superó el '
           'chequeo. Una vez activado el encantamiento, el libro mantendrá energía mágica lista para herir a cualquiera que lo toque: durante un día '
           '(o hasta que el hechizo se anule), cualquier persona diferente al mago que toque el libro recibirá 2d6 daño de fuego; si no suelta el '
           'libro, el daño continuará. Fuego Maldito se anula automáticamente una vez finalizado el día. Dificultad para Detectar: 6. Dificultad '
           'para Anular: 4.\n'
           'Preparación II. Al comienzo de cada día el mago puede elegir un hechizo de su lista. Dicho hechizo disminuye su Dificultad en 2 puntos y '
           'su costo de EM en 3 puntos (mínimo 1). Si el hechizo elegido es de Nivel 3 o menor y no hace objetivo a un enemigo, una vez por día '
           'puede realizarlo automáticamente con 2 éxitos, gastando la EM necesaria. Si el libro ya está encantado con Preparación I, éste se anula '
           'y pasa a tomarse en cuenta Preparación II. Dificultar para Detectar: 2. Dificultad para Anular: 2.\n'
           'Candado II. El libro no puede ser abierto por otra persona que no sea el mago. Dificultad para Detectar: 2. Dificultad para Anular: 10.'},
 {'nombre': 'Debilitar al Moribundo',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '2',
  'texto': 'El mago hace objetivo a un enemigo humano a una distancia máxima de 6 metros. Duración: tantas rondas como éxitos se obtuvieron en la '
           'tirada de Magia. Si el objetivo posee la mitad o menos de sus Puntos de Vida totales, obtiene -3 a cualquier tirada de Habilidad, Ataque '
           'y Defensa que realice. Durante su turno, puede gastar una acción para realizar un chequeo de Fuerza + Coraje de 2 éxitos. Si lo supera, '
           'anula los penalizadores durante una ronda.'},
 {'nombre': 'Hoja de Asesino',
  'nivel': 4,
  'em': '18',
  'dificultad': '4',
  'disimulo': '0 (mientras se prepara el hechizo)',
  'texto': 'Maldición. Dificultad para Detectar: 2. Dificultad para Anular: 6.\n'
           'El mago necesita una daga, cuchillo, estilete o kukri que haya matado o herido de gravedad a una persona, una prenda de ropa de alguien '
           'que haya fallecido por muerte violenta y agua de un arroyo o río donde haya muerto una persona ahogada.\n'
           'El ritual dura aproximadamente cuatro horas, durante el cual el mago cubrirá la hoja del arma con la tela, las rociará con el agua, y '
           'pronunciará oscuras palabras llenas de muerte y terror. Una vez terminado, el arma obtiene los siguientes efectos: +2 a tiradas de '
           'Asesinar, +1 a tiradas de Discreción y +1 al daño realizado. Una vez por día, cuando el arma haga daño a un enemigo humano, éste debe '
           'superar un chequeo de Coraje de 3 éxitos. De no hacerlo recibe 3d6 puntos de daño mágico; este daño es realizado luego del hecho por el '
           'arma, y no cuenta para la Tabla de Heridas.\n'
           'El arma se alimenta de sangre y dolor; si no cobra al menos una víctima por día, se comenzará a alimentar de su portador. Este efecto '
           'comienza a contar desde el primer día que el arma sea utilizada en combate por su nuevo dueño. Desde ese momento, por cada día que pase '
           'sin herir de gravedad a alguien, el arma reducirá en 4 los Puntos de Vida totales del personaje. Estos puntos no se recuperan al '
           'descansar, ni con Medicina, Bendiciones o Magia; sí se recuperan cuando el arma hiera de muerte a un enemigo. Si una persona porta esta '
           'arma más de 5 días, comenzará a afectar su personalidad, adquiriendo -3 a todo chequeo de Coraje que tenga como objetivo dejar de '
           'utilizar el arma. Si la persona deja de utilizar el arma varios días o la maldición se anula, recuperará todos los Puntos de Vida '
           'perdidos por la maldición.'},
 {'nombre': 'Lectura de Sangre',
  'nivel': 4,
  'em': '6',
  'dificultad': '4',
  'disimulo': '1 (no hay ningún efecto mágico visible más que la inspección de una mancha de sangre o las tripas de un animal muerto…)',
  'texto': 'El mago vislumbra una pizca de su destino o el de una persona de Fe 4 o menor utilizando las entrañas de un animal sacrificado, o una '
           'mancha de sangre del objetivo, quitándole 3 Puntos de Vida. Durante un día, el objetivo puede obtener 2 éxitos automáticos en una única '
           'tirada de 3d20 o 15 en un d20 de una tirada de Reacción, Defensa o Ataque cuerpo a cuerpo. Debe decidir utilizar el efecto de Lectura de '
           'Sangre previo a conocer el resultado real de la tirada que quiere afectar. El efecto de Lectura de Sangre se perderá si no es utilizado '
           'al finalizar el día.\n'
           'Si en la tirada de Magia se obtienen 4 éxitos, el efecto pasa a ser: el objetivo obtiene 3 éxitos automáticos en una única tirada de '
           '3d20 o 18 en un d20 de una tirada de Reacción, Defensa o Ataque. El resto del texto se mantiene igual.\n'
           'Este hechizo puede ser realizado con éxito una única vez por día, y una misma persona (el mago incluido) podrá ser objetivo del mismo '
           'hechizo una vez cada 1d6-3 días (mínimo 1)'},
 {'nombre': 'Levantar Muerto II',
  'nivel': 4,
  'em': '12',
  'dificultad': '3',
  'disimulo': '0',
  'texto': 'Requiere un acción de preparación. Levanta tantos cadáveres como éxitos se obtengan en la tirada de Magia (mínimo 2), en un radio de 12 '
           'metros del mago. El resto de la descripción del hechizo es igual a Levantar Muerto I. Si el mago posee este hechizo, se considera que '
           'también puede realizar Levantar Muerto I.'},
 {'nombre': 'Llamar Espíritu',
  'nivel': 4,
  'em': '8',
  'dificultad': '*',
  'disimulo': '0',
  'texto': 'El mago es capaz de comunicarse con el espíritu de una persona fallecida. El ritual se desarrolla en varias horas, con una comunicación '
           'en voz alta entre el mago y el espíritu. Una vez realizada la tirada de Magia, el mago podrá hacer preguntas y conversar con el '
           'fantasma; generalmente deberá hacerlo con una tirada de Elocuencia o Etiqueta. La Dificultad del hechizo comienza en 6, y se modifica '
           'según las siguientes variables (estos modificadores pueden sumarse, llegando a un mínimo de Dificultad 0):\n'
           '• El mago conoció a la persona en vida: -1 Dificultad\n'
           '• El mago posee un objeto que perteneció a la persona: -1 Dificultad\n'
           '• El hechizo se realiza en el lugar en que está enterrada la persona: -1 Dificultad\n'
           '• Un familiar o pareja de la persona acompaña al mago en el momento del ritual: -2 Dificultad\n'
           '• El mago era amigo/a cercano de la persona: - 2 Dificultad\n'
           '• La persona falleció hace más de 100 años: +2 Dificultad\n'
           '• La persona falleció hace más de 500 años: +5 Dificultad\n'
           '• El mago no conoce el rostro o apariencia que la persona tenía en vida: +1 Dificultad\n'
           '• La persona guarda algún tipo de rencor hacia el mago o alguno de sus aliados: +2 Dificultad\n'
           '• La persona era un devoto creyente del Dios Único: +3 Dificultad\n'
           '• El mago ya ha contactado al mismo espíritu previamente, y la conversación resultó agradable y sin tensiones: -1 Dificultad\n'
           '• El mago ya ha contactado al mismo espíritu previamente, y el encuentro resultó en la ofensa y enojo del fantasma: +2 Dificultad Llamar '
           'Espíritu puede resultar peligroso si no se tiene el suficiente respeto por la magia y el mundo de los muertos; si la tirada de magia es '
           'desastrosa (por ejemplo “éxitos negativos”) el mago abrirá accidentalmente una grieta entre el mundo terrenal y el de los espíritus, '
           'invocando por error a cualquier ser de pesadillas, que perturbará y acosará sus días y noches.'},
 {'nombre': 'Mano Trituradora',
  'nivel': 4,
  'em': '*',
  'dificultad': '3',
  'disimulo': '2',
  'texto': 'El mago hace objetivo a un enemigo único a una distancia máxima de 9 metros. Realiza 2 puntos de daño mágico por cada punto de EM que '
           'quiera gastar como costo del hechizo, hasta un máximo de 15EM (30 puntos de daño mágico). Si el daño realizado es 20 o más, el objetivo '
           'sentirá un dolor insoportable, debiendo superar un chequeo de Coraje + Fuerza de 2 éxitos para no perder una acción de su próximo turno. '
           'Este último efecto solo afecta a humanos. Si el daño realizado es 20 o más, Mano Trituradora requiere 1 acción de preparación.'},
 {'nombre': 'Miedo',
  'nivel': 4,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': '10 – Coraje del mago',
  'texto': 'Todos los enemigos en un radio de 15 metros deben realizar un chequeo de Coraje:\n'
           '• 3 o más éxitos: sin efecto.\n'
           '• 2 éxitos: -3 a todo ataque o acción hostil realizada hacia el mago, por tantas rondas como éxitos se obtuvieron en la tirada de '
           'Magia.\n'
           '• 1 éxito: no podrá realizar acciones hostiles hacia el mago ni trasladarse en una dirección que lo acerque a él, por tantas rondas como '
           'éxitos se obtuvieron al realizar Miedo.\n'
           '• Ningún éxito: lo mismo que el efecto anterior, y pierde una acción de su próximo turno.\n'
           'La Defensa Pasiva de los objetivos no afecta la Dificultad del hechizo. Miedo no puede ser realizado más de una vez efectiva por escena. '
           'Los enemigos pueden repetir el chequeo de Coraje en sus turnos utilizando la acción correspondiente, quedándose con el último '
           'resultado.'},
 {'nombre': 'Pacto Demoníaco',
  'nivel': 4,
  'em': '6',
  'dificultad': '2',
  'disimulo': '3',
  'texto': 'El mago pacta con poderes oscuros y sobrenaturales, pidiendo ayuda y fortaleza. El ritual tiene una duración de 5 minutos (no puede ser '
           'realizado en combate), en el que el mago debe quitarse 1d6 Puntos de Vida. Luego de realizado el hechizo, elegirá su efecto (una sola '
           'opción):\n'
           '• +1RE durante un día; este punto se pierde al final del día si no es utilizado, y no se recupera una vez gastado.\n'
           '• +1 a Chequeos de Coraje durante un día, y una vez durante ese día, si tiene que realizar un Chequeo de Coraje y obtiene 1 éxito, '
           'obtendrá 2 éxitos en su lugar.\n'
           '• Una vez durante ese día podrá utilizar un modificador de +4 para cualquier tirada de Habilidad (incluida Magia), Reacción, Ataque o '
           'Defensa.\n'
           'Pacto Demoníaco puede ser realizado con éxito una única vez por día. El mago no debe recibir ningún tipo de curación en la misma escena '
           'en la que realizó el ritual; de suceder, su efecto terminará en ese momento.'},
 {'nombre': 'Pesadilla',
  'nivel': 4,
  'em': '10',
  'dificultad': '4',
  'disimulo': '0 (mientras se prepara el hechizo)',
  'texto': 'Maldición. Dificultad para Detectar: 8. Dificultad para Anular: 4.\n'
           'Esta maldición hace objetivo a una persona que el mago haya visto y con quien haya hablado al menos una vez previamente. Requiere una '
           'representación física del objetivo (un cuadro, un dibujo, una estatua o un muñeco de barro), y una mezcla de agua, sangre y Frutos de '
           'Multuv (hierba). Luego de un ritual de un día de duración, el mago enterrará la representación del objetivo cerca del lugar de descanso '
           'de éste (máximo a 200 metros de distancia). Mientras el objeto esté enterrado en el radio de efecto, el objetivo no podrá dormir sin '
           'tener horribles pesadillas: no recuperará Puntos de Vida ni EM cada vez que duerma. Luego de diez días en esta situación, su '
           'Inteligencia, Agilidad y Fuerza comenzarán a disminuir en 1 por cada 2 días que pasen. Cuando alguna de estas llegue a 0, el objetivo '
           'muere. Estos modificadores negativos se recuperan cuando la maldición sea anulada o la representación desenterrada.'},
 {'nombre': 'Controlar Criatura',
  'nivel': 5,
  'em': '14, luego 7/h',
  'dificultad': '*',
  'disimulo': '1',
  'texto': 'Requiere dos acciones de preparación. El hechizo hace objetivo a una Criatura Fantástica o Dragón que se encuentre a un máximo de 12 '
           'metros del mago, y que éste pueda verla a los ojos. La Dificultad del hechizo depende de la criatura objetivo, y si ésta ya se encuentra '
           'en combate contra el mago o algún de sus aliados, obtiene +3 de Dificultad adicional.\n'
           'Una vez establecido el control, la criatura obedecerá las órdenes del mago, pero se mantendrá consciente de lo que sucede a su '
           'alrededor, y recordará todo lo sucedido durante el hechizo. Se defenderá si es atacada, y no realizará acciones que pongan su vida en '
           'peligro de forma obvia, como autoinfligirse daño. Si el mago o un aliado realiza una acción ofensiva contra la criatura el efecto del '
           'hechizo se terminará automáticamente.\n'
           'Si Controlar Criatura se realiza durante un combate, la criatura actuará en su propio turno, pero el mago debe gastar al menos una de '
           'sus acciones para emitir una orden; si desea cambiar o anular esa orden también lo deberá hacer en una acción de su turno. El mago puede '
           'emitir una orden en el mismo turno que realiza el hechizo.\n'
           'Controlar Criatura no afecta a un objetivo invocado o ya controlado por otro mago. Algunas Criaturas Fantásticas son inmunes a este '
           'hechizo (las que no se encuentran en la siguiente lista) Dificultad:\n'
           '• Diablillo de Semisombra: 3\n'
           '• Ghoul: 3\n'
           '• Troll de bosque: 4\n'
           '• Serpiente Gigante: 4\n'
           '• Troll de montaña: 5\n'
           '• Berbitz: 5\n'
           '• Araña Gigante: 6\n'
           '• Unicornio: 6\n'
           '• Vukrolak: 7, 3 éxitos\n'
           '• Dragón Azul: 9\n'
           '• Dragón Común: 11, 3 éxitos.\n'
           '• Dragón de Fuego: 13, 3 éxitos'},
 {'nombre': 'Encantar Libro III - Fuga de Vida',
  'nivel': 5,
  'em': '16',
  'dificultad': '6',
  'disimulo': '0 al momento de realizar el encantamiento',
  'preparacion': '10 horas',
  'texto': 'Encantamiento. Dificultad para Detectar: 4. Dificultad para Anular: 6.\n'
           'Si una persona diferente al mago intenta abrir el libro (no solo tocarlo), una onda de energía mágica y mortal emanará instantáneamente '
           'desde el libro, afectando a todo humano y animal en un radio de 6 metros, excepto al mago. Todas las personas en dicha área deben '
           'realizar un chequeo de Coraje + Fuerza:\n'
           '• 4 o más éxitos: ningún efecto\n'
           '• 3 éxitos: 4d6 daño mágico\n'
           '• 2 éxitos: 6d6 daño mágico\n'
           '• 1 o menos éxitos: 8d6 daño mágico.\n'
           'Si tiene la mitad o menos de sus Puntos de Vida previo a recibir este daño, en vez de esto el efecto será:\n'
           'Puntos de Vida caen a 0, y comenzará a perder Puntos de Sangrados desde la mitad de su valor máximo.\n'
           'Una vez activado el efecto de Encantar Libro III el encantamiento se anulará. Mientras Encantar Libro III esté activo en el libro, el '
           'mago disminuye en 4 puntos su EM máxima.'},
 {'nombre': 'Deglorificar',
  'nivel': 5,
  'em': '7',
  'dificultad': '3',
  'disimulo': '2',
  'texto': 'Afecta a un enemigo humano a una distancia máxima de 12 metros. El objetivo debe superar un chequeo de Coraje + Apariencia de 3 éxitos. '
           'Si lo hace recibe 1d6+3 puntos de daño y pierde 1 RE. Si falla, recibe 2d6+6 puntos de daño y pierde 2 puntos de RE. El daño de '
           'Deglorificar no puede ser reducido por armadura contra daño mágico. Si el objetivo derrota al mago en batalla recuperará los puntos de '
           'RE perdidos. De lo contrario, los puntos de RE se recuperarán de la forma habitual en la próxima partida. Si un objetivo supera el '
           'chequeo de Coraje + Apariencia con 3 éxitos, no podrá ser objetivo de Deglorificar nuevamente en esa escena.'},
 {'nombre': 'Dominación',
  'nivel': 5,
  'em': '10, luego 4/h',
  'dificultad': '*',
  'disimulo': '2 al momento de realizar el hechizo',
  'dificultad_texto': 'Coraje del objetivo-3',
  'texto': 'Afecta a un objetivo humano que se encuentre a un máximo de 12 metros y que el mago pueda ver a los ojos. Si se realiza en combate '
           'requiere una acción de preparación, y el objetivo debe superar un chequeo de Coraje de 3 éxitos. Si lo supera, el hechizo no tiene '
           'efecto. Si se realiza fuera de combate, el objetivo obtiene -2 a su chequeo. El objetivo obedecerá toda orden dada por el mago, pero se '
           'mantendrá consciente y recordará todo lo sucedido durante el hechizo. Se defenderá si es atacado, y no realizará acciones que pongan su '
           'vida en peligro de forma obvia, como autoinfligirse daño. Si el mago o un aliado realiza una acción ofensiva contra el objetivo el '
           'hechizo se terminará automáticamente.\n'
           'El mago puede darle una orden al objetivo en la misma acción que realiza Dominación. Mientras el hechizo esté activo, el mago pierde una '
           'acción de cada uno de sus turnos. Si se realiza en combate el objetivo seguirá actuando en su Orden de Reacción original. Al final de '
           'cada uno de sus turnos, el objetivo dominado puede realizar un chequeo de Coraje enfrentado con el mago. Si gana, el hechizo se termina. '
           'Si empata o pierde, el hechizo continúa hasta el próximo chequeo. Podrá intentar un máximo de tres de estos chequeos (unos por turno). '
           'Si luego del tercer intento aún permanece dominado, Dominación tendrá una duración de una hora, momento en el que el objetivo tendrá un '
           'nuevo intento de chequear Coraje enfrentado con el mago. Pasada esa hora, el mago puede continuar el efecto de Dominación gastando la EM '
           'necesaria. Por cada hora que pase el objetivo podrá realizar un nuevo chequeo de Coraje contra el mago.\n'
           'Si Dominación se realiza fuera de combate el primer chequeo de Coraje enfrentado será al finalizar la primera hora de efecto.\n'
           'El efecto del hechizo también se termina si el personaje dominado queda inconsciente o en Puntos de Sangrado o si el mago muere o queda '
           'inconsciente.'},
 {'nombre': 'Drenar',
  'nivel': 5,
  'em': '1',
  'dificultad': '3',
  'disimulo': '3',
  'texto': 'Afecta a un objetivo humano que el mago esté tocando. El objetivo debe realizar un chequeo de Coraje enfrentado con el mago:\n'
           '• Si gana el mago: quita 4 puntos de EM del objetivo por cada éxito obtenido en la tirada de Magia (mínimo 8) y aumenta la misma '
           'cantidad de puntos la EM del mago, sin poder superar su máximo.\n'
           '• Si empatan o gana el objetivo: quita 2 puntos de EM del objetivo por cada éxito obtenido en la tirada de Magia (mínimo 4) y aumenta la '
           'misma cantidad de puntos la EM del mago, sin poder superar su máximo.'},
 {'nombre': 'Envenenar Alimento',
  'nivel': 5,
  'em': '12',
  'dificultad': '4',
  'disimulo': '0 (mientras se está preparando el hechizo)',
  'texto': 'Maldición. Dificultad para Detectar (en el alimento):\n'
           '8. Dificultad para Detectar (en la persona): 4. Dificultad para Anular: 6.\n'
           'El mago maldice un alimento (preferiblemente una fruta), en un ritual de 4 a 6 horas de duración. Si una persona ingiere una porción del '
           'alimento maldito deberá realizar un chequeo de Inteligencia + Coraje de 3 éxitos. Si no lo supera comenzará a tener delirios, confusión, '
           'ataques de pánico, agresividad y sus fuerzas parecerán abandonar su cuerpo poco a poco: obtiene -1 Inteligencia y -1 Coraje mientras la '
           'maldición esté activa. El alimento maldito solo afectará a la primera persona que lo ingiera; luego de eso no tendrá efecto ninguno.'},
 {'nombre': 'Extirpar Vida',
  'nivel': 5,
  'em': '9/turno',
  'dificultad': '4',
  'disimulo': '2',
  'texto': 'Una acción de preparación. Hace objetivo a un humano a un máximo de 6 metros de distancia. Realiza 2d6+3 daño mágico por cada éxito '
           'obtenido en la tirada de Magia (mínimo 2 éxitos). Luego de esto, el mago y el objetivo quedan atados a un vínculo de energía mágica; el '
           'objetivo sufrirá un dolor y terror sobrehumano, y no podrá actuar en su turno. Al finalizar el mismo, podrá realizar un chequeo de '
           'Coraje: si lo supera con 3 o más éxitos, el vínculo se rompe. Si el vínculo se mantiene, al iniciar su nuevo turno el mago puede decidir '
           'mantener el hechizo activo, gastando la EM necesaria. En ese turno, gastará sus dos acciones en una nueva tirada de Extirpar Vida, y '
           'realizará 2d6+3 daño mágico por cada éxito obtenido (mínimo 1 éxito). El vínculo se romperá si el objetivo supera su chequeo de Coraje, '
           'si el mago no posee la EM para mantenerlo o lo anula voluntariamente, o si recibe cualquier daño. Una persona que ya superó el chequeo '
           'de Coraje no podrá ser objetivo nuevamente de Extirpar Vida en la misma escena.'},
 {'nombre': 'Invocar Sombras',
  'nivel': 5,
  'em': '8',
  'dificultad': '*',
  'disimulo': '1',
  'dificultad_texto': 'Coraje del objetivo-3',
  'texto': 'Maldición. Dificultad para Detectar: 1. Dificultad para Anular: 7. Para mantener la maldición activa el mago debe quitarse 6 puntos a su '
           'máximo de EM; puede anular el hechizo en cualquier momento, recuperando la EM perdida.\n'
           'Afecta a una persona que se encuentre a un máximo de 9 metros de distancia; luego de realizar el hechizo no hay una distancia máxima '
           'para su efecto.\n'
           'Las sombras alrededor del objetivo parecen cobrar vida y comienzan a rodearlo, acercándose y encerrándolo en una oscuridad visible solo '
           'para él. Estas sombras tomarán la forma de sus peores pesadillas, pero serán casi invisibles para el ojo ajeno; sentirá un miedo '
           'inhumano que lo acompañará mientras el hechizo esté activo. El objetivo obtiene -1 Coraje y no podrá atacar ni realizar acciones '
           'ofensivas contra el mago mientras la maldición se encuentre activa, a menos que supere un chequeo de Coraje de 3 éxitos; en ese caso '
           'podrá actuar contra el mago en esa escena. Este chequeo puede repetirse una única vez por turno, gastando la acción correspondiente.\n'
           'El mago crea una conexión con el objetivo y sabrá si éste se encuentra cerca de él en un radio de 100 metros.\n'
           'Un mago puede realizar Invocar Sombras en un único objetivo a la vez.'},
 {'nombre': 'Lazo Mortal',
  'nivel': 5,
  'em': '10',
  'dificultad': '5',
  'disimulo': '4',
  'texto': 'Maldición. Dificultad para Detectar: 10. Dificultad para anular: 5.\n'
           'Se necesita una rosa, un recipiente con agua, una gota de sangre del mago y una gota de sangre del objetivo (humano). La rosa es '
           'colocada en un recipiente con agua, donde se verterán las gotas de sangre; posteriormente el mago susurrará el nombre del objetivo. Para '
           'finalizar el hechizo, el objetivo debe besar voluntariamente al mago/a, dentro de la semana de haber realizado el ritual. En dicho '
           'momento el objetivo deberá realizar un chequeo de Apariencia + Coraje enfrentado contra el mago. Si el chequeo es ganado por el '
           'objetivo, el hechizo no tendrá efecto. Si empatan en éxitos deberán seguir realizando el chequeo hasta que uno sea el ganador. Si el '
           'chequeo es ganado por el mago, el objetivo caerá bajos la maldición Lazo Mortal: quedará completamente enamorado/a y atado/a al mago, en '
           'una relación que poco a poco irá consumiéndolo/a. Sus acciones no serán completamente dominadas por el mago, pero nunca hará nada para '
           'lastimarlo y siempre intentará protegerlo de cualquier daño o amenaza, aunque esto implique poner en peligro su propia vida. La rosa no '
           'se marchitará nunca, y la maldición se terminará si es anulada o si la flor es retirada del agua.\n'
           'Un mago puede realizar Lazo Mortal en un único enemigo a la vez. Si una persona supera por más de un éxito el chequeo de Apariencia + '
           'Coraje enfrentado contra el mago, no podrá ser objetivo de esta maldición nuevamente durante 1 mes.'},
 {'nombre': 'Llamarada Abrasadora',
  'nivel': 5,
  'em': '12',
  'dificultad': '4',
  'disimulo': '0',
  'preparacion': 'instantáneo o 1 acción de preparación (ver descripción)',
  'texto': 'Remolinos de llamaradas surgirán de ambas manos del mago, realizando 3d6+2 daño de fuego por cada éxito de la tirada de Magia; este daño '
           'puede ser dividido entre cualquier número de objetivos en un radio de 6 metros del mago. Toda criatura del tamaño de un humano o menor '
           'que sea objetivo y reciba al menos 30 puntos de daño puede realizar un chequeo de Agilidad o Atletismo de 3 éxitos; si lo supera '
           'recibirá la mitad del daño. Si Llamarada Abrasadora se realiza con una acción de preparación, el mago podrá repetir la tirada de daño, '
           'quedándose con el mejor resultado.\n'
           'El daño realizado por Llamarada Abrasadora se considera tanto mágico como de fuego, por lo que se tomará en cuenta la mayor armadura '
           'contra cualquiera de esos daños (la protección contra fuego y daño mágico no se suman, se tomará en cuenta la mayor de ambas).\n'
           'La Defensa Pasiva de los objetivos no se tomará en cuenta para la Dificultad del hechizo. Llamarada Abrasadora puede ser realizado con '
           'éxito una única vez por turno.'},
 {'nombre': 'Sed de Violencia',
  'nivel': 5,
  'em': '12',
  'dificultad': '4',
  'disimulo': '0 al momento de realizar el ritual. 5 al momento de herir a la persona.',
  'texto': 'Maldición. Dificultad para Detectar: 6. Dificultad para Anular: 5.\n'
           'El mago realiza un ritual de una hora sobre un arma cuerpo a cuerpo que realice daño punzante o filo. La próxima vez que el arma realice '
           'daño a una persona, ésta obtendrá la maldición Sed de Violencia. A la mañana siguiente a ser herido, comenzará a sentir sed por el '
           'combate, rabia y dificultad para controlar sus impulsos. Deberá iniciar o involucrarse en al menos un combate por día, y probablemente '
           'deba superar chequeos de Coraje en situaciones en las que quiera evitar la violencia. Por cada día que pase sin pelear, obtendrá -2 a '
           'los chequeos de Coraje para evitar hacerlo. Si pasan 2 o 3 días sin combatir, deberá realizar chequeos de Coraje para evitar atacar a '
           'sus aliados. La Defensa Pasiva del objetivo no se toma en cuenta. Sed de Violencia afectará únicamente a la primera persona que hiera el '
           'arma luego de realizado el ritual.'},
 {'nombre': 'Succubus',
  'nivel': 5,
  'em': '8',
  'dificultad': '4',
  'disimulo': '0 en el momento de realizarlo; luego Disimulo 5.',
  'texto': 'El mago (o maga; en todo el manual el término “mago” ha sido utilizado sin referirnos específicamente a masculino o femenino, pero vale '
           'la pena aclararlo de vez en cuando…) obtiene +1 Apariencia, +3 a tiradas de Elocuencia para seducir y los 20 obtenidos en esas tiradas '
           'no restan éxitos (siguen contando como no-éxitos). La duración del hechizo es de un día entero.\n'
           'Si bajo el efecto de este hechizo el personaje utiliza la habilidad Elocuencia para seducir a una persona, ésta deberá realizar una '
           'tirada enfrentada de Coraje + Apariencia, contra dicha tirada de Elocuencia. El hechizo realizará 1d6+2 puntos de daño mágico por cada '
           'éxito que el mago supere en el chequeo al objetivo; a su vez, el mago obtiene el mismo valor del daño realizado en Puntos de Vida y '
           'Esencia Mágica. A menos que el objetivo supere en número de éxitos la tirada del mago, no percibirá que el mago está infligiéndole daño, '
           'y se mantendrá cautivado y seducido por su presencia. Una misma persona no puede ser objetivo de este efecto más de una vez por escena '
           'ni más de tres veces en un mismo día. El mago puede superar hasta 5 puntos sus PV y EM máximos con los puntos obtenidos con este '
           'hechizo; estos nuevos valores máximo se mantendrán durante un día.\n'
           'La Defensa Pasiva de él o los objetivos no afectan la Dificultad de Succubus.'}]

HECHIZOS_ARCANA = [{'nombre': 'Detectar Bestias',
  'nivel': 1,
  'em': '2',
  'dificultad': '-',
  'disimulo': '5',
  'habilidad': [['Conocimiento sobre Animales', 3]],
  'habilidad_modo': 'o',
  'texto': 'El mago detecta a los animales que están cerca, pudiendo sentir a un pájaro sobrevolar antes que pase, una rata detrás de la pared o una '
           'serpiente bajo la tierra.'},
 {'nombre': 'Detectar Magia',
  'nivel': 1,
  'em': '4',
  'dificultad': '-',
  'disimulo': '5',
  'habilidad': [['Magia Arcana', 3]],
  'habilidad_modo': 'o',
  'texto': 'El mago puede detectar si algo de lo que está sucediendo en una escena está influenciado por un poder mágico. Tiene una sensación vaga, '
           'no sabe de donde proviene, que tipo de magia es, ni quien la está haciendo. No detecta maldiciones ocultas ni objetos mágicos (a menos '
           'que el efecto del objeto esté activo en ese momento). Detectar Magia no sirve para saber si una persona es practicante de la magia.'},
 {'nombre': 'Empatía Animal I',
  'nivel': 1,
  'em': '3',
  'dificultad': '-',
  'disimulo': '5',
  'habilidad': [['Conocimiento sobre Animales', 3]],
  'habilidad_modo': 'o',
  'texto': 'El mago tiene un vínculo especial con los animales, estos parecen no temerle o no darle importancia siempre y cuando no esté siendo '
           'hostil ni realizando acciones contra ellos (esto incluye invadir su territorio o guarida), o el animal no haya sido ordenado atacar '
           'deliberadamente al mago. Empatía Animal no tiene efecto si el mago ya entabló combate con los animales de esa escena.'},
 {'nombre': 'Fuego I',
  'nivel': 1,
  'em': '3',
  'dificultad': '-',
  'disimulo': '3',
  'habilidad': [['Supervivencia', 3]],
  'habilidad_modo': 'o',
  'texto': 'Aviva o apaga una pequeña llama ya creada, desde una distancia máxima de 6 metros; no genera fuego espontáneamente.'},
 {'nombre': 'Niebla I',
  'nivel': 1,
  'em': '4',
  'dificultad': '1',
  'disimulo': '3',
  'habilidad': [['Supervivencia', 3]],
  'habilidad_modo': 'o',
  'texto': 'Crea o disipa una niebla de poca extensión y poca densidad, en un diámetro de 10-12 metros. Todo Ataque con proyectiles hacia objetivos '
           'dentro del área obtiene -3 Ataque. -3 a chequeos de Percepción dentro del área y para detectar a personas dentro de la niebla. Si Niebla '
           'I se realiza en un lugar cerrado sin contacto con el exterior, pasa a tener Dificultad 2 y costar EM 5. Si la niebla no es dispersada '
           'mágicamente o por viento desaparecerá al finalizar la escena.'},
 {'nombre': 'Ojo de Cuervo I',
  'nivel': 1,
  'em': '1/min',
  'dificultad': '-',
  'disimulo': '3',
  'habilidad': [['Conocimiento sobre Animales', 3]],
  'habilidad_modo': 'o',
  'texto': 'El mago sintoniza los sentidos de un animal que este tocando en ese momento. Entrará en trance y sus ojos brillarán levemente; verá, '
           'escuchará y sentirá lo que el animal este viendo, escuchando y sintiendo en ese momento. Si el contacto con el animal se pierde, el '
           'hechizo finaliza. Si el animal muere durante el hechizo el mago debe superar un chequeo de Coraje de 2 éxitos. De no hacerlo recibe 2d6 '
           'daño mágico.'},
 {'nombre': 'Viento I',
  'nivel': 1,
  'em': '4',
  'dificultad': '-',
  'disimulo': '3',
  'habilidad': [['Supervivencia', 3]],
  'habilidad_modo': 'o',
  'texto': 'Crea o calma una brisa de poca entidad, capaz de tirar hojas, apagar una llama pequeña, cerrar o abrir una puerta o ventana liviana, '
           'etc. Si se hace en un lugar cerrado, la habitación debe tener algún contacto con el exterior: ventana abierta, chimenea, etc.'},
 {'nombre': 'Camino Hostil',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'habilidad': [['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago es ayudado por la naturaleza para escapar de sus perseguidores; las ramas y raíces parecen apartarse del camino del mago e '
           'interponerse en el de sus enemigos. Camino Hostil debe realizarse en terreno natural agreste, como pantano, bosque o montaña. Todos los '
           'enemigos que persigan al personaje obtienen un modificador negativo de -3 a tiradas de Atletismo y de Supervivencia para rastrear.'},
 {'nombre': 'Detectar Bestias II',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '5',
  'habilidad': [['Conocimiento sobre Animales', 4]],
  'habilidad_modo': 'o',
  'texto': 'Detecta la presencia de mamíferos, aves y reptiles en un radio de 100 metros. El mago sabrá los tamaños aproximados de los animales, y '
           'si tienen intenciones hostiles hacia él o sus aliados. Con 3 éxitos en la tirada de Magia sabrá exactamente qué animales son. Si el mago '
           'posee este hechizo se considera que también puede realizar Detectar Bestias I.'},
 {'nombre': 'Detectar Criatura',
  'nivel': 2,
  'em': '4',
  'dificultad': '1',
  'disimulo': '4',
  'habilidad': [['Conocimiento Criaturas Fantásticas', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago realiza un corto ritual de unos minutos sobre un pequeño trozo de hierro, y debe elegir una especie de Criatura Fantástica o '
           'Dragón (por ejemplo Troll, Vukrolak, Berbitz, Dragones, etc.). Durante la próxima hora, el hierro emitirá un leve brillo azul cuando al '
           'menos una criatura del tipo elegido se encuentre en un radio de 100 metros. El mago no sabrá el número ni la localización exacta de las '
           'criaturas detectadas. Detectar Criatura no sirve para detectar Pookahs, pero mientras el efecto esté activo, ninguna de esas criaturas '
           'se acercará al hierro, o intentará alejarse lo antes posible.'},
 {'nombre': 'Detectar',
  'nivel': 2,
  'em': '6',
  'dificultad': '*',
  'disimulo': '3',
  'dificultad_texto': 'depende de la maldición',
  'texto': 'Detecta una maldición o encantamiento de un objeto o persona que se encuentre a un máximo de 3 metros de distancia. Todas las '
           'maldiciones y algunos encantamientos poseen una Dificultad para Detectar; ésta es un modificador negativo que se resta al objetivo de la '
           'tirada de Magia al realizar Detectar. Algunos encantamientos no poseen esta dificultad; se considera que son visibles sin necesidad de '
           'ser detectados, aunque puede utilizarse este hechizo o la habilidad Teoría de la Magia para conocer las características exactas del '
           'encantamiento. Un personaje quiere investigar si una daga de apariencia muy sospechosa está maldita: el objetivo de su tirada de Magia '
           'es 15, y obtiene en los dados 3, 12 y 18… ¿2 éxitos? Tu como Director de Juego sabes que esa hermosa pero traicionera daga está '
           'encantada con Maldición del Ladrón, maldición de Magia Negra cuya Dificultad para ser detectada es 6…por lo tanto, el objetivo de la '
           'tirada del personaje es 9 (aunque él no lo sepa con exactitud), y su tirada resulta en 1 solo éxito…'},
 {'nombre': 'Empatía Animal II',
  'nivel': 2,
  'em': '5',
  'dificultad': '1',
  'disimulo': '2',
  'habilidad': [['Conocimiento sobre Animales', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago puede comunicarse con un animal que se encuentre a un máximo de 6 metros de distancia. El animal no le hablará, pero entenderá '
           'toda palabra que éste le diga. Si el mago posee este hechizo se considera que también puede realizar Empatía Animal I.'},
 {'nombre': 'Encantar Objeto',
  'nivel': 2,
  'em': '7',
  'dificultad': '2',
  'disimulo': '4',
  'habilidad': [['Manualidades', 4], ['Herrería', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago encanta un objeto tallando una pequeña runa sobre él, mejorando su calidad y propiedades. Todo el que realice acciones con dicho '
           'objeto obtiene +1 a la tirada correspondiente (por ejemplo, +1 a tiradas de Forzar Mecanismo con ganzúas encantadas, +1 tiradas de '
           'Herrería con un yunque o martillo encantado, +1 a tiradas de Música con un arpa encantada). Este encantamiento no puede ser realizado '
           'sobre un objeto de mala calidad o roto. No puede realizarse en armas, armaduras, amuletos o libros, ni en objetos ya encantados, '
           'malditos o benditos. Encantar Objeto no puede ser anulado, a menos que el objeto se rompa. Un mago puede mantener encantado un máximo de '
           'estos objetos igual a la mitad de su Nivel de personaje.'},
 {'nombre': 'Estado Predador I',
  'nivel': 2,
  'em': '4/h',
  'dificultad': '1',
  'disimulo': '5',
  'habilidad': [['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago agudiza todos sus sentidos para buscar señales dejadas por cualquiera que haya pasado por el terreno donde se encuentra: obtiene '
           '+1 a chequeos de Percepción y +2 a tiradas de Supervivencia para rastrear mientras el hechizo se mantenga activo.'},
 {'nombre': 'Instinto de Manada',
  'nivel': 2,
  'em': '5',
  'dificultad': '1',
  'disimulo': '3',
  'habilidad': [['Conocimiento sobre Animales', 4]],
  'habilidad_modo': 'o',
  'texto': 'Durante una escena los animales aliados del grupo pueden beneficiarse de los efectos de habilidades y hechizos que hacen objetivo a más '
           'de un aliado, como Grito de Guerra, Música, Canto de Valor, etc.'},
 {'nombre': 'Niebla II',
  'nivel': 2,
  'em': '6/7',
  'dificultad': '*',
  'disimulo': '3 para lugares abiertos, 1 para cerrados',
  'habilidad': [['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'dificultad_texto': '2/3',
  'texto': 'Requiere 1 acción de preparación. Crea una espesa niebla que cubre un área de 25 metros de diámetro. Todo ataque con proyectiles obtiene '
           '-6 y todo ataque cuerpo a cuerpo obtiene -3 Ataque. -4 a chequeos de Percepción. Niebla II puede ser realizada en cualquier clima. Si se '
           'realiza en un lugar cerrado, la Dificultad pasa a ser 3 y la EM 7. Si la niebla no es dispersada mágicamente o por medio del viento, '
           'desaparecerá al finalizar la escena. Si el mago posee este hechizo se considera que también puede realizar Niebla I.'},
 {'nombre': 'Ojo de Cuervo II',
  'nivel': 2,
  'em': '3/min',
  'dificultad': '1',
  'disimulo': '3',
  'habilidad': [['Conocimiento sobre Animales', 4]],
  'habilidad_modo': 'o',
  'texto': 'El mago sintoniza los sentidos de un animal al que esté viendo en ese momento, y que se encuentre a una distancia máxima de 200 metros. '
           'Entrará en trance y sus ojos brillarán levemente: verá, escuchará y sentirá lo que el animal este viendo, escuchando y sintiendo en ese '
           'momento. Una vez realizado el hechizo, la distancia máxima a la que se mantiene el vínculo es 1km. Si el animal muere mientras el mago '
           'está en trance, éste debe realizar un chequeo de Coraje de 2 éxitos. De no superarlo, recibe 2d6 daño mágico. Si el mago posee este '
           'hechizo se considera que también puede realizar Ojo de Cuervo I.'},
 {'nombre': 'Palabras Inspiradoras',
  'nivel': 2,
  'em': '4',
  'dificultad': '-',
  'disimulo': '4',
  'habilidad': [['Música', 4]],
  'habilidad_modo': 'o',
  'texto': 'Un único objetivo (puede ser el mago) a una distancia máxima de 12 metros podrá repetir uno de sus dados en la próxima tirada de 3d20 de '
           'Habilidad o Chequeo de Característica que realice en esa escena, quedándose con el mejor resultado. No afecta tiradas de Ataque, '
           'Defensa, Magia, Rezo ni Reacción.'},
 {'nombre': 'Refugio',
  'nivel': 2,
  'em': '5',
  'dificultad': '2',
  'disimulo': '0',
  'habilidad': [['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'texto': 'En un ritual de 10 minutos, el personaje talla o pinta runas en tronco de árboles, rocas o cualquier objeto que esté tocando el piso, '
           'formando con ellas un círculo de hasta 10 metros de diámetro. Mientras las runas estén en su lugar, cualquier persona que esté en el '
           'círculo no podrá ser detectada por animales, siempre y cuando no los agreda. No afecta Criaturas Fantásticas ni Dragones.'},
 {'nombre': 'Runas Místicas',
  'nivel': 2,
  'em': '3/nivel',
  'dificultad': '*',
  'disimulo': '1 al momento de realizar el hechizo; luego depende de la ropa y armadura con las que se cubran las runas.',
  'habilidad': [['Magia Arcana', 4]],
  'habilidad_modo': 'o',
  'dificultad_texto': 'Nivel 1: 2, Nivel 2: 3, Nivel 3: 4, Nivel 4: 6, Nivel 5: 9, Nivel 6: 11',
  'preparacion': '5 minutos/Nivel',
  'texto': 'El objetivo podrá ser solo el mago. Se debe elegir un tipo de magia (Blanca, Negra o Arcana) y el nivel de hechizos del que se quiere '
           'proteger. Las runas consisten en símbolos pintados en el cuerpo, hechos con una mezcla de barro con sabia de roble o pino, cuyo tamaño '
           'incremente a medida que aumenta su Nivel.\n'
           'El personaje obtiene Defensa Pasiva contra hechizos del nivel de las runas y menores, del tipo de magia elegida. El valor de esta '
           'Defensa Pasiva depende de los éxitos obtenidos en la tirada de Magia al realizar las runas:\n'
           '• 2 éxitos: 1 DP\n'
           '• 3 éxitos: 2 DP\n'
           '• 4 o más éxitos: 3DP El mago obtiene armadura Nivel I contra daño mágico causado por hechizos del nivel de las runas y menores, del '
           'tipo de magia que eligió. Una vez por escena, puede gastar 1RE o 4EM para obtener armadura Nivel II contra daño mágico por una ronda; '
           'debe activar este efecto en su turno, sin gastar acciones.\n'
           'La duración de las runas es de un día.'},
 {'nombre': 'Velocidad',
  'nivel': 2,
  'em': '6',
  'dificultad': '1',
  'disimulo': '5',
  'habilidad': [['Atletismo', 4], ['Montar', 4]],
  'habilidad_modo': 'o',
  'texto': 'El objetivo podrá ser el mago o un aliado al que pueda tocar. Aumenta ligeramente la velocidad en carrera del objetivo o su montura, '
           'durante una escena. El objetivo obtendrá 2 éxitos automáticos en tiradas de Atletismo o Montar para correr durante una persecución o '
           'carrera. Si desea obtener más éxitos debe realizar las tiradas correspondientes: obtiene +3 a dichas tiradas y los 20 no restan éxitos '
           '(siguen contando como no- éxitos).\n'
           'Velocidad no puede utilizarse para la maniobra de combate Acortar Distancia, ni para tiradas de Atletismo para realizar saltos, '
           'acrobacias o similar.'},
 {'nombre': 'Viento II',
  'nivel': 2,
  'em': '6',
  'dificultad': '*',
  'disimulo': '2',
  'habilidad': [['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'dificultad_texto': '2 o 3',
  'texto': 'El mago invoca una fuerte corriente de viento, pudiendo controlar la intensidad y dirección de la misma. Dependiendo del efecto buscado '
           '(por ejemplo ayudar a impulsar una embarcación a vela) puede requerir una acción de preparación. Si Viento II se realiza en un lugar '
           'cerrado sin contacto con el exterior, la Dificultad del hechizo pasa a 3. Si el mago posee este hechizo se considera que también puede '
           'realizar Viento I.'},
 {'nombre': 'Visión Nocturna',
  'nivel': 2,
  'em': '4, luego 2/min',
  'dificultad': '*',
  'disimulo': '5',
  'habilidad': [['Conocimiento sobre Animales', 4], ['Supervivencia', 4]],
  'habilidad_modo': 'o',
  'dificultad_texto': '1 o 3',
  'texto': 'El objetivo podrá ser solo el mago. Mientras se encuentre al aire libre, el personaje verá sin dificultad durante la noche, pero sin '
           'distinguir colores; algunas fuentes de luz intensa pueden cegarlo, dándole Modificadores Negativos según la situación. Al realizar '
           'Visión Nocturna en lugares cerrados la Dificultad pasa a ser 3, y la visión no será perfecta: disminuye 2 puntos los modificadores '
           'negativos por oscuridad de la escena.'},
 {'nombre': 'Canto de Valor',
  'nivel': 3,
  'em': '5/8',
  'dificultad': '2',
  'disimulo': '4',
  'habilidad': [['Música', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago interpreta una épica balada, dando +2 a Chequeos de Coraje a él y hasta 3 aliados en un radio de 12 metros, por tantas rondas '
           'como éxitos obtuvo en la tirada de Magia. Los objetivos podrán repetir chequeos de Coraje con 2 puntos de RE, mientras el hechizo esté '
           'activo.\n'
           'Canto de Valor puede ser realizado con 1 acción de preparación y 8 de EM. En ese caso hará objetivo al mago y hasta 5 aliados, la '
           'duración será por una escena, y tendrá el siguiente efecto adicional: durante esa escena, los objetivos podrán sumar a una tirada de '
           'Ataque o Defensa un modificador positivo igual a su Coraje/2, redondeado hacia abajo; pueden elegir utilizar este modificador luego de '
           'ver la tirada que quieren afectar.'},
 {'nombre': 'Control Animal',
  'nivel': 3,
  'em': '5',
  'dificultad': '3',
  'disimulo': '2',
  'habilidad': [['Conocimiento sobre Animales', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago controla a un animal (no afecta Criaturas Fantásticas ni Dragones) que se encuentre a un máximo de 6 metros y que pueda mirar a '
           'los ojos. Este control dura 1 hora. Si quiere aumentar la duración, el mago debe tener algo de ese animal en concreto (pluma, pelo, '
           'escama, etc.); en ese caso el control se mantiene el tiempo que el mago desee, quitándose 8 al máximo de sus puntos de EM. Al deshacer '
           'el vínculo que lo une al animal, esa EM es recuperada.\n'
           'Control Animal no afectará a un animal controlado por otro mago, ni a un mago transformado en animal. No puede hacerse objetivo a un '
           'animal que se encuentre en combate.\n'
           'Las reglas para el combate con animales controlados se explican en el capítulo Animales, Criaturas Fantásticas y Dragones.'},
 {'nombre': 'Curación Natural',
  'nivel': 3,
  'em': '3/8',
  'dificultad': '*',
  'disimulo': '5 o 3, dependiendo la forma en que se utilice',
  'habilidad': [['Medicina', 5]],
  'habilidad_modo': 'o',
  'dificultad_texto': '-/3',
  'texto': 'Este hechizo puede ser realizado en lugar de la habilidad Medicina, tomando en cuenta los primeros valores de EM y Dificultad. El '
           'objetivo puede ser el mago o cualquier aliado: luego de una noche de descanso, el objetivo recupera 15 Puntos de Vida, sumado al 1d20 de '
           'recuperación habitual. Este efecto puede ser realizado una única vez por día por objetivo, y no puede sumarse al efecto habitual de la '
           'habilidad Medicina.\n'
           'El mago puede traspasar energía vital de un árbol a un objetivo (o a él mismo), siempre y cuando ambos estén tocando el árbol. Para este '
           'efecto se tomarán en cuenta los segundos valores de EM y Dificultad (8 y 3). El árbol debe estar vivo; el hechizo no tiene efecto si se '
           'realiza sobre un tronco seco. El hechizo se completa en 1 minuto (no puede ser realizado en combate), y recupera entre 8 y 25 Puntos de '
           'Vida, dependiendo del árbol utilizado: por ejemplo, un arbusto recuperará lo mínimo, mientras que un gran roble podrá recuperar hasta 25 '
           'Puntos de Vida. Curación Natural puede realizarse una única vez por día por objetivo.'},
 {'nombre': 'Espíritu Animal',
  'nivel': 3,
  'em': 'var',
  'dificultad': '-',
  'disimulo': '5',
  'habilidad': [['Conocimiento sobre Animales', 5]],
  'habilidad_modo': 'o',
  'em_texto': 'ver descripción',
  'texto': 'El mago es capaz de canalizar la esencia de un animal para potenciar sus capacidades mentales y físicas. Deberá poseer algún objeto, '
           'tatuaje o marca que represente a dicha criatura. El único objetivo posible de este hechizo es el propio mago. Al obtener el hechizo se '
           'debe elegir un animal; si se quiere tener el beneficio de más de un animal (hasta tres), se deberá elegir el hechizo más de una vez. '
           'Para activar Espíritu Animal no se debe realizar ninguna tirada de Magia: al inicio de cada día, el personaje puede quitarse 6 puntos a '
           'su máximo de EM, y así obtener los beneficios del hechizo por el resto de ese día. Esta EM se recupera al día siguiente, a menos que el '
           'personaje mantenga el hechizo activo día a día. El personaje debe tener Conocimiento sobre Animales en nivel 5 o más.\n'
           'Oso\n'
           '• +1 al Valor Crítico 1 y Valor Crítico 2.\n'
           '• Una vez por día obtiene +2 a un chequeo de Fuerza.\n'
           'León\n'
           '• Una vez por escena (y hasta tres veces por día), realiza +2 daño en un ataque cuerpo a cuerpo; puede decidir su uso luego de la tirada '
           'de Defensa del enemigo, previo a la tirada de daño. Este daño no se considera mágico, por lo que se suma al total del arma.\n'
           'Liebre\n'
           '• La próxima vez que utilice RE, deberá gastar 1 punto menos del necesario (mínimo 1). Puede utilizar este efecto una única vez por '
           'día.\n'
           '• Una vez por día, si no tiene ningún punto de RE, puede tirar 1d6: 4 a 6 recupera 1 punto de RE; esta RE se pierde al final del día si '
           'no es utilizada.\n'
           'Halcón\n'
           '• +1 a chequeos de Percepción al ver.\n'
           '• Una vez por día obtiene +3 a un ataque a distancia; debe decidir su uso previo a la tirada que quiere afectar.\n'
           'Puma\n'
           '• +1 a tiradas de Atletismo para saltar o trepar.\n'
           '• Una vez por escena (y hasta 3 veces por día) puede realizar la maniobra Acortar Distancia sin tirar Atletismo, y obtiene +1 a dicho '
           'Ataque.\n'
           'Búho\n'
           '• Una vez por escena puede realizar una tirada de habilidad de conocimiento con Sabiduría (no incluye Medicina ni Magia) sin gastar '
           'acción de combate; deberá realizarla en su turno.\n'
           '• Al inicio del día puede elegir una habilidad de Sabiduría (incluido Magia); una vez durante ese día podrá repetir una tirada de dicha '
           'habilidad con 2 puntos de RE.\n'
           'Lobo\n'
           '• +1 a chequeos de Coraje mientras se encuentre a 12 metros (2 traslados) o menos de un aliado.\n'
           '• Una vez por escena (y hasta tres veces por día) obtiene +1 a un Ataque cuerpo a cuerpo por cada aliado en un radio de 6 metros (1 '
           'traslado); debe decidir el uso del modificador previo a la tirada de Ataque.\n'
           'Serpiente\n'
           '• +1 Reacción.\n'
           '• Una vez por día obtiene +3 Ataque en un ataque cuerpo a cuerpo contra un enemigo que aún no haya actuado en ese combate; si ese ataque '
           'es satisfactorio realiza +1 daño.\n'
           'Zorro\n'
           '• Una vez por escena puede utilizar una Acción Diferida en cualquier momento de la Ronda de Turnos, sin tener que establecer previamente '
           'el momento en que la utilizará; esta acción no puede interrumpir dos acciones seguidas de un mismo turno, pero puede realizarse antes o '
           'después del turno de cualquier combatiente.\n'
           '• Al inicio del día puede elegir una habilidad de Inteligencia (incluido Magia); una vez durante ese día podrá repetir una tirada de '
           'dicha habilidad con 2 puntos de RE.'},
 {'nombre': 'Invocar Animal',
  'nivel': 3,
  'em': '6',
  'dificultad': '2',
  'disimulo': '3',
  'habilidad': [['Conocimiento sobre Animales', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago dibuja en el piso las runas de un animal autóctono de la zona donde se encuentra. Luego de unos minutos el animal aparecerá '
           'cerca de ese lugar, trasladándose hasta allí por sí mismo. En principio no se mostrará hostil hacia el personaje, pero no estará '
           'controlado por él.'},
 {'nombre': 'Palabras Tranquilizadoras',
  'nivel': 3,
  'em': '5',
  'dificultad': '1',
  'disimulo': '5',
  'habilidad': [['Elocuencia', 5], ['Psicología', 5]],
  'habilidad_modo': 'o',
  'texto': 'Afecta a un objetivo humano a un máximo de 12 metros de distancia, quien debe realizar un Chequeo de Coraje:\n'
           '• 3 o más éxitos: sin efecto sobre el objetivo.\n'
           '• 2 éxitos: el objetivo obtiene -3 a todo Ataque o acción ofensiva que realice hacia el mago, durante esa escena.\n'
           '• 1 éxito o menos: el objetivo queda en un trance pacífico durante esa escena, sin ganas de combatir, pero consciente de su entorno; se '
           'defenderá si es atacado.\n'
           'Cualquier efecto de Palabras Tranquilizadoras se anula instantáneamente si el objetivo es atacado. Palabras Tranquilizadoras no tendrá '
           'efecto si ya se entabló combate con el objetivo.'},
 {'nombre': 'Fuego II',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '2',
  'habilidad': [['Supervivencia', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago crea fuego con una de sus manos libres, en una pequeña superficie combustible, a un máximo de 6 metros de distancia. Fuego II '
           'puede ser utilizado para avivar o apagar una llama o fogata de tamaño moderado, a una distancia máxima de 6 metros; si la fuente de '
           'fuego que quiere apagar es de un tamaño considerable, podrá costar más EM o requerir varias acciones para lograrlo, a discreción del '
           'Director de Juego. Si el mago posee este hechizo se considera que también puede realizar Fuego I.'},
 {'nombre': 'Pociones Arcanas',
  'nivel': 3,
  'em': '7',
  'dificultad': '*',
  'disimulo': '4',
  'habilidad': [['Hierbas y Pociones', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago puede crear pociones y brebajes con diferentes efectos, o mejorar las características de pociones ya existentes (capítulo '
           'Hierbas, Pociones y Alcohol). La tirada para preparar una Poción Arcana se hará con Magia, y la Dificultad dependerá de cada poción en '
           'particular. El máximo de pociones que un mago puede mantener preparadas al mismo tiempo será su Sabiduría/2, redondeado hacia abajo. El '
           'tiempo de preparación de una poción variará mucho dependiendo del efecto buscado o los éxitos obtenidos en la tirada de Magia, pero '
           'generalmente serán 20 minutos o más. Si los ingredientes de una poción son hierbas, al tomarla no se obtienen los efectos de éstas, sino '
           'el de la poción preparada.\n'
           'Catherven. Al efecto normal de la poción, se agrega: recupera +1d6 EM. Al igual que la preparación habitual de esta hierba, la infusión '
           'debe ser ingerida caliente (inmediatamente luego de prepararla) para que tenga efecto. Dificultad: 2\n'
           'Hojanueva. Recupera 15 Puntos de Vida y 12 de EM y calma el dolor intenso. Hojanueva pasa a tener Adicción 2 al ser consumida de esta '
           'forma. Dificultad: 3\n'
           'Hud. Al ser preparada como poción la recuperación de EM será instantánea (en la misma acción que se ingiere). Mantiene Adicción 3. '
           'Dificultad: 3\n'
           'Ignia. Al ingerir la poción el objetivo obtiene protección Nivel II contra fuego, por una escena (no necesita la aplicación local para '
           'alcanzar esta protección, como en el efecto normal de la hierba). Dificultad: 3\n'
           'Maruhamba. Detiene la pérdida de Puntos de Sangrado durante 5 días. Dificultad: 4\n'
           'Reglen. Al efecto normal de la poción, se agrega: recupera 1d6+2 EM. Dificultad: 3\n'
           'Trova. El mago prepara una mezcla que potencia el poder del veneno: la próxima vez que un arma con este veneno realice daño a un '
           'enemigo, éste recibe 1d6 daño de veneno (luego del daño realizado por el arma) y debe superar un chequeo de Fuerza de 2 éxitos. De no '
           'hacerlo, obtiene -1 Ataque durante 1 hora. Una aplicación de Trova podrá hacer objetivo a un único enemigo, en la primer tirada de daño '
           'del arma. Dificultad: 3\n'
           'Poción del Augurio. Esta poción requiere 1 dosis de Allusinogenus y 2 de Candrabius. Quien ingiera este brebaje entrará en un trance '
           'místico, en el que intentará conocer qué depara su futuro cercano: luego de una hora de ingerirlo obtienen +2 puntos de RE, y deberá '
           'realizar un chequeo de Coraje de 2 éxitos; si no lo supera obtiene -1 a todo chequeo de Coraje que realice durante un día. Los puntos de '
           'RE obtenidos no se pierden una vez finalizada la sesión de juego, pero deberán ser los primeros en gastarse; no se recuperan una vez '
           'utilizados. Poción del Augurio posee Adicción 3. Dificultad: 4\n'
           'Poción de Valor. Esta poción requiere 1 dosis de Skatr y 1 de Allusinogenus; debe ser ingerida caliente, recién preparada. Quien la tome '
           'entra en un trance onírico, donde combatirá con sus demonios y miedos internos. El objetivo debe realizar un chequeo de Coraje de 2 '
           'éxitos; este chequeo no puede ser modificado por ningún amuleto, bendición, hechizo ni hierba. Si lo supera anula durante un día uno de '
           'los siguientes Defectos que posea: Pánico Escénico, Problema de Sueño, Paranoia, Terror al Cautiverio, Fobia a la Iglesia, Fobia a la '
           'Brujería, Adicción, Fobia, Piromanía. Si en el chequeo de Coraje se obtienen 4 o más éxitos, el Defecto podrá ser anulado por más '
           'tiempo…¡días o semanas! Poción de Valor tiene Adicción 3. Dificultad: 4.\n'
           'Bomba de Humo Arcano. El mago crea una delicada mezcla en un recipiente de cerámica o barro. Dificultad: 3. Al romperlo contra el suelo, '
           'una nube de ceniza y humo místico cubrirá inmediatamente una zona de 6 metros de diámetro. Toda persona que se encuentre en el área de '
           'acción debe realizar un chequeo de Fuerza:\n'
           '• 4 éxitos o más: sin efecto\n'
           '• 3 éxitos: -3 a chequeos de Percepción, durante 2 rondas.\n'
           '• 2 éxitos: -3 a chequeos de Percepción y Ataques, durante 2 rondas.\n'
           '• 1 éxito o menos: igual al anterior, y perderá 1 acción de su próximo turno.\n'
           'Poción de Energía Feral. Esta poción requiere 1 dosis de Cesta de Elben y trozos de corteza de roble. Adicción: 2. Dificultad: 3. Quien '
           'la ingiere obtiene durante 1 hora los siguientes efectos:\n'
           '• Anula modificadores negativos por agotamiento, cansancio, hambre o efectos del clima\n'
           '• +2 a chequeos de Fuerza\n'
           '• Puede obtener 2 éxitos en un único Chequeo de Fuerza que haya resultado en 1 o ningún éxito.'},
 {'nombre': 'Transferencia Vital',
  'nivel': 3,
  'em': '5',
  'dificultad': '2',
  'disimulo': '3',
  'habilidad': [['Medicina', 5]],
  'habilidad_modo': 'o',
  'texto': 'El mago debe estar tocando al objetivo. Recupera de forma instantánea 1 Puntos de Vida del objetivo por cada 1 Punto de Vida que el mago '
           'desee perder. El límite máximo es la mitad de los Puntos de Vida que el mago tenga en el momento de realizar el hechizo. Si la tirada de '
           'Magia no es satisfactoria no se pierden los Puntos de Vida del costo.'},
 {'nombre': 'Canalizar Esencia',
  'nivel': 4,
  'em': 'var',
  'dificultad': '3',
  'disimulo': '1',
  'habilidad': [['Magia Arcana', 6]],
  'habilidad_modo': 'o',
  'em_texto': 'ver descripción',
  'texto': 'Este hechizo debe ser realizado en el momento que el mago ataca con éxito a un enemigo, en un ataque cuerpo a cuerpo. Canalizar Esencia '
           'realiza al enemigo tantos puntos de daño mágico como puntos de EM el mago desee utilizar como parte de su costo, hasta un máximo de 15. '
           'Este daño se adjudica luego del daño realizado por el arma, y no cuenta para la Tabla de Heridas. El mago perderá una acción de su '
           'próximo turno, independientemente del resultado de la tirada de Magia.'},
 {'nombre': 'Encantar Arco I',
  'nivel': 4,
  'em': '10',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el encantamiento y 5 al utilizar el arma',
  'habilidad': [['Arcos y Ballestas', 5], ['Manualidades', 5]],
  'habilidad_modo': 'y',
  'preparacion': '1 día',
  'texto': 'El mago debe realizar una tirada de Manualidades de 2 éxitos antes de intentar el hechizo. El personaje encanta un arco corto, arco '
           'recurvo o arco largo, dibujando una pequeña runa en la madera. El efecto dependerá de los éxitos que obtenga en la tirada de Magia:\n'
           '• 2 éxitos: +1 daño.\n'
           '• 3 o más éxitos: +1 daño. Una vez por día puede repetir una tirada de daño y quedarse con el segundo resultado; este efecto puede ser '
           'realizado solo en una tirada de ataque que haya resultado en 3 o más éxitos.\n'
           'El efecto es permanente, a menos que el encantamiento se anule o el arco se rompa. No puede encantarse un arco previamente encantado, '
           'maldito o bendecido.\n'
           'El número máximo de arcos que un personaje puede mantener encantados con este hechizo será su Sabiduría/2, redondeado hacia abajo, y '
           'nunca podrá ser mayor a su Nivel de personaje.'},
 {'nombre': 'Encantar Arma I',
  'nivel': 4,
  'em': '10',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el encantamiento y 5 al utilizar el arma',
  'habilidad': [['Herrería', 5]],
  'habilidad_modo': 'o',
  'preparacion': 'un día',
  'texto': 'El mago debe realizar una tirada de Herrería de 2 éxitos antes de intentar el hechizo.\n'
           'El personaje encanta un arma cuerpo a cuerpo con runas arcanas, y el efecto dependerá de los éxitos obtenidos en la tirada de Magia:\n'
           '• 2 éxitos: +1 daño.\n'
           '• 3 o más éxitos: +1 daño. Cuando se realiza un ataque con éxito y en el d20 de Ataque se obtiene más de 15, reduce 1 Nivel la armadura '
           'del objetivo en ese golpe (más de 15 en el dado, no en el Ataque total). Si el arma ya posee esta característica, este efecto no se '
           'tendrá en cuenta.\n'
           'El efecto es permanente, a menos que el encantamiento se anule o el arma se rompa. No puede encantarse un arma previamente encantada, '
           'maldita o bendecida.\n'
           'El número máximo de armas que un personaje puede mantener encantadas con este hechizo será su Sabiduría/2, redondeado hacia abajo, y '
           'nunca podrá ser mayor a su Nivel de personaje.'},
 {'nombre': 'Encantar Armadura I',
  'nivel': 4,
  'em': 'var',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el encantamiento y 5 al utilizar la armadura',
  'habilidad': [['Herrería', 5]],
  'habilidad_modo': 'o',
  'preparacion': '*',
  'texto': 'El mago debe realizar una tirada de Herrería de 2 éxitos antes de intentar el hechizo.\n'
           'El personaje encanta una pieza de armadura, mejorando su calidad y resistencia: quien la utiliza obtiene +1 a los Valores Críticos 1 y 2 '
           'a la localización de dicha armadura. Al tirar en la tabla de Daño de Armaduras, restará 3 al resultado. La EM requerida y el tiempo de '
           'preparación varían dependiendo de la pieza de armadura que se quiere encantar:\n'
           '• Casco, Protectores de brazos (el par), Protectores de piernas (el par): 10 EM, 1 día\n'
           '• Peto: 14 EM, 1 día\n'
           '• Cota de malla: 15 EM, 2 días\n'
           '• Armadura de placas: 18 EM, 3 días El número máximo de piezas de armadura que un personaje puede mantener encantadas con este hechizo '
           'serán 1 + su Sabiduría/2, redondeado hacia abajo, y nunca podrá ser mayor a su Nivel de personaje. Un par de protectores de brazo o '
           'piernas cuentan como una única pieza. Una armadura de placas completa cuenta como 3 piezas. No puede encantarse una armadura maldita o '
           'bendecida.'},
 {'nombre': 'Encantar Escudo I',
  'nivel': 4,
  'em': '12',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el encantamiento y 5 al utilizar el escudo',
  'habilidad': [['Herrería', 5]],
  'habilidad_modo': 'o',
  'preparacion': '1 día',
  'texto': 'El mago debe realizar una tirada de Herrería de 2 éxitos antes de intentar el hechizo.\n'
           'El escudo obtiene +1 Defensa extra y aumenta en 1 punto el modificador negativo a Ataques con proyectiles hacia el personaje que lo '
           'utilice. Si es un escudo de madera, obtiene +20 puntos de resistencia.\n'
           'El número máximo de escudos que un personaje puede mantener encantados con este hechizo será su Sabiduría/2, redondeado hacia abajo, y '
           'nunca podrá ser mayor a su Nivel de personaje. No puede encantarse un escudo previamente encantado, maldito o bendecido.'},
 {'nombre': 'Estado Predador II',
  'nivel': 4,
  'em': '6/h',
  'dificultad': '*',
  'disimulo': '5',
  'habilidad': [['Supervivencia', 4], ['Conocimiento sobre Animales', 4]],
  'habilidad_modo': 'y',
  'dificultad_texto': '2 (3 en ciudades muy pobladas y que el mago no conozca)',
  'texto': 'El mago debe tener un animal aliado que lo ayude a rastrear y cazar a su objetivo: el personaje obtiene +3 a chequeos de Percepción y +4 '
           'a tiradas de Supervivencia para rastrear. Si el personaje está rastreando a un objetivo que conoce, los 20 obtenidos en esas tiradas no '
           'restan éxitos (siguen contando como no-éxitos). Si el mago posee este hechizo se considera que también puede realizar Estado Predador '
           'I.'},
 {'nombre': 'Hablar con Espíritus',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '0',
  'habilidad': [['Magia Arcana', 7]],
  'habilidad_modo': 'o',
  'texto': 'El mago es capaz de comunicarse con un espíritu de la naturaleza (del bosque, de los animales, de la montaña, del lago, del océano, del '
           'viento, etc.), siempre con respeto y humildad. El diálogo será a través de símbolos o señales, y difícilmente obtendrá una respuesta de '
           'forma directa. Si la tirada de Magia es muy buena (4 o más éxitos) el espíritu podrá aparecer en una forma física. El mago podrá '
           'preguntarle algo, o pedirle algún favor menor, siempre a cambio de algo…'},
 {'nombre': 'Palabras Épicas',
  'nivel': 4,
  'em': '7',
  'dificultad': '2',
  'disimulo': '4',
  'habilidad': [['Grito de Guerra', 5], ['Voz de Comando', 5]],
  'habilidad_modo': 'o',
  'texto': 'El personaje y hasta 5 aliados en un radio de 12 metros obtienen: +1 al daño realizado en combate cuerpo a cuerpo, y al utilizar puntos '
           'de RE para au- mentar el valor de tiradas de Ataque, aumentará +2 por cada punto de RE utilizado (1 RE: +2 a la tirada de Ataque, 2 RE: '
           '+4 a la tirada de Ataque, etc.). La duración del hechizo será de tantas rondas como éxitos se obtuvieron en la tirada de Magia.'},
 {'nombre': 'Refugio Seguro',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '0 al realizarlo',
  'habilidad': [['Magia Arcana', 7]],
  'habilidad_modo': 'o',
  'texto': 'En un ritual de varios minutos, el mago dibuja un círculo rúnico de 12 metros de diámetro, con runas y símbolos mágicos en árboles y '
           'piedras. Toda persona de Fe 1 a 4 que entre en el círculo recupera instantáneamente 1d6+2 Puntos de Vida, una única vez por día.\n'
           'Toda persona dentro del círculo obtiene +2 a Chequeos de Percepción.\n'
           'Los hechizos de Magia Arcana o Blanca realizados dentro del círculo cuestan 2 puntos menos de EM, con un mínimo de 1. Todo hechizo de '
           'Magia Arcana realizado dentro del círculo tiene su Dificultad reducida en 1 punto.\n'
           'El área encantada permanecerá como tal hasta que alguna de las runas sea borrada o cambiada de lugar. Un mago puede mantener encantadas '
           'un máximo de áreas igual a la mitad de su Sabiduría, redondeada hacia abajo.'},
 {'nombre': 'Runas de Protección Arcana',
  'nivel': 4,
  'em': '14',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el ritual. Luego, el disimulo dependerá de qué tan cubiertas estén las runas.',
  'habilidad': [['Magia Arcana', 6]],
  'habilidad_modo': 'o',
  'preparacion': '10 minutos',
  'texto': 'El objetivo puede ser el propio personaje o un aliado de Fe 1 a 4. El mago realiza un ritual pintando runas azuladas sobre el cuerpo '
           '(pecho, espalda y brazos) del objetivo. Las runas pueden ser cubiertas por armadura.\n'
           'El objetivo aumenta en +2 sus Valores Críticos 1 y 2 a todas las localizaciones, y el Nivel de Armadura de cada parte del cuerpo obtiene '
           'Resistente 2 (contra daño producido por armas: Filo, Punzante o Contundente); si la armadura ya posee esta característica, este efecto '
           'no se tomará en cuenta. Si alguna parte del cuerpo no posee armadura contra algún tipo de daño (Filo, Punzante o Contundente), obtiene '
           'armadura Nivel I contra ese tipo de daño (no Resistente). El objetivo obtiene armadura Nivel I contra daño de fuego. Si el objetivo '
           'tiene Fe 1 a 3, obtiene +1 Defensa. La duración del hechizo es de 12 horas. Runas de Protección no puede realizarse junto con otras '
           'runas que cubran el cuerpo del objetivo.'},
 {'nombre': 'Runas de Sangre',
  'nivel': 4,
  'em': '14',
  'dificultad': '3',
  'disimulo': '0 al momento de realizar el ritual. Luego, el disimulo dependerá de qué tan cubiertas estén las runas.',
  'habilidad': [['Magia Arcana', 6]],
  'habilidad_modo': 'o',
  'preparacion': '10 minutos',
  'texto': 'El objetivo puede ser el propio personaje o un aliado de Fe 1 a 4. El mago realiza un ritual pintando runas con la sangre de un '
           'depredador de la zona (oso, lobo, puma, etc.) en el cuerpo y brazos del objetivo. Las runas pueden ser cubiertas por armadura.\n'
           'El objetivo obtiene +1 Ataque cuerpo a cuerpo, +1 daño en Ataques cuerpo a cuerpo, y pude repetir tiradas de Ataques cuerpo a cuerpo con '
           '2 puntos de RE.\n'
           'La duración del hechizo es de 12 horas. Runas de Sangre no pueden realizarse junto con otras runas que cubran el cuerpo del objetivo.'},
 {'nombre': 'Serenidad',
  'nivel': 4,
  'em': '8',
  'dificultad': '4',
  'disimulo': '0',
  'habilidad': [['Música', 6]],
  'habilidad_modo': 'o',
  'texto': 'Requiere una acción de preparación. Todo enemigo humano que se encuentre en un radio de 12 metros del mago debe realizar un chequeo de '
           'Coraje de 2 éxitos. Quien no lo supere dejará de combatir inmediatamente y entrará en un trance pacífico durante la duración del '
           'hechizo, consciente de su entorno; se defenderá si es atacado. Si los objetivos de Serenidad son atacados, el efecto del hechizo se '
           'termina automáticamente. Si en la tirada de Magia se obtienen 4 éxitos, los objetivos deben superar el chequeo de Coraje con 3 éxitos en '
           'lugar de 2. La Defensa Pasiva de los enemigos no se tomará en cuenta para la Dificultad del hechizo. La duración de Serenidad es de '
           'tantas rondas como éxitos se obtengan en la tirada de Magia.'},
 {'nombre': 'Trampa Rúnica I',
  'nivel': 4,
  'em': '10',
  'dificultad': '3',
  'disimulo': '0 al realizarlo; Chequeo de Percepción de 3 o 4 éxitos para detectarlo a tiempo.',
  'habilidad': [['Magia Arcana', 6]],
  'habilidad_modo': 'o',
  'preparacion': '10 minutos',
  'texto': 'El mago dibuja un círculo rúnico de 12 metros de diámetro, con símbolos escondidos en rocas, árboles y en la tierra. Toda persona '
           'diferente al mago que entre al círculo debe realizar un chequeo de Coraje de 2 éxitos, con un modificador negativo de -2. Si no lo '
           'supera quedará desorientado, sin saber a dónde se dirigía, paralizado por miedo o dudas. Durante la próxima hora obtiene -3 a todo '
           'Ataque que realice y -1 a todo chequeo de Coraje. Los personajes aliados del mago poseen +2 al chequeo de Coraje.\n'
           'Una vez superado el chequeo de Coraje, esa persona no deberá repetirlo por el resto del día, sin importar las veces que entre al área '
           'encantada. El círculo y su efecto son permanentes; se anula borrando o moviendo de lugar cualquiera de sus runas.\n'
           'Un personaje puede mantener activa una única Trampa Rúnica I por vez.'},
 {'nombre': 'Trampa Rúnica II',
  'nivel': 4,
  'em': '8',
  'dificultad': '3',
  'disimulo': '0 al realizarlo',
  'habilidad': [['Magia Arcana', 6]],
  'habilidad_modo': 'o',
  'preparacion': '5 minutos',
  'texto': 'El mago dibuja un círculo rúnico de 6 metros de diámetro, con símbolos en rocas, árboles y paredes. La primer persona diferente al mago '
           'que entre al círculo debe realizar un chequeo de Fuerza de 2 éxitos, con un modificador negativo de -2. Si no lo supera recibirá 4d6 '
           'daño mágico. Si el daño recibido es 12 o más (antes de tomar en cuenta la armadura contra daño mágico), quedará desorientado y pierde '
           'una acción de su próximo turno (en caso de iniciar combate inmediatamente). Si el chequeo de Fuerza es superado, el objetivo recibe 2d6 '
           'daño mágico.\n'
           'El encantamiento se termina una vez activado. Un personaje puede mantener activa una única Trampa Rúnica II por vez.'},
 {'nombre': 'Transformación',
  'nivel': 4,
  'em': '10',
  'dificultad': '4',
  'disimulo': '0',
  'habilidad': [['Conocimiento sobre Animales', 6]],
  'habilidad_modo': 'o',
  'texto': 'El mago es capaz de transformarse en un animal. Para realizar Transformación, el personaje debe tener un trozo del animal en el que se '
           'quiera convertir, por ejemplo la pluma de un halcón, el colmillo de un lobo, un mechón de pelo de un oso. No podrá transformarse en un '
           'animal más chico que una rata, ni más grande que un oso.\n'
           'Transformación requiere una acción de preparación. El cuerpo del mago cambia drásticamente hasta transformarse en el animal objetivo; al '
           'hacerlo, también se transforma la ropa, las armas chichas (Alcance 1) y la armadura que no sea de metal.\n'
           'El mago utilizará las características, Puntos de Vida y Habilidades del animal, pero pensará y razonará como humano. Podrá utilizar sus '
           'puntos de RE de forma habitual.\n'
           'Volver a la forma humana también requiere una acción de preparación. Para hacerlo, el mago debe realizar un chequeo de Coraje de 2 '
           'éxitos. Si lo supera, volverá instantáneamente a la forma humana. Si no lo supera, deberá gastar 8 puntos extra de EM para recuperar su '
           'forma humana. Si no posee esta EM podrá elegir entre mantener la forma animal una hora más y volver a realizar el chequeo de Coraje, o '
           'volver a su forma humana y obtener -3 a toda acción que realice durante la próxima hora.\n'
           'La duración de la transformación será la que desee el personaje, pero por cada hora que pase obtendrá -1 al chequeo de Coraje para '
           'volver a su forma humana. De cualquier manera, no podrá mantener la forma animal más de un día; si lo hace, volver a su forma humana '
           'será cada vez más difícil y peligroso… Si el mago llega a 0 Puntos de Vida durante su forma animal deberé realizar un chequeo de Fuerza '
           '+ Coraje:\n'
           '• 2 o más éxitos: vuelve a la forma humana, con los Puntos de Vida que tenía previo a la transformación.\n'
           '• 1 éxito: vuelve a la forma humana, con la mitad de los Puntos de Vida que tenía previo a la transformación.\n'
           '• Ningún éxito: comienza a perder Puntos de Sangrado manteniendo la forma animal.'},
 {'nombre': 'Versos del Atardecer',
  'nivel': 4,
  'em': '8',
  'dificultad': '2',
  'disimulo': '5',
  'habilidad': [['Música', 5]],
  'habilidad_modo': 'o',
  'texto': 'Este hechizo no puede ser realizado en combate. El mago y hasta 3 aliados obtienen +1 RE y en las próximas 8 horas podrán obtener '
           'automáticamente 2 éxitos en un único Chequeo de Característica, sin necesidad de realizar la tirada; si quieren obtener más éxitos '
           'deberán realizar la tirada correspondiente. El punto de RE se pierde a las 8 horas si no es utilizado, y no se recupera una vez '
           'gastado.'},
 {'nombre': "Bard's Song",
  'nivel': 5,
  'em': '10',
  'dificultad': '4',
  'disimulo': '5',
  'habilidad': [['Música', 7]],
  'habilidad_modo': 'o',
  'texto': 'Requiere una acción de preparación. El personaje y hasta 5 aliados en un radio de 20 metros obtienen +2 RE. Estos puntos se pierden al '
           'final de la escena si no son utilizados, y no se recuperan una vez gastados.\n'
           'Bard´s Song puede realizarse con éxito una única vez por día.'},
 {'nombre': 'Encantar Arco II',
  'nivel': 5,
  'em': '18',
  'dificultad': '5',
  'disimulo': '0 al momento de realizar el hechizo y 3 al utilizar el arma',
  'habilidad': [['Manualidades', 7]],
  'habilidad_modo': 'o',
  'preparacion': '4-5 días',
  'texto': 'El mago debe realizar una tirada de Manualidades de 3 éxitos antes de intentar el hechizo. Debe encantar un arco corto, recurvo o '
           'largo.\n'
           'El arco obtiene +1 daño, y el siguiente efecto: al realizar un ataque (antes de ver la tirada), el personaje puede gastar 5 EM y elegir '
           'uno de los siguientes efectos:\n'
           '• Si el ataque es satisfactorio, podrá repetir la tirada de daño, y quedarse con el mejor resultado.\n'
           '• Si el ataque es satisfactorio, el objetivo no podrá realizar un Traslado Completo en su próximo turno. Si hace objetivo a una criatura '
           'voladora, el golpe hará que su altura de vuelvo disminuya varios metros.\n'
           '• Si la tirada de Ataque resulta en 1 éxito, se considerará que resultó en 2 éxitos, e impactará en el cuerpo del objetivo.\n'
           'El personaje puede realizar un único efecto por turno. Si el ataque falla, igualmente perderá la EM del costo.\n'
           'No se puede encantar un arco previamente encantado, maldito o bendecido. Fe requerida para su uso: 1 a 3.\n'
           'El número máximo de arcos que un personaje puede mantener encantadas con Encantar Escudo II depende de su Sabiduría, y nunca podrá ser '
           'mayor a su Nivel de personaje:\n'
           'Sabiduría 1 a 5: 1\n'
           'Sabiduría 6-8: 2\n'
           'Sabiduría 9: 3\n'
           'Sabiduría 10: 4\n'
           'Sabiduría 11: 5'},
 {'nombre': 'Encantar Arma II',
  'nivel': 5,
  'em': '18',
  'dificultad': '5',
  'disimulo': '0 al momento de realizar el hechizo y 4 al utilizar el arma',
  'habilidad': [['Herrería', 7]],
  'habilidad_modo': 'o',
  'preparacion': '4-5 días',
  'texto': 'El arma objetivo debe estar encantada con Encantar Arma I. El mago debe realizar una tirada de Herrería de 3 éxitos antes de intentar el '
           'hechizo. Se encanta un arma cuerpo a cuerpo con uno de los siguientes efectos:\n'
           'Arma del Coraje. Al efecto de Encantar Arma I, se agrega: quien la utilice obtiene +1 Defensa al bloquear con ella y +1 a Chequeos de '
           'Coraje. Fe requerida para utilizarla: 1 a 4.\n'
           'Arma de la Venganza. Al efecto de Encantar Arma I, se agrega: una vez por escena puede sumar +1d6 daño hacia un enemigo que haya herido '
           'al personaje previamente; este daño no se considera mágico, y se sumará al total del realizado por el arma. Fe requerida para su uso: 1 '
           'a 4.\n'
           'Arma del Héroe. Al efecto de Encantar Arma I, se agrega: +1 a chequeos de Coraje, y se podrá utilizar RE para sumar daño a las tiradas '
           'con esta arma, hasta un máximo de +3 por tirada. Puede utilizarse este efecto luego de ver la tirada de daño del arma. Un ataque con la '
           'Espada del Héroe realiza 13 puntos de daño a un enemigo, ¡pero con 15 seguramente llegaría al Valor Crítico! El héroe decide gastar 2 RE '
           'para realizar 15 de daño…y esperar el destino de la Tabla de Heridas… Arma del Cazador. El mago debe tener el hechizo Detectar Criatura '
           'en su lista para lograr este encantamiento. Al efecto de Encantar Arma I, se agrega: el arma realiza +1 daño adicional contra Criaturas '
           'Fantásticas. Si quien la utiliza tiene Fe 1 a 4, podrá realizar el hechizo Detectar Criatura una vez por día, utilizando el metal del '
           'arma, sin gastar EM ni realizar ninguna tirada de Magia.\n'
           'Arma de la Misericordia. Al efecto de Encantar Arma I, se agrega: si un enemigo llega a 0 Puntos de Vida por un golpe recibido por esta '
           'arma, o una tirada en la Tabla de Heridas lo deja en Puntos de Sangrados o muerto, el personaje puede elegir que en vez de esto quede '
           'con 1 Punto de Vida y fuera de combate. Si esto sucede, el personaje obtiene +1RE. No puede ganar más de 2 de estos puntos por escena; '
           'la RE se pierde al final del día si no es utilizada, y no se recupera una vez gastada. Poder de la Naturaleza. Al efecto de Encantar '
           'Arma I, se agrega: +1 daño adicional contra animales, y todo animal aliado que se encuentre en un radio de 12 metros realizará +1 al '
           'daño en sus ataques. Este daño no se considera mágico. Si el personaje tiene Fe 1 a 3 y es practicante de la magia, podrá lanzar el '
           'hechizo Empatía Animal I como si lo tuviese en su lista, independientemente del tipo de Magia que realice.\n'
           'Espada Esmeralda. Debe encantar una Espada Corta, Espada Normal, Espada Bastarda, Cimitarra Liviana o Cimitarra Pesada. Al efecto de '
           'Encantar Arma I, se agrega: al comienzo de cada día, quien posea esta espada puede gastar 4, 6 u 8 puntos de EM para alimentarla. El '
           'arma obtiene: luego de un ataque satisfactorio su portador puede decidir realizar 1d6 daño mágico al enemigo. Este daño se realiza luego '
           'del hecho por el arma, por lo que no cuenta para la Tabla de Heridas. La cantidad de veces que puede realizar este efecto por día '
           'dependerá de la EM al cargarla: 4 EM: 1 vez, 6 EM: 2 veces, 8 EM: 3 veces. Fe requerida para su uso: 1 a 3.\n'
           'Destructora de Muros. Debe encantar un arma que realice daño Contundente. Al efecto de Encantar Arma I, se agrega: al ser bloqueada por '
           'un escudo, ese enemigo obtiene -3 a su próxima tirada de Defensa. Al realizar daño a un escudo de madera, suma +5 a dicha tirada.\n'
           'El efecto de Encantar Arma II es permanente mientras el encantamiento no se anule o el arma no se rompa. No puede encantarse un arma '
           'maldita o bendecida.\n'
           'El número máximo de armas que un personaje puede mantener encantadas con Encantar Arma II depende de su Sabiduría, y nunca podrá ser '
           'mayor a su Nivel de personaje:\n'
           'Sabiduría 1 a 5: 1\n'
           'Sabiduría 6-8: 2\n'
           'Sabiduría 9: 3\n'
           'Sabiduría 10: 4\n'
           'Sabiduría 11: 5'},
 {'nombre': 'Encantar Armadura II',
  'nivel': 5,
  'em': '18',
  'dificultad': '5',
  'disimulo': '0 al momento de realizar el hechizo y 3 al momento de utilizar la armadura',
  'habilidad': [['Herrería', 7]],
  'habilidad_modo': 'o',
  'preparacion': '3-4 días',
  'texto': 'La pieza de armadura objetivo debe estar encantada con Encantar Armadura I. El mago debe realizar una tirada de Herrería de 3 éxitos '
           'antes de intentar el hechizo. La pieza de armadura encantada obtiene uno de los siguientes efecto, a elección del mago:\n'
           'Casco del Liderazgo. Debe encantar un Casco de Metal, Miniyelmo o Yelmo. Al efecto de Encantar Armadura I, se agrega: +2 a tiradas de '
           'Voz de Comando, y los 20 obtenidos en dichas tiradas no restan éxitos (siguen contando como no-éxitos). Una vez por día puede realizarse '
           'Estrategia de Combate o Grito de Valor (habilidades de Voz de Comando) sin necesidad de gastar acción de combate, pero debe ser hecho en '
           'el turno del personaje. Fe requerida para su uso: 1 a 4.\n'
           'Casco del Terror. Debe encantar un Casco de Metal, Miniyelmo o Yelmo. Al efecto de Encantar Armadura I, se agrega: +2 a tiradas de '
           'Intimidar. Una vez por día, quien utiliza el casco puede gastar 1 RE y 1 acción para intentar intimidar a sus enemigos en combate: todo '
           'enemigo humano en un radio de 6 metros deberá superar un chequeo de Coraje de 3 éxitos. Quien no lo supere obtiene -3 a todo ataque '
           'cuerpo a cuerpo que realice hacia el personaje por el resto de la escena. Un objetivo que haya fallado la tirada puede gastar acciones '
           'de su turno en repetirla. Fe requerida para su uso: 1 a 4.\n'
           'Casco de Visión Arcana. Debe encantar un Casco de Metal. Al efecto de Encantar Armadura I, se agrega: quien utilice este caso estará '
           'atento en todo momento, con sus sentidos agudizados de forma sobrenatural para detectar amenazas; los enemigos que lo ataquen nunca '
           'obtendrán bonificadores por ataques por sorpresa. Una vez por día el personaje puede obtener 2 éxitos en un Chequeo de Percepción que '
           'haya resultado en 1 éxito. Fe requerida para su uso: 1 a 3.\n'
           'Brazaletes de Arquería. Debe encantar un par de Protectores de Brazos de Cuero o Metal. Al efecto de Encantar Armadura I, se agrega: una '
           'vez por escena (y hasta 3 veces por día) quien lo utilice puede gastar 1RE para repetir una tirada de Ataque con arco o ballesta, '
           'quedándose con el segundo resultado. Fe requerida para su uso: 1 a 4.\n'
           'Brazaletes de la Magia. Debe encantar un par de Protectores de Brazos de Cuero o Metal. Al efecto de Encantar Armadura I, se agrega: si '
           'una tirada de cualquier tipo de Magia no es satisfactoria, no consume EM al mago; este efecto puede utilizarse una única vez por día, y '
           'la pérdida de EM prevenida no pude superar los 8 puntos.\n'
           'Guantelete de la Hechicería. Debe encantar un par de Protectores de Brazos de Cuero. Al efecto de Encantar Armadura I, se agrega: al '
           'inicio de cada día, su portador puede cargar el guantelete con un hechizo de su lista de hasta Nivel 3; la descripción de hechizo no '
           'puede tener a un enemigo como un objetivo. Una vez durante ese día, el personaje puede gastar 1 RE y realizar dicho hechizo sin la '
           'tirada de Magia, y se considerará que obtiene 2 éxitos. La EM, Descripción y Disimulo del hechizo no cambian.\n'
           'Escamas de Dragón. El mago encantará un Peto de Cuero y Metal, un Peto de Metal o el peto de una Armadura de Placas, utilizando una '
           'escama de dragón; el efecto conseguido dependerá de la especie del dragón del cual utilice la escama: Al efecto de Encantar Armadura I, '
           'se agrega:\n'
           'Dragón de Agua: +1 Reacción. Una vez por día puede gastar 1 RE para anular hasta 3 puntos de penalización para nadar otorgado por '
           'armaduras.\n'
           'Dragón de Tierra: el peto obtiene Resistente-2 contra daño Filo, Punzante y Contundente. Una vez por día puede gastar 1RE para anular '
           'una tirada en la Tabla de Heridas de un ataque dirigido al cuerpo.\n'
           'Dragón Cuellodorado: protección Nivel I contra daño mágico. Una vez por día puede gastar 1RE para obtener protección Nivel III contra '
           'daño mágico, por una ronda.\n'
           'Dragón de Fuego: protección Nivel I contra daño de fuego. Una vez por día puede gastar 1RE para obtener Protección Nivel III contra daño '
           'de fuego, por una ronda.\n'
           'Un peto encantado con Escamas de Dragón puede ser utilizado por cualquier persona, pero la habilidad que se activa con RE puede ser '
           'utilizada con Fe 1 a 4.\n'
           'Armadura de Piedra. Puede encantar cualquier pieza de metal. Al afecto de Encantar Armadura I, se agrega: +2 adicional al Valor Crítico '
           '2 a dicha localización. La pieza encantada obtiene la característica Resistente 3 contra un tipo de daño a elección (Filo, Punzante o '
           'Contundente). Si la armadura ya posee la característica Resistente, este efecto del encantamiento no se tomará en cuenta. Una armadura '
           'de placas no cuenta como una pieza única, sino como cada una de sus piezas por separado.\n'
           'Velocidad del Viento. Debe encantar un par de Protectores de Piernas de Cuero o Metal. Al efecto de Encantar Armadura I se agrega: +1 a '
           'tiradas de Atletismo. Una vez por escena, el personaje puede gastar 1 RE para obtener 1 acción extra en su turno, sólo para trasladarse. '
           'Fe requerida para su uso: 1 a 4.\n'
           'Armadura de Protección Arcana. Debe encantar un peto de cuero o de cuero y metal. Al recibir daño al cuerpo de un ataque proveniente de '
           'un arma, el personaje que lo utiliza puede gastar 1RE para tirar 1d6, y restará su resultado al daño recibido, luego de contar la '
           'protección de la armadura. Puede utilizar este efecto una única vez por ataque, y hasta 3 veces por escena.\n'
           'El efecto de Encantar Armadura II es permanente mientras el encantamiento no se anule o la pieza de armadura no se rompa. No puede '
           'encantarse una armadura maldita o bendecida.\n'
           'El número máximo de piezas que un personaje puede mantener encantadas con Encantar Armadura II depende de su Sabiduría, y nunca podrá '
           'ser mayor a su Nivel de personaje:\n'
           'Sabiduría 1 a 5: 1\n'
           'Sabiduría 6-8: 2\n'
           'Sabiduría 9: 3\n'
           'Sabiduría 10: 4\n'
           'Sabiduría 11: 5'},
 {'nombre': 'Encantar Escudo II',
  'nivel': 5,
  'em': '18',
  'dificultad': '4',
  'disimulo': '0 al momento de realizar el hechizo y 3 al momento de utilizar el escudo',
  'habilidad': [['Herrería', 7]],
  'habilidad_modo': 'o',
  'preparacion': '2 días',
  'texto': 'El personaje debe realizar una tirada de Herrería de 3 éxitos antes de intentar el hechizo. Debe encantar un escudo de metal.\n'
           'El escudo obtiene +1 Defensa extra. Si su portador está en Posición Defensiva, obtiene armadura Nivel III contra daño producido por '
           'fuego. Esta protección no se tomará en cuenta si el fuego es masivo y rodea por completo al personaje. No se puede encantar un escudo '
           'previamente encantado, maldito o bendecido.\n'
           'Su portador no puede tener Fe 5, a menos que supere un chequeo de Coraje de 2 éxitos.\n'
           'El número máximo de escudos que un personaje puede mantener encantadas con Encantar Escudo II depende de su Sabiduría, y nunca podrá ser '
           'mayor a su Nivel de personaje:\n'
           'Sabiduría 1 a 5: 1\n'
           'Sabiduría 6-8: 2\n'
           'Sabiduría 9: 3\n'
           'Sabiduría 10: 4\n'
           'Sabiduría 11: 5'},
 {'nombre': 'Miedo Primal',
  'nivel': 5,
  'em': '8',
  'dificultad': '3',
  'disimulo': 'al realizar el hechizo en el animal: 2; al morder al objetivo: 5',
  'habilidad': [['Conocimiento sobre Animales', 7]],
  'habilidad_modo': 'o',
  'texto': 'Maldición. Dificultad para Detectar: 6. Dificultad para Anular: 3.\n'
           'El mago realiza un ritual de minutos de duración sobre un animal depredador (perro, lobo, oso o similar). La próxima vez que ese animal '
           'muerda a un humano, éste deberá superar un chequeo de Coraje de 3 éxitos. De no hacerlo, comenzará el efecto de la maldición. El '
           'objetivo obtiene -3 a todo Ataque que realice si el animal que lo mordió se encuentra cerca. El objetivo sentirá un miedo inhumano al '
           'caer la noche, donde sombras, aullidos y ojos animales lo acecharán en la oscuridad: no recuperará Puntos de Vida al descansar durante '
           'la noche, y obtiene -1 Coraje durante las noches.\n'
           'El animal que transmite Miedo Primal solo puede pasar la maldición al primer objetivo humano que muerda. Mientras Miedo Primal esté '
           'activo en un objetivo, este no podrá ser objetivo nuevamente del hechizo. La Defensa Pasiva del objetivo no se toma en cuenta al '
           'realizar Miedo Primal.'},
 {'nombre': 'Gloria Perpetua',
  'nivel': 5,
  'em': '10',
  'dificultad': '4',
  'disimulo': '3',
  'habilidad': [['Grito de Guerra', 7], ['Voz de Comando', 7]],
  'habilidad_modo': 'o',
  'texto': 'Requiere una acción de preparación. El mago y hasta 5 aliados en un radio de 20 metros no tirarán en la Tabla de Heridas al recibir '
           'golpes que alcancen los Valores Críticos a cualquier localización, por tantas rondas como éxitos se obtuvieron en la tirada de Magia. '
           'Cada objetivo obtiene +3 a la próxima tirada de Ataque que realice.'}]

CLASES_MAGO = [{'id': 'cauteloso',
  'nombre': 'Cauteloso',
  'tipos': ['blanca', 'negra', 'arcana'],
  'descripcion': 'El Disimulo de todos tus hechizos aumenta en 1 (los de 0 siguen siendo visibles). Con 1 RE, quien te detectó repite el chequeo de '
                 'Percepción con -3.',
  'gratis': {'blanca': ['Detectar', 'Encantar Libro I'], 'negra': ['Detectar', 'Encantar Libro I']},
  'elegir': {'arcana': ['Detectar Magia', 'Detectar']}},
 {'id': 'manipulador',
  'nombre': 'Manipulador de Esencia',
  'tipos': ['blanca', 'negra', 'arcana'],
  'descripcion': 'Al lanzar un hechizo podés bajar 1 la Dificultad por cada 2 EM extra (máx. 3), o bajar 2 la EM por cada punto extra de Dificultad '
                 '(máx. 6 EM; costo mínimo 1). Con 4 EM extra sumás +1d6 al daño de un hechizo exitoso.'},
 {'id': 'veterano',
  'nombre': 'Veterano',
  'tipos': ['blanca', 'negra', 'arcana'],
  'em_carac': 'Sabiduría',
  'descripcion': '+Sabiduría/2 a la EM. Con 1 RE anulás una tirada de Efectos Adversos. Una vez por partida, 1 RE baja 4 la Dificultad de un '
                 'hechizo. Cada día elegís un hechizo de Nivel 4 o menor y repetís gratis una tirada.'},
 {'id': 'caotico',
  'nombre': 'Caótico',
  'tipos': ['blanca', 'negra'],
  'descripcion': 'Cada 1 en una tirada de Magia activa la tabla de efectos favorables; cada 20, la de Efectos Adversos. Con 1 RE evitás tirar en la '
                 'adversa (el costo sube 1 por cada vez en el día).'},
 {'id': 'battle_mage',
  'nombre': 'Battle Mage',
  'tipos': ['blanca', 'negra', 'arcana'],
  'em_carac': 'Coraje',
  'descripcion': '+Coraje/2 a la EM. Al usar el turno completo en un hechizo con preparación, 1 RE da una acción extra. Con 1 RE evitás perder la '
                 'preparación al recibir daño.',
  'elegir': {'blanca': ['Combate Místico', 'Poder de la Esencia'],
             'negra': ['Combate Místico', 'Poder de la Esencia'],
             'arcana': ['Combate Místico', 'Poder de la Esencia']},
  'propios': [{'nombre': 'Combate Místico',
               'nivel': 3,
               'em': '5',
               'dificultad': '-',
               'disimulo': '5',
               'texto': 'El mago obtiene +2 RE por una escena. Puede utilizar esa RE en tiradas de Ataque, Defensa y repetir o anular tiradas en la '
                        'Tabla de Heridas. Combate Místico puede ser realizado con éxito una única vez por escena.'},
              {'nombre': 'Poder de la Esencia',
               'nivel': 3,
               'em': '5',
               'dificultad': '1',
               'disimulo': '4',
               'texto': 'El mago puede sumar +1d6 daño en un ataque cuerpo a cuerpo realizado en esa escena. Puede decidir su uso luego de ver la '
                        'tirada de Defensa del enemigo pero antes de la tirada de daño. Este daño no cuenta como mágico y se suma al total del daño '
                        'realizado por el arma.\n'
                        'El efecto de Poder de la Esencia puede ser utilizado una única vez en la duración del hechizo, y éste se termina cuando eso '
                        'suceda.'}]},
 {'id': 'protector',
  'nombre': 'Protector de la Luz',
  'tipos': ['blanca'],
  'descripcion': 'Ganás automáticamente la Reacción Enfrentada de Protección I perdiendo la siguiente acción. Mitad de Dificultad en Protección I y '
                 'II, Redirigir y Protección contra la Oscuridad. +2 Defensa Pasiva contra Magia Negra.',
  'gratis': {'blanca': ['Protección I']}},
 {'id': 'mago_sangre',
  'nombre': 'Mago de Sangre',
  'tipos': ['negra'],
  'descripcion': 'Cada Punto de Vida que te quitás baja 1 la EM de un hechizo (máx. 5). Al afectar a un enemigo podés tirar 1d6: le hacés ese daño '
                 'mágico y perdés lo mismo.',
  'gratis': {'negra': ['Poder Sangriento']},
  'propios': [{'nombre': 'Poder Sangriento',
               'nivel': 3,
               'em': '5',
               'dificultad': '1',
               'disimulo': '3',
               'texto': 'El personaje se realiza un corte y pierde 1d6 Puntos de Vida. Obtiene un modificador positivo igual a dicho valor (1 Punto '
                        'de Vida = +1, 2 Puntos de Vida= +2, etc.) para utilizar en una única tirada de habilidad, Ataque, Defensa o chequeo de '
                        'Característica durante esa escena. Debe declarar el uso del modificador antes de ver el resultado de la tirada que va a '
                        'afectar. Poder Sangriento puede ser utilizado con éxito una única vez por escena.'}]},
 {'id': 'feral',
  'nombre': 'Feral',
  'tipos': ['arcana'],
  'descripcion': 'Mitad de Dificultad en los hechizos basados en Conocimiento sobre Animales. Vínculo Animal con una criatura controlada por largo '
                 'tiempo.',
  'gratis': {'arcana': ['Espíritu Animal']}},
 {'id': 'runico',
  'nombre': 'Rúnico',
  'tipos': ['arcana'],
  'descripcion': 'Mitad de Dificultad en encantamientos, refugios, runas y trampas rúnicas. +1 pieza encantada a la vez.',
  'gratis': {'arcana': ['Tótem Rúnico']},
  'propios': [{'nombre': 'Tótem Rúnico',
               'nivel': 4,
               'em': '8',
               'dificultad': '2',
               'disimulo': '2 al encantar, 5 al usarlo',
               'habilidad': [['Manualidades', 5]],
               'habilidad_modo': 'o',
               'texto': 'Encantamiento. Dificultad para Detectar: 8. Dificultad para Anular: 5 (también se anula rompiendo el objeto).\n'
                        'El mago encanta un objeto, en el que dibuja una pequeña runa. Puede ser un arma, un instrumento, un pedazo de madera o '
                        'piedra, un collar, etc. Al momento de realizar el encantamiento deberá elegir su efecto, y éste se mantendrá hasta que '
                        'Tótem Rúnico sea anulado o el objeto roto:\n'
                        '• Tótem de la Suerte: +1 RE durante una escena. Este efecto puede ser utilizado una única vez por día.\n'
                        '• Tótem de la Magia: una vez por día puede disminuir 3 puntos la Dificultad de un hechizo.\n'
                        '• Tótem de Combate: una vez por día obtiene +3 a una tirada de Ataque o Defensa (una u otra). Puede decidir su uso luego de '
                        'ver la tirada que quiere afectar.\n'
                        '• Tótem de la Naturaleza: una vez por día puede repetir una tirada de Conocimiento Animal, Supervivencia o Hierbas y '
                        'Pociones (una sola a elección), y quedarse con el segundo resultado.\n'
                        '• Tótem de la Vida: una vez por día puede repetir una tirada en la Tabla de Heridas sin gastar RE, quedándose con el mejor '
                        'resultado. En lugar de esto, pude gastar 1RE para anular dicha tirada.\n'
                        '• Tótem de la Labia: una vez por día puede repetir una tirada de Comercio, Elocuencia o Etiqueta (una sola a elección) y '
                        'quedarse con el segundo resultado.\n'
                        '• Tótem del Coraje: una vez por día puede repetir un chequeo de Coraje, quedándose con el segundo resultado.\n'
                        'Utilizar el efecto del Tótem no gasta acciones del turno del personaje.\n'
                        'Un personaje puede mantener encantado un solo objeto por vez. Los efectos del objeto solo afectan al personaje que lo '
                        'encantó.\n'
                        'La EM máxima del personaje disminuye en 4 puntos mientras Tótem Rúnico se encuentre activo. El personaje debe estar tocando '
                        'el objeto (o guardado, pero en contacto con su cuerpo) para poder utilizar su efecto.'}]},
 {'id': 'bardo_arcano',
  'nombre': 'Bardo Arcano',
  'tipos': ['arcana'],
  'em_carac': 'Apariencia',
  'descripcion': '+Apariencia/2 a la EM. Con Música 5+, una vez por día das +3 a una tirada propia o de un aliado. Mitad de Dificultad en los '
                 'hechizos de canto y palabras.'}]

# Explicación de cada religión y dios para el paso 1 (manual, págs. 149 a 155).
# "magia": qué piensan sus fieles de la magia.
RELIGIONES_INFO = {
    "Dios Único": {"rasgo": "la iglesia más fuerte", "texto": "La religión más fuerte del continente, con más de 1700 años. Sus fieles adoran a un solo dios, guiados por santos como San Jormath y Santa Santherin. Su enemigo es Demonis, una entidad del mal.",
                   "magia": "La condena toda. La Inquisición persigue a los magos, sobre todo a los de Magia Negra."},
    "Dios Blanco": {"rasgo": "paz y conocimiento", "texto": "La trajeron los athrians de tierras lejanas. Su dios es pacífico y bondadoso: pide ayudar al prójimo y estudiar siempre, y promete la vida eterna del espíritu a quien obra bien.",
                    "magia": "No la acepta, pero rara vez recurre a la violencia contra los magos."},
    "Dioses de Snoteikan": {"rasgo": "guerra y honor", "texto": "Sin libro sagrado ni reglas escritas: se transmite de palabra. Los snoteikanos honran a sus dioses combatiendo, y quien muere luchando bien queda para siempre como una estrella.",
                            "magia": "Respetan la Arcana y la Blanca, de lejos. La Negra se persigue."},
    "Dioses de Gemiland": {"rasgo": "equilibrio y naturaleza", "texto": "Tres entidades milenarias en equilibrio: el día, la noche y la tierra. Sus fieles respetan mucho la naturaleza y el ciclo del alma, que vuelve a la tierra después de la muerte.",
                           "magia": "Algunos la aceptan, sobre todo la Arcana; muchos la temen y la combaten."},
    "Dioses de Ceotenth": {"rasgo": "los antiguos dioses", "texto": "Los primeros dioses de la Isla de la Niebla, parecidos en espíritu a los de Gemiland. El avance del Dios Único los fue dejando en el olvido, y eso trae conflictos en la isla.",
                           "magia": "Muchos aceptan un uso limitado, sobre todo de la Arcana. La Negra es un insulto a los dioses."},
    "Dioses del Este": {"rasgo": "oscuros y olvidados", "texto": "Los adoraron pueblos enteros y hoy casi no se recuerdan sus nombres. Son temidos, pero todavía hay quienes los invocan. Cada uno tiene su propio culto."},
}

DIOSES_INFO = {
    "Blodgur":   {"rasgo": "la guerra", "texto": "El Dios Rojo, entidad suprema del norte. Mira cada combate desde su montura, el lobo gigante Ulfkjemperth, y juzga el valor de quienes pelean."},
    "Aerys":     {"rasgo": "el hogar y los caídos", "texto": "Esposa de Blodgur. Lleva al firmamento el alma de quienes murieron luchando bien, cuida de la familia y el hogar, y acompaña a los que mueren fuera del combate."},
    "Holtreinn": {"rasgo": "el mar y las tormentas", "texto": "Dios del mar y las tormentas."},
    "Veidimar":  {"rasgo": "la caza", "texto": "Diosa de la caza y la comida."},
    "Iverna":    {"rasgo": "la tierra", "texto": "La esencia de la tierra, los lagos, la montaña, los animales y el bosque. Así como da, quita: brinda refugio, alimento y protección, y también devuelve a la tierra el alma de los muertos."},
    "Yogf":      {"rasgo": "el día", "texto": "El día. Si alguien muere con luz, Yogf vigila su alma hasta que llega la noche."},
    "Mielath":   {"rasgo": "la noche", "texto": "La noche. Recibe el alma de quienes murieron de día y la conduce hasta los brazos de Iverna."},
    "Mathaire":  {"rasgo": "la naturaleza", "texto": "La Diosa Madre: la vida y la muerte, la tierra, los ríos, la caza y los animales. Recibe a sus creyentes al morir para que vivan con ella en el viento, los ríos y los árboles. Se la representa rodeada de animales salvajes, con un bastón de roble."},
    "Lightvan":  {"rasgo": "el día y la justicia", "texto": "Dios del día, de la vida y de la justicia."},
    "Oiche":     {"rasgo": "la noche y la protección", "texto": "Diosa de la noche y la protección."},
    "Slainrath": {"rasgo": "la música y la suerte", "texto": "Pareja de Mathaire. Dios de las festividades, la abundancia, la suerte, la fertilidad y la música."},
    "Ors":       {"rasgo": "la montaña", "texto": "El espíritu de las montañas, invocado por clanes de Montañeses y Gragdaraz. Protege a quien entiende la fuerza de la montaña y descarga su ira sobre quien no la respeta."},
    "Gijnin":    {"rasgo": "el viento", "texto": "Diosa del viento, adorada por guerreros y guerreras de las planicies del Este. Se la representa como una guerrera alta de largos cabellos negros, con su lanza Sivea y sus halcones Xioth y Beltrith."},
    "Gargavvan": {"rasgo": "la vida y la muerte", "texto": "Un ser altísimo de rostro inexpresivo, con una calavera en una mano y una daga ondulada en la otra. Para sus fieles la muerte es un paso más, y la honran sin miedo. Muchos le temen, porque se lo asocia a rituales oscuros."},
    "Hugrr":     {"rasgo": "la sangre y el combate", "texto": "Dios sangriento de las montañas, adorado por muchos guerreros. A sus creyentes se los teme en el campo de batalla por su salvajismo."},
    "Multure":   {"rasgo": "las pesadillas y el miedo", "texto": "Dios de los sueños y las pesadillas, la noche, el infortunio y el miedo. Se lo representa montado en un enorme dragón negro, o como el propio dragón. Sus pocos fieles suelen ser perseguidos como brujos."},
    "Valathea":  {"rasgo": "la protección y el comercio", "texto": "Diosa de la protección, la suerte, el comercio y la abundancia. Se la representa como una mujer muy bella, de pelo plateado y mirada hipnotizante."},
}


# ── DESCRIPCIONES DE LAS ESPECIALIZACIONES (manual de agosto de 2023) ─────────
# Para el anexo de la hoja. Las de armas sirven para cualquier tipo de arma; las demás van por habilidad.
_ESPEC_ARMAS = {
    'Agresivo': 'Al comienzo de su turno puede obtener +1 a todo Ataque y -1 a toda Defensa hasta el inicio de su próximo turno. Bajo este efecto puede repetir tiradas de Ataque con 1 punto de RE, una única vez por enemigo.',
    'Arma en especial': 'Se especializa en un arma en particular (espada bastarda, arco largo, daga, kukri, etc.) y hace +1 de daño con ella. Si elige un Arma Exótica, puede usar sus Habilidades Especiales, además del modificador de daño. Esta Especialización solo funciona con esa arma.',
    'Berseker': 'Se activa cuando el personaje tiene la mitad o menos de sus Puntos de Vida: +3 a tiradas de Ataque cuerpo a cuerpo y +1 al daño cuerpo a cuerpo. En este estado, los 20 en los chequeos de Coraje no restan éxitos, y puede repetir tiradas en la Tabla de Heridas con 1 RE (con Hard to Kill, puede anularlas con 1 RE antes de ver el resultado).\n'
                'Si llega a 0 Puntos de Vida por una herida en combate, puede gastar 1 RE para seguir combatiendo un turno más: todo el daño que reciba se resta de sus Puntos de Sangrado (si llegan a 0, muere). Al terminar su siguiente turno cae inconsciente y sigue perdiendo Puntos de Sangrado de forma habitual. Si recupera Puntos de Vida y supera la mitad del total, la Especialización se desactiva.',
    'Dedicado': 'Obtiene una maestría adicional de 3 Puntos de Maestrías para su tipo de arma, sin superar el máximo de maestrías permitidas.\n'
                'Al inicio de cada día puede entrenar media hora y hacer un chequeo de la habilidad del arma (3d20): con 3 o más éxitos obtiene +1 RE, solo para Ataque, Defensa o activar maestrías con esa arma. Si no lo usa, se pierde al final del día.',
    'Defensivo': 'Al comienzo de su turno puede obtener +1 a toda Defensa y -1 a todo Ataque hasta el inicio de su próximo turno. Bajo este efecto puede repetir tiradas de Defensa con 1 punto de RE, una única vez por enemigo.',
    'Instinto': '+1 a Reacción. Una vez por día puede obtener 15 en el d20 de Reacción sin tirarlo; si quiere más de 15 debe tirar, y se queda con lo que salga.',
    'Paciente': 'Por cada turno completo (las dos acciones) que pase sin atacar, estudiando a un oponente, obtiene +3 al Ataque y +2 al daño en su próximo ataque a ese objetivo, hasta un máximo de 2 turnos (+6 y +4). Si es herido durante la espera pierde lo acumulado, salvo que gaste 1 RE.',
    'Talentoso': 'El nivel del arma se compra con la Tabla 2 de Creación de Personaje, al crear el personaje y al subirlo con Puntos de Experiencia.\n'
                 'Con 1 RE puede usar, durante una escena, otra arma al mismo nivel que esta (sin maestrías con la nueva arma).',
    'Veterano': 'Al comienzo de cada día elige un arma: ese día repite una tirada de daño con ella sin gastar RE y se queda con el mejor resultado. Además, hasta 3 veces por día puede gastar 1 RE para repetir cualquier tirada de daño con armas, quedándose con el segundo resultado.',
}

ESPECIALIZACIONES_INFO = {
    **{arma: _ESPEC_ARMAS for arma in ['Arcos y Ballestas', 'Armas Arrojadizas', 'Armas de Asta',
        'Armas de Filo de una Mano', 'Armas Pesadas de una Mano', 'Armas Pesadas de dos Manos',
        'Combate sin Armas', 'Escudos']},
    'Atletismo': {
        'Acrobacias': '+2 en tiradas para vueltas, acrobacias, equilibrio, saltos, etc.',
        'Combate': '+2 en tiradas para la maniobra Acortar Distancia. Una vez por escena puede hacerla sin tirar Atletismo.',
        'Correr': '+2 en tiradas para correr, en carreras cortas o de resistencia. Usando todo el turno para correr, se mueve 3 traslados (18 metros) sin tirar Atletismo.',
        'Malabarismo': 'El manual la nombra en la tabla de habilidades, pero no la describe. A criterio del director de juego.',
        'Nadar': '+2 en tiradas para nadar.',
        'Trepar': '+2 en tiradas para trepar.',
    },
    'Cetrería': {
        'Animal en especial': 'Elige un ave (Cernícalo Común, Azor, Halcón Peregrino, Búho, Cuervo o Águila): +1 a tiradas de Cetrería con ella, los 20 no restan éxitos y puede usar su Vínculo con Cetrero/a. No necesita tirar Cetrería para darle una Orden Simple, aunque gasta la acción.',
    },
    'Conocimiento sobre Animales': {
        'Conocimiento': '+2 en tiradas con Sabiduría sobre conocimiento de animales.',
        'Empatía Animal': '+2 al intentar acercarse o hacer contacto con un animal desconocido. Amaestrar un animal le resulta más fácil y rápido.',
        'Manejo Animal - Agresividad': 'No tira Conocimiento sobre Animales para dar una Orden Simple en combate (gasta la acción), y una Orden Compleja de ataque necesita 2 éxitos en lugar de 3. +1 a Intimidar con el animal cerca. Con 1 RE: +1 a Ataques cuerpo a cuerpo durante una escena, con el animal cerca ayudándolo (el animal no ataca por separado).',
        'Manejo Animal - Guardián': 'El animal ataca sin orden al primer enemigo que lo ataque a él o al personaje, y sigue con ese objetivo hasta nueva orden. No tira para dar una Orden Simple en combate (gasta la acción). +1 a Chequeos de Coraje con el animal cerca. Con 1 RE: +1 a Defensa cuerpo a cuerpo y -1 al Ataque con proyectiles contra él durante una escena (el animal no ataca por separado).',
        'Manejo Animal - Inteligencia': 'Dar una Orden Simple no requiere tirada, y una Orden Compleja necesita 2 éxitos en lugar de 3. +1 a Conocimiento sobre Animales para dar órdenes a su animal y +1 a Reacción con el animal cerca. Puede usar sus puntos de RE en tiradas del animal.',
    },
    'Conocimiento Religioso': {
        'Creyente': '+2 a tiradas sobre la religión del personaje.',
        'Estudioso': '+2 a tiradas sobre religiones ajenas.',
        'Historia': '+2 a tiradas para recordar datos sobre cacería de brujas, órdenes religiosas, cruzadas y personajes famosos de la religión.',
    },
    'Elocuencia': {
        'Cautivador': '+2 a tiradas de Convencer, y puede hacerlo con Apariencia.',
        'Manipulación': '+2 a tiradas de Mentir, y puede hacerlo con Inteligencia.',
        'Psicología': 'Tiene la habilidad Psicología al mismo nivel que Elocuencia, y +1 a tiradas para detectar mentiras.',
        'Seducción': '+2 a tiradas de Seducir.',
    },
    'Grito de Guerra': {
        'Intimidante': 'En lugar del efecto normal, puede usar Grito de Guerra para intimidar: los enemigos a 12 metros o menos hacen un chequeo de Coraje enfrentado. Si gana o empata, tienen -3 a ataques cuerpo a cuerpo contra él y sus aliados por tantas rondas como éxitos. No puede repetirse mientras dure alguno de los dos efectos.',
        'Valor Interno': 'Si la tirada de Grito de Guerra da 1 éxito, igual obtiene el efecto de la habilidad, por 1 ronda.',
        'Voz de Valor': 'Al obtener el efecto normal de Grito de Guerra, un objetivo a elección puede repetir un Chequeo de Coraje fallado en esa escena.',
    },
    'Herrería': {
        'Armaduras': '+2 a tiradas para trabajar en armaduras y escudos.',
        'Armas': '+2 a tiradas para trabajar en espadas, hachas, lanzas, etc.',
        'Calidad': 'Puede reparar armaduras que para muchos herreros serían imposibles. Toda armadura hecha por completo con esta especialización tiene -4 a las tiradas de daño a la armadura.',
        'Velocidad': 'Trabaja más rápido que un herrero promedio, según las condiciones y el material.',
    },
    'Comercio': {
        'Grandes Negocios': '+2 en tiradas para manejar grandes números, sin importar el producto. +1 para estimar el precio de cualquier objeto.',
        'Producto en especial': '+2 en tiradas para negociar con el producto elegido (armas, alimentos, telas, etc.) y +2 para estimar el precio de esos objetos.',
        'Regateo': '+2 en tiradas para obtener el mejor precio posible. +1 para estimar el precio de cualquier objeto.',
    },
    'Conocimiento Marcial': {
        'Conocimiento': '+2 a tiradas con Sabiduría sobre tácticas, batallas famosas o estilos de combate de distintos ejércitos.',
        'Estilo de Combate': 'Elige un tipo de arma (Asta, Combate sin Armas, Escudos, Filo de una Mano, Pesadas de una o de dos Manos). Cuerpo a cuerpo contra un enemigo que la use, obtiene +3 en una tirada de Ataque y +3 en una de Defensa, una vez cada una por enemigo y por escena, decidido antes de ver la tirada.',
        'Rapidez Mental': '+2 a tiradas con Inteligencia para valorar rápido una situación. Una vez por día puede usar Conocimiento Marcial sin gastar acción de combate (en su turno).',
    },
    'Idioma': {
        'Facilidad': 'Tiene otro idioma en nivel 4, además del elegido con la habilidad.',
        'Segunda Lengua': 'Al hablar un idioma que no es de su pueblo, no se le nota el acento extranjero.',
    },
    'Juego': {
        'Desconfiado': '-2 a las tiradas de los oponentes que le hacen trampa.',
        'Ingenio': '+1 a tiradas en juegos de estrategia o acertijos.',
        'Trampa': '+1 adicional al hacer trampa. Solo lo descubren si saca éxitos negativos.',
    },
    'Historias y Leyendas': {
        'Batallas': '+2 a tiradas para recordar datos de batallas antiguas, de cualquier reino.',
        'Detalles': '+2 para recordar detalles mínimos que la mayoría olvidaría: una fecha, un nombre, un lugar.',
        'Narrar': '+2 a tiradas para contar una historia o leyenda.',
        'Reino': '+2 a tiradas para recordar datos históricos del reino elegido.',
        'Religión': '+2 a tiradas para recordar datos sobre cacería de brujas y hechiceros, órdenes religiosas, etc.',
        'Tema': '+2 a tiradas sobre un tema a elección (un reino, dragones, magos, etc.).',
    },
    'Leer y Escribir': {
        'Búsqueda profunda': '+2 en tiradas para buscar información, tomándose todo el tiempo necesario.',
        'Estilo': '+2 en un estilo en particular (prosa, verso, etc.).',
        'Lector Rápido': '+2 en tiradas para buscar información rápido, pasando por alto algunos detalles.',
        'Memorizar': '+2 en tiradas para memorizar, subir una habilidad de conocimiento leyendo, aprender un hechizo, etc.',
    },
    'Manualidades': {
        'Manualidad en especial': 'Elige una manualidad (Dibujo, Carpintería, Orfebrería, Tejer, etc.): +1 a las tiradas con ella y -1 con las demás.',
    },
    'Medicina': {
        'Estudioso': '+2 a tiradas sobre conocimiento teórico de enfermedades, tratamientos, heridas, diagnósticos, etc.',
        'Medicina': '+2 a tiradas con Sabiduría para recuperar Puntos de Vida fuera del combate.',
        'Primeros Auxilios': '+2 a tiradas con Inteligencia para recuperar Puntos de Sangrado durante el combate.',
        'Toque Curador': 'Con Medicina (Sabiduría) y al menos 2 éxitos, el objetivo recupera 1d6+2 Puntos de Vida en el momento. En combate gasta una acción, el objetivo debe estar al lado y no recupera luego lo habitual de Medicina; fuera de combate sí lo recupera tras el descanso. Una vez por día por persona.',
    },
    'Montar': {
        'Acrobacias': '+2 en tiradas para saltos, pararse sobre la montura, etc.',
        'Combate': '+2 en tiradas en el campo de batalla.',
        'Conducir': '+2 en tiradas para guiar carros tirados por caballos o animales parecidos.',
        'Velocidad': '+2 en tiradas para alcanzar la mayor velocidad posible.',
        'Vínculo Animal': 'Obtiene habilidades nuevas según su caballo (capítulo Animales, Criaturas Fantásticas y Dragones), si lo amaestró él o pasó bastante tiempo con él. El director puede permitirle empezar con un caballo común o pagarlo más barato.',
    },
    'Música': {
        'Bardo de Guerra': '+1 a tiradas de Música en combate por cada aliado que combata junto a él (máximo +3). En combate puede hacer Música con Coraje en vez de Apariencia. Con Canto Épico da el punto de RE a tantos objetivos (él incluido) como éxitos obtuvo (mínimo 2).',
        'Inspirador/a': '+2 a tiradas de Música ante una audiencia de al menos 10 personas. Inspiración de la Música: una vez por día, él o un aliado que lo escuche puede sumar +3 a una tirada de Habilidad o chequeo de Característica en esa escena, aun después de ver el resultado (no a Ataque ni Defensa). No requiere tirada; en combate gasta una acción, que puede ser la misma en que toca una canción.',
        'Talentoso/a': '+1 a tiradas de Música en canciones de Voz e Instrumento a la vez. Al inicio del día puede practicar una hora para sumar una canción que no tenga, por encima de su máximo; al día siguiente la pierde, aunque puede repetir el proceso.',
    },
    'Navegar': {
        'Adversidad': '+2 a tiradas con el mar y el clima en contra.',
        'Cartografía': '+2 a tiradas para leer y valorar mapas, trazar rutas o hacer mapas nuevos.',
        'Combate Naval': '+2 a tiradas para maniobrar en un combate naval.',
        'Instinto': '+2 a tiradas para esquivar obstáculos y peligros casi invisibles. Detecta de antemano la mayoría de las tormentas sin tirar.',
        'Marino': '+2 en tareas prácticas: remar, aparejos, equilibrio, nudos, etc.',
    },
    'Refugios Seguros (calles)': {
        'Contacto': 'Tiene contactos en los bajos fondos de las principales ciudades de su reino.',
        'Instinto': 'No tiene penalización en ciudades que no conoce.',
        'Local': '+1 en las principales ciudades de su reino y +3 en la ciudad o pueblo donde se crio.',
    },
    'Rezo': {
        'Artesano/a Bendito/a': 'Puede bendecir armas y armaduras y crear objetos y pociones únicos, con Hierbas y Pociones, Herrería o Manualidades (elige una como principal y tiene +1 con ella al crear objetos benditos). Para crear uno supera la tirada de esa habilidad y luego una de Rezo de 2 éxitos; tiempo, costo en Puntos de Rezo y éxitos dependen de cada objeto (lista en el manual, capítulo Dioses y Religiones). Mantiene bendecidos hasta tantos objetos como su Nivel, sin superar su Inteligencia. No puede bendecir algo ya bendecido, encantado o maldito.',
        'Bendecir': '+1 a tiradas de Rezo al hacer bendiciones, y los 20 no restan éxitos. +2 Puntos de Rezo, solo para bendiciones. Una vez por día, con 1 RE, puede usar durante una escena una bendición de su dios principal que no tenga, superando su máximo.',
        'Dedicado': '+2 a tiradas de Rezo para bendiciones de su dios principal. Con 3 o más éxitos en Ayuda Divina, Rezar o una bendición de su dios principal obtiene +1 RE, que se pierde al final de la escena (una vez por escena, hasta tres por día). Si dedica una hora a meditar y rezar, tiene +1 a Ayuda Divina ese día.',
        'Exorcista': '+1 a cualquier chequeo de Característica para evitar los efectos de un hechizo. Además:\n'
                     'Detectar Maldición (1 Punto de Rezo, instantáneo): detecta una maldición o encantamiento en una persona u objeto a 3 metros o menos, con un penalizador según la Dificultad para detectarla.\n'
                     'Exorcizar (3 Puntos de Rezo; segundos o minutos en objetos, 1-2 horas en personas): anula una maldición de una persona u objeto, con un penalizador según la Dificultad para anularla.',
        'Protección contra la Oscuridad': 'Obtiene Protección contra la Magia o Protección contra la Oscuridad, por encima de su máximo de bendiciones y aunque no sea de su religión. Además, elige una de estas habilidades:\n'
                     'Dificultar Hechizo (1 Punto de Rezo): como Acción de Interrupción, cuando un mago a 12 metros o menos declara un hechizo, gasta una acción de su próximo turno y tira Rezo con 2 éxitos (3 si el hechizo es de nivel 5; no sirve contra nivel 6): +4 a la Dificultad del hechizo. Una vez por Ronda Completa.\n'
                     'Ataque Bendito (2 Puntos de Rezo): gasta una acción y tira Rezo; obtiene tantos Dados Benditos como éxitos. En esa escena, tras acertar cuerpo a cuerpo a una Criatura Fantástica o Dragón, suma hasta 2 dados: +1d6 de daño por dado. Una vez por escena.',
        'Sed de Combate': 'Solo para quienes rezan a Blodgur, Ors o Hugrr. +1 a tiradas de Rezo en combate. Tras ganar un combate cuerpo a cuerpo puede tirar Rezo con su próxima acción: con 2 o más éxitos obtiene +1 RE (hasta 3 acumulados, se pierden al final de la sesión). No cuesta Puntos de Rezo.',
    },
    'Supervivencia': {
        'Bosque y Selva': '+2 a tiradas en bosques, selvas y similares.',
        'Costa': '+2 a tiradas en ambiente costero.',
        'Llanura': '+2 a tiradas en llanuras.',
        'Montaña': '+2 a tiradas en montañas y ambientes nevados o rocosos.',
        'Rastrear': '+2 a tiradas para encontrar y seguir huellas y rastros, en cualquier terreno.',
        'Trampas': 'Tiene la habilidad Trampas al mismo nivel que Supervivencia.',
        'Ubicación': 'No necesita tirar para ubicar los puntos cardinales. +2 para encontrar un lugar ya conocido o no perderse en la naturaleza.',
    },
}
