<!--
README.md
========================

Descripción:
------------
Índice del repositorio: qué materia vive en cada carpeta y qué hace
cada proyecto. Es lo primero que se lee al abrir el repo, así que se
queda en el nivel de una línea por entrada; el detalle vive en el
README de cada carpeta.


Considerations:
------------
- Cada carpeta nueva se agrega aquí en el mismo commit que la crea, si
  no el índice se desincroniza y nadie lo nota hasta meses después
- El orden dentro de cada materia es cronológico, no alfabético: lo
  más reciente queda abajo


Metadata:
----------
* Author: zxxz6 (Bryan Violante Arriaga)
* Version: 1.25.1
* License: Copyright (c) 2026 Bryan Violante Arriaga.


History:
------------
Author      Date            Description
zxxz6       02/12/2026      Presentacion de etica con la estructura
                            nueva
zxxz6       26/11/2026      Agregue seminario1/presentacion_etica
zxxz6       17/11/2026      Presentacion del capitulo 9 con los
                            ejemplos del libro
zxxz6       16/11/2026      Agregue matcomp/presentacion_cap9
zxxz6       12/11/2026      Agregue matcomp/tarea_regresion
zxxz6       22/10/2026      matcomp/proyecto2 con los cuatro cortes
zxxz6       22/10/2026      matcomp/proyecto2 cambia a Airbnb CDMX
zxxz6       21/10/2026      Agregue exposicion/ y proyecto/ de AAL
zxxz6       21/10/2026      matcomp/proyecto2 cambia a datos de Uber
zxxz6       21/10/2026      Agregue ada/proyecto, que vive en su repo
zxxz6       21/10/2026      Agregue matcomp/proyecto2, que vive en su repo
zxxz6       26/09/2026      presentaciones/ con una carpeta por exposicion
zxxz6       26/09/2026      Agregue machine_learning/presentaciones/
zxxz6       23/09/2026      Agregue ada/examen/ y PlantillaSoluciones
zxxz6       14/09/2026      Agregue reportes/ y la actividad 2 de AAL
zxxz6       14/09/2026      actividad_1/ de AAL ahora se llama src/
zxxz6       09/09/2026      Documente el entorno y las salidas de la act 1
zxxz6       09/09/2026      Agregue la coleccion Time al indice
zxxz6       08/09/2026      Agregue fundamentos_aal/actividades/
zxxz6       29/08/2026      Agregue seminario1/ al indice
zxxz6       25/08/2026      machine_learning ya tiene libreta
zxxz6       25/08/2026      Agregue machine_learning/ al indice
zxxz6       25/08/2026      La toma cruda ahora vive en raw_notes/
zxxz6       22/08/2026      Agregue fundamentos_aal/material_apoyo/
zxxz6       20/08/2026      Agregue ada/dummy/ al indice
zxxz6       19/08/2026      matcomp ya tiene libreta, no solo el crudo
zxxz6       19/08/2026      Agregue matcomp/ al indice
zxxz6       18/08/2026      Agregue fundamentos_aal/ al indice
zxxz6       18/08/2026      Agregue ada/ y templates/ al indice
zxxz6       09/08/2026      Creation


-->

# inaoe 


Repositorio personal 
para ejercicios, prácticas y experimentos de las materias del INAOE.


## Estructura 

