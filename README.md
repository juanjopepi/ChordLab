# ChordLab 0.15

ChordLab es una aplicación web autocontenida para construir acordes, reconocer su nomenclatura, crear progresiones, seguir la conducción de voces en un pentagrama animado e intercambiar progresiones mediante archivos MIDI.

## Novedades de 0.15: biblioteca de acordes predefinidos

- Nueva **Biblioteca de acordes predefinidos** dentro del constructor.
- Selección independiente de raíz, tipo de acorde, inversión/bajo y octava de referencia.
- Catálogo organizado en grupos: triadas/suspendidos/quintas, séptimas/sextas, novenas/alteraciones, oncenas/decimoterceras y voicings incompletos.
- Incluye los 70 patrones/voicings distintos derivados del catálogo de reconocimiento armónico actual. Se muestran por separado las variantes con notas omitidas, como acordes sin quinta o sin fundamental.
- El selector de inversión ofrece cada nota real del acorde como posible bajo y genera la nomenclatura slash correspondiente (`F/A`, `C7(b9)/E`, etc.).
- La octava de referencia permite crear el voicing en el registro deseado. El generador conserva las octavas reales y lo ajusta al rango del editor C0–B8 si hace falta.
- Puedes **cargar en el constructor** para modificar después las notas, o **añadir directamente a la progresión** con la duración predeterminada seleccionada.

## Novedades de 0.14: importación y exportación MIDI

- **Importar MIDI:** admite archivos Standard MIDI File tipo 0 y 1 (`.mid` / `.midi`). Agrupa notas con inicios próximos para proponer acordes, mantiene octavas, y asigna una duración a cada grupo.
- Al importar sobre una progresión existente, permite reemplazarla o añadir el contenido al final.
- El control de agrupación (0,08 / 0,16 / 0,30 pulsos) permite ajustar cuánto deben aproximarse los ataques para considerarse parte del mismo acorde.
- **Exportar MIDI:** genera un Standard MIDI File tipo 1 con una pista de tempo/marcadores y otra de notas. Conserva BPM, alturas MIDI, octavas, duraciones y marcadores de texto con la nomenclatura de cada acorde.
- Si el MIDI de origen cambia de tempo durante el archivo, la importación aproxima la duración real con un tempo único equivalente. Los eventos de percusión y las notas fuera del rango C0–B8 no se convierten en acordes.

## Funciones conservadas

- Constructor de acordes directamente sobre el pentagrama y selector cromático alternativo.
- Reconocimiento de acordes mayores, menores, suspendidos, disminuidos, aumentados, power chords, sextas, séptimas, novenas, oncenas, decimoterceras y alteraciones.
- Reconocimiento de inversiones automáticas a partir de las octavas del pentagrama y bajo manual para el selector cromático.
- Notas duplicadas por octava en un mismo acorde; la armonía se reconoce por clases de altura únicas y la inversión por la nota real más grave.
- Progresiones editables, con reordenación, duración individual y eliminación de acordes.
- Duraciones: corchea (½ pulso), negra (1), negra con puntillo (1½), blanca (2), blanca con puntillo (3) y redonda (4). Las duraciones importadas desde MIDI también se conservan como valores de pulso reales.
- Figuras y espacios horizontales proporcionales a la duración.
- Reproducción sincronizada con BPM, varios timbres sintetizados, glide y seguimiento continuo del pentagrama.
- Desplazamiento horizontal automático desde el inicio hasta el final de la progresión.
- Las etiquetas de nomenclatura aparecen encima de cada acorde en el Live Score.
- Registro del editor C0–B8, pentagrama verticalmente desplazable y selector «Ir a octava».

## Uso

1. Abre `index.html` en una versión reciente de Chrome, Edge o Firefox.
2. Para crear un acorde desde la biblioteca, selecciona raíz, tipo, inversión y octava; después pulsa **Cargar en el constructor** o **Añadir directamente a la progresión**.
3. También puedes construirlo manualmente en el pentagrama: elige la octava visible y haz clic en las líneas/espacios para añadir notas. Volver a pulsar una altura exacta elimina solo esa voz.
4. Para quitar una clase de altura completa, utiliza el selector cromático. Si necesitas una inversión en este método rápido, selecciónala en **Bajo / inversión**.
5. Ajusta la duración de cada acorde, los BPM, el instrumento y el glide; pulsa **Reproducir y seguir** para ver la progresión en el Live Score.
6. Usa **Importar MIDI** para cargar una progresión desde un archivo, o **Exportar MIDI** para descargar la secuencia actual.

No necesita instalación ni dependencias externas. El sonido se genera con Web Audio API; el navegador puede solicitar interacción del usuario para activar el audio. La importación y exportación MIDI se procesan localmente en el navegador.

## Alcance y notas musicales

- La biblioteca ofrece los tipos y voicings contenidos en el catálogo armónico de ChordLab; no pretende enumerar todas las grafías teóricas posibles ni todas las disposiciones instrumentales.
- Los acordes con notas omitidas mantienen su raíz teórica seleccionada y pueden mostrar nomenclatura slash cuando el bajo no es la raíz.
- Algunas colecciones de notas admiten varias interpretaciones armónicas. En esos casos se puede fijar la raíz manualmente.
- La partitura representa las notas, la duración y una conducción de voces sugerida; no es todavía un editor de partituras editorial ni una transcripción de notación profesional.
- La importación MIDI propone acordes a partir de ataques simultáneos o próximos. Una línea melódica se importará como una secuencia de grupos de notas, no como una progresión armónica inferida musicalmente.

## Pruebas realizadas para 0.15

- Navegador Chromium: inicialización de la aplicación y renderizado de la biblioteca.
- Revisión de los 70 patrones y de todas las opciones de bajo/inversión de cada patrón.
- Carga y nomenclatura de `C7(b9)/E` y `F/A`.
- Añadir los presets a la progresión.
- Exportación MIDI e importación posterior: se recuperan `C7(b9)/E` y `F/A` con sus inversiones.
- Comprobación sintáctica del JavaScript.

## Copia de seguridad

`index_v014_backup.html` conserva el punto de partida con importación/exportación MIDI, antes de añadir la biblioteca de acordes.
