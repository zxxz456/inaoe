<!--
README.md
========================


Descripcion:
------------
Presentacion del Seminario de Metodologia sobre etica en la
investigacion cientifica, armada con el capitulo 10 de Pruzan, el
capitulo 13 de Dawson y el informe del comite de IA del MIT


Metadata:
----------
* Author: zxxz6 (Bryan Violante Arriaga)
* Version: 1.4.0


History:
------------
Author      Date            Description
zxxz6       02/12/2026      Sin pie de fuente en las diapositivas
zxxz6       02/12/2026      Sin la diapositiva de contenido; IA antes
                            de las conclusiones
zxxz6       02/12/2026      Estructura y paleta nuevas, como proyecto2
zxxz6       27/11/2026      Agregue el PDF de las diapositivas y como
                            regenerarlo
zxxz6       26/11/2026      Creation


-->

# Ética en la investigación científica

Presentación en Quarto (reveal.js) para el Seminario de Metodología, con tres lecturas:

- **Pruzan (2016)**, *Research Methodology: The Aims, Practices and Ethics of Science*, capítulo 10, "Ethics and Responsibility in Scientific Research", y las menciones de ética en los capítulos 4 a 7. Es la lectura principal.
- **Dawson (2002)**, *Practical Research Methods*, capítulo 13, "How to be an Ethical Researcher", y la sección de ética de la observación participante.
- **Comité del MIT (2026)**, *Report of MIT's Ad Hoc Committee on AI Use in Teaching, Learning, and Research Training*.

La plantilla y la paleta son las de `matcomp/proyecto2/presentacion`, con tema serif, fondo gris muy claro, títulos con subrayado gris pizarra, secciones numeradas y portada en pizarra oscuro. El color solo sirve para distinguir, vino para lo que se resalta, pizarra para la base y gris para lo secundario. Las diapositivas no llevan pie, y la fuente de cada una, con sección y página, va al final de sus notas.

Los títulos son sustantivos cortos, las secciones no llevan lema y las diapositivas no cierran con una frase de moraleja. Lo que hay que explicar de viva voz va en las notas del presentador, que se abren con la tecla `s`.

## Contenido

Son 34 diapositivas, que son la portada, seis separadores de sección, 26 de contenido y las referencias.

1. **Ética.** Contexto, definición y conducta no ética.
2. **Investigación con personas.** Participantes, investigación abierta y encubierta con el ejemplo de Steve, consentimiento informado, código de ética, doble ciego, y engaño y coerción.
3. **Integridad.** Mala conducta, plagio, datos, prácticas cuestionables, y autoría y conflicto de interés.
4. **Responsabilidad.** Investigación básica y aplicada, Proyecto Manhattan, investigación benéfica y dañina, especialización, contrapartes positivas y formación en ética.
5. **Inteligencia artificial.** Uso de IA, IA en tesis y artículos, datos y privacidad, y detectores.
6. **Conclusiones.** Las conclusiones y las referencias, separadas en las tres lecturas y las obras que se citan a través de Pruzan.

Se omite lo que las fuentes traen desactualizado o equivocado, que es la ley británica de protección de datos de 1998 que cita Dawson, las cifras de Turnitin de 2013 que da Pruzan y la década que Pruzan le asigna a los experimentos de Milgram.

## Archivos

```
presentacion_etica/
├── README.md
├── EticaInvestigacion.qmd      presentacion en Quarto
├── EticaInvestigacion.html     presentacion compilada, autocontenida
└── EticaInvestigacion.pdf      una pagina por diapositiva, sin notas
```

## Cómo verla y regenerarla

```bash
cd seminario1/presentacion_etica
xdg-open EticaInvestigacion.html        # la version compilada
quarto render EticaInvestigacion.qmd    # vuelve a generar el html
quarto preview EticaInvestigacion.qmd   # en vivo
```

El PDF sale del HTML en el modo de impresión de reveal.js, con Chrome sin interfaz. Trae todos los fragmentos ya visibles, una página por diapositiva, y no incluye las notas del presentador. Hay que regenerarlo cada vez que cambia el `.qmd`.

```bash
google-chrome --headless=new --no-pdf-header-footer \
    --virtual-time-budget=15000 \
    --print-to-pdf=EticaInvestigacion.pdf \
    "file://$PWD/EticaInvestigacion.html?print-pdf"
```

No hay figuras generadas ni imágenes, todo el contenido vive en el `.qmd`.

<!--
############################### END OF README.MD ###############################
################################################################################
-->