- [ada/](ada/) - Análisis y Diseño de Algoritmos.
  - [apuntes/](ada/apuntes/) - Libreta de clase en LaTeX (`libreta.tex`),
    una sección por sesión. La toma cruda de cada clase queda en
    [raw_notes/](ada/apuntes/raw_notes/).
  - [examen/](ada/examen/) - Ejercicios resueltos, un `.tex` por tema con
    su `.pdf` al lado. El desarrollo va renglón por renglón y con el
    resultado encuadrado, porque la hoja se relee en frío antes del
    examen.
  - [dummy/](ada/dummy/) - Experimentos que alimentan los apuntes.
    `ComparaOrdenamientos.c` cronometra bubble sort contra quick sort
    sobre los mismos arreglos aleatorios, de 2^1 hasta 2^25 elementos, y
    deja los tiempos en `.txt` separados por comas para graficarlos en
    la libreta.
  - `proyecto/` - Proyecto 1: el problema CDVII (UVa 10138), cobro de
    casetas de una autopista, resuelto con divide y vencerás. Es un repo
    aparte, [zxxz456/proyecto_ada](https://github.com/zxxz456/proyecto_ada);
    aquí solo vive su clon local, que está en el `.gitignore`.
    - `README.md` - Enunciado del problema e integrantes.
    - `presentacion.qmd` - Presentación en Quarto.
- [fundamentos_aal/](fundamentos_aal/) - Fundamentos para el Análisis
  Automático de Lenguaje.
  - [apuntes/](fundamentos_aal/apuntes/) - Libreta de clase en LaTeX
    (`libreta.tex`), una sección por sesión. La toma cruda de cada clase
    queda en [raw_notes/](fundamentos_aal/apuntes/raw_notes/).
  - [actividades/](fundamentos_aal/actividades/) - Entregas del curso. El
    código vive en `src/` y los reportes escritos en `reportes/`. Lo que
    comparten las actividades vive un nivel arriba:
    - [time/](fundamentos_aal/actividades/time/) - La colección de prueba:
      423 documentos de la revista Time, 83 consultas con sus juicios de
      relevancia y la lista de 340 palabras vacías.
    - `requirements.txt` - El entorno de Python con las versiones fijadas.
      El `.venv` no se versiona; se recrea con
      `python3.13 -m venv .venv` y `pip install -r requirements.txt`.
    - [src/](fundamentos_aal/actividades/src/) - El notebook
      `actividad.ipynb`, con las dos actividades, y el `README.md` con el
      enunciado literal del profesor. Las entregas quedan en `out/`, una
      subcarpeta por actividad: la 1 lista el vocabulario con su
      frecuencia de término (`Doc<id> término frecuencia ...`) y la 2 el
      ranking de cada consulta con su similitud y sus métricas
      (`Q<id> D<id> sim ... P R F1`).
    - [reportes/](fundamentos_aal/actividades/reportes/) - Los reportes en
      LaTeX, uno por actividad. El de la 1 cubre el preprocesamiento y la
      extracción del vocabulario; el de la 2, el pesado con tf-idf y
      Okapi BM25, la recuperación por similitud coseno y la evaluación
      contra los juicios de relevancia.
  - [material_apoyo/](fundamentos_aal/material_apoyo/) - Desarrollos de
    fondo para repasar, generados con Claude y aparte de la toma de clase.
    - [modelos_n_gramas.tex](fundamentos_aal/material_apoyo/modelos_n_gramas.tex) -
      modelos de lenguaje de n-gramas: regla de la cadena, supuesto de
      Markov, estimación por máxima verosimilitud, suavizado y perplejidad.
  - [exposicion/](fundamentos_aal/exposicion/) - Exposición de un paper.
    Todavía falta elegirlo.
  - [proyecto/](fundamentos_aal/proyecto/) - Proyecto de la materia.
    Todavía falta elegir el tema.
- [machine_learning/](machine_learning/) - Aprendizaje Computacional.
  - [apuntes/](machine_learning/apuntes/) - Libreta de clase en LaTeX
    (`libreta.tex`), una sección por sesión. La toma cruda de cada clase
    queda en [raw_notes/](machine_learning/apuntes/raw_notes/).
  - [presentaciones/](machine_learning/presentaciones/) - Exposiciones en
    Quarto con reveal.js, una carpeta por exposición. El `README.md`
    explica cómo instalar Quarto y verlas en cada sistema.
    - [presentacion1/](machine_learning/presentaciones/presentacion1/) -
      `Tame.qmd` presenta TAME, destilación de datos tabulares por
      alineación de momentos, con diagramas animados y notas del
      presentador. `Tame.html` es la versión compilada y autocontenida:
      se abre en cualquier navegador sin instalar nada.
- [matcomp/](matcomp/) - Matemáticas para Computación.
  - [apuntes/](matcomp/apuntes/) - Libreta de clase en LaTeX
    (`libreta.tex`), una sección por sesión. La toma cruda de cada clase
    queda en [raw_notes/](matcomp/apuntes/raw_notes/).
  - `proyecto2/` - Análisis descriptivo e inferencial de un conjunto de
    datos, con reporte en formato Springer. Es un repo aparte,
    [zxxz456/proyecto_mate](https://github.com/zxxz456/proyecto_mate);
    aquí solo vive su clon local, que está en el `.gitignore`.
    - `data/` - Anuncios de Airbnb en la Ciudad de México, de Inside
      Airbnb: cuatro cortes trimestrales, de diciembre de 2025 a
      septiembre de 2026, uno por carpeta.
    - `src/` - Notebooks de análisis. `notes.ipynb` carga el conjunto y
      muestra su forma, los anuncios por tipo de cuarto y sus atributos.
    - `doc/` - Reporte en LaTeX.
    - `presentacion/` - Presentación en Quarto.
    - `requirements.txt` - El entorno de Python con las versiones
      fijadas; el `.venv` no se versiona.
  - [tarea_regresion/](matcomp/tarea_regresion/) - Tarea de correlación
    y regresión: modelo lineal del precio de Airbnb con los datos del
    proyecto 2, en notebook y reporte en formato Springer.
  - [presentacion_cap9/](matcomp/presentacion_cap9/) - Presentación
    por equipos del capítulo 9 de *Calling Bullshit*, la
    susceptibilidad de la ciencia: valor p, p-hacking, sesgo de
    publicación e Ioannidis, en el orden del capítulo y con sus
    ejemplos.
- [seminario1/](seminario1/) - Seminario de Metodología.
  - [apuntes/](seminario1/apuntes/) - Todavía no hay libreta; por ahora
    solo la toma cruda en [raw_notes/](seminario1/apuntes/raw_notes/).
  - [presentacion_etica/](seminario1/presentacion_etica/) - Presentación
    sobre ética en la investigación científica con Pruzan, Dawson y el
    informe de IA del MIT, en cinco secciones que son ética,
    investigación con personas, integridad, responsabilidad e
    inteligencia artificial.
- [taylf/](taylf/) - Teoría de Autómatas y Lenguajes Formales.
  - [DTM_simple/](taylf/DTM_simple/) - Simulador de una Máquina de Turing
    determinista de una sola cinta
  - [alfabeto_potencia.py](taylf/alfabeto_potencia.py) - genera la k-ésima
    potencia de un alfabeto 
  - [alfabeto_potencias_hasta_k.py](taylf/alfabeto_potencias_hasta_k.py) -
    variante que genera todas las potencias desde `Σ^0` hasta `Σ^k` y muestra cada
    una con su cardinalidad
- [progra_ds/](progra_ds/) - Programación y Estructuras de Datos.
  - [actividad_1/](progra_ds/actividad_1/) - Historia de las computadoras (documento LaTeX).
  - [actividad_3/](progra_ds/actividad_3/) - Tipos de algoritmos (documento LaTeX).
  - [BST/](progra_ds/BST/) - Simulador interactivo de un Árbol Binario de Búsqueda
    con animación en el navegador (insertar, buscar y eliminar).
  - [Pila/](progra_ds/Pila/) - Simulador interactivo de una Pila (Stack, LIFO):
    push, pop, peek, buscar y recorrer.
  - [Cola/](progra_ds/Cola/) - Simulador interactivo de una Cola (Queue, FIFO):
    enqueue, dequeue, peek, buscar y recorrer.
  - [Heap/](progra_ds/Heap/) - Simulador interactivo de un Heap binario
    (min o max): insertar, extraer, peek, buscar y recorrer; con bubble-up
    y bubble-down animados.
  - [HashTable/](progra_ds/HashTable/) - Simulador interactivo de una Tabla
    Hash con encadenamiento: insertar, buscar, eliminar y recorrer.
  - [ArbolBinario/](progra_ds/ArbolBinario/) - Simulador interactivo de un
    Árbol Binario genérico (no BST): inserción por nivel, búsqueda,
    eliminación de subárbol y recorridos pre/in/post/level.
  - [Arbol/](progra_ds/Arbol/) - Simulador interactivo de un Árbol n-ario
    (general): inserción como hijo de un padre, búsqueda, eliminación de
    subárbol y recorridos pre/post/level.
  - [tarea1_parte2/](progra_ds/tarea1_parte2/) - Tarea 1 (parte 2): modelado
    orientado a objetos de un sistema bancario en C++ (clientes y cuentas de
    ahorro/cheques), con herencia, polimorfismo y un singleton para los
    identificadores de cuenta.
  - [tarea2_parte2/](progra_ds/tarea2_parte2/) - Tarea 2 (parte 2): jerarquía de
    empleados (`Employee`) en C++ con el método `ganancias()`/`earnings()`
    polimórfico por subclase (asalariado, por hora, por comisiones y base más
    comisiones).
  - [actividad1_parte2_linkedlist/](progra_ds/actividad1_parte2_linkedlist/) -
    Lista ligada simple de enteros en C puro (structs, sin clases), con menú
    interactivo para agregar y eliminar.
  - [actividad2_parte2_queuestack/](progra_ds/actividad2_parte2_queuestack/) -
    Cola (FIFO) y pila (LIFO) sobre lista ligada en C, reutilizando el nodo de la
    actividad anterior. Ejercicio 3 de las diapositivas de listas y colas.
  - [tarea3_parte2_postfix_calc/](progra_ds/tarea3_parte2_postfix_calc/) - Tarea 3
    (parte 2): calculadora de notación posfija (postfix) en C, evaluada con una
    pila de enteros sobre lista ligada. Solo se versiona la solución (`solucion.c`).
  - [actividad3_parte2_avl/](progra_ds/actividad3_parte2_avl/) - Actividad 3
    (parte 2): árbol binario con control de altura (estilo AVL) en C. Sobre el
    código base se implementaron los tres recorridos (pre/in/postorden)
  - [tarea4_parte2_arbol/](progra_ds/tarea4_parte2_arbol/) - Tarea 4 (parte 2):
    dos funciones para árboles binarios en C: `insertar` (inserción por niveles
    con BFS) y `construir` (reconstrucción del árbol a partir de sus recorridos
    preorden e inorden). Solo se versiona la solución.
  - [tarea5_parte2_booleanas/](progra_ds/tarea5_parte2_booleanas/) - Tarea 5
    (parte 2): árbol de expresión booleana en C. `construir` arma el árbol desde
    una expresión en notación postfija usando una pila, `evaluar`, 
    y se agregan los tres recorridos (pre/in/postorden).

## Plantillas

- [templates/](templates/) - Lo que comparten los documentos de LaTeX.
  - [Preambulo.tex](templates/Preambulo.tex) - Preámbulo compartido de los
    apuntes: paquetes, estilo de página, entornos de teorema, cajas de
    color, listings y pseudocódigo en español. Cada documento lo carga
    con `\input` en vez de copiarlo, así que un arreglo ahí llega a
    todas las libretas de una vez.
  - [PlantillaApuntes.tex](templates/PlantillaApuntes.tex) - Punto de
    partida para una libreta nueva, y ejemplo de uso de cada entorno.
  - [PlantillaSoluciones.tex](templates/PlantillaSoluciones.tex) - Punto
    de partida para una tanda de ejercicios resueltos. Sin portadilla ni
    índice, con los tres patrones que salen siempre ya armados:
    inducción, iteración y traza de un algoritmo.
  - [ReferenciaLatex.md](templates/ReferenciaLatex.md) - Chuleta de los
    comandos y las fórmulas que salen a cada rato.

<!--
############################### END OF README.MD ###############################
################################################################################
-->
