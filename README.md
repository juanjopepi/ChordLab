# ChordLab

**ChordLab** es una aplicación web para construir acordes sobre un pentagrama, reconocer su nomenclatura, crear progresiones y visualizar la conducción de voces mientras suenan.

La aplicación es estática y autocontenida: no necesita servidor propio, base de datos, compilación ni dependencias JavaScript externas. Puede ejecutarse localmente o publicarse directamente con GitHub Pages.

## Funcionalidades

- **Warm Pad sampleado (0.18):** nuevo instrumento polifónico basado en una muestra C4 proporcionada para el proyecto. Cada voz se transpone de forma independiente para cubrir las notas y octavas del acorde; conserva el glide y utiliza un bucle con crossfade en notas largas. La muestra está en `assets/warm-pad-c4-loop.wav`.

- **Buscador avanzado de acordes (0.17):** búsqueda por nomenclatura completa (`C7(b9)/E`, `F/A`, `Cø7`), sufijos (`maj7`, `m9`), nombres en español (`Do menor séptima`, `dominante b9`) y familia armónica. Los resultados incluyen todas las variantes del catálogo, sin un límite artificial; al seleccionar uno se rellenan raíz, tipo e inversión. Los selectores completos originales siguen disponibles.

- **Constructor visual de acordes:** añade y elimina notas directamente sobre un pentagrama o utiliza el selector cromático.
- **Registro amplio y voces duplicadas:** rango de C0 a B8; permite repetir una misma altura en octavas diferentes (por ejemplo, C3, C4 y C5).
- **Reconocimiento armónico:** identifica tipos habituales de acordes, extensiones y alteraciones, y permite fijar la raíz cuando una colección de notas admite varias interpretaciones.
- **Inversiones:** detección a partir de la nota real más grave y selección manual del bajo cuando se utiliza el selector cromático. Ejemplos: `F/A`, `C7(b9)/E`.
- **Biblioteca de acordes:** presets por raíz, tipo, inversión y octava, con opciones para cargarlos en el editor o añadirlos directamente a la progresión.
- **Progresiones editables:** reordenación de acordes y duración individual de cada uno.
- **Live Score:** pentagrama animado, etiquetas de acordes, conducción de voces, desplazamiento horizontal automático y seguimiento desde el inicio hasta el final.
- **Reproducción:** timbres sintetizados, control de tempo y glide entre acordes.
- **MIDI:** importación de Standard MIDI Files tipo 0 y 1, y exportación de progresiones a MIDI.

## Buscar acordes en la biblioteca

El buscador de la biblioteca entiende varios modos de consulta:

- **Nomenclatura completa:** `C7(b9)/E`, `F/A`, `Bb7(b9)/D`, `C#maj7`.
- **Abreviaturas y símbolos:** `maj7`, `m9`, `sus4`, `7alt`, `Cdim7`, `C°7`, `Cø7`.
- **Descripción en español:** `Do menor séptima`, `C dominante b9`, `sin fundamental`.
- **Familias:** filtra por triadas/suspendidos/quintas, séptimas/sextas, novenas/alterados, oncenas/decimoterceras o voicings incompletos.

Seleccionar un resultado actualiza los controles de raíz, tipo e inversión. Después puedes cargar el voicing en el editor para modificarlo o añadirlo directamente a la progresión. El selector de tipo anterior sigue mostrando el catálogo completo como alternativa; el buscador no elimina ni limita presets.

## Ejecutar localmente

1. Descarga o clona este repositorio.
2. Abre `index.html` con una versión reciente de Chrome, Edge o Firefox.
3. Interactúa con la aplicación. La primera reproducción puede requerir que pulses un control para que el navegador habilite el audio.

No hay `npm install`, proceso de build ni backend.

## Audio en móviles (iOS y Android)

ChordLab genera el sonido mediante Web Audio API. Los instrumentos sintetizados no requieren archivos externos; el instrumento Warm Pad descarga una única muestra WAV desde la carpeta `assets/` del propio sitio. Los navegadores móviles aplican políticas de reproducción: el audio debe iniciarse a partir de una acción explícita del usuario. Por eso, los botones **Reproducir** y **Probar / activar audio** solicitan la reanudación del `AudioContext` directamente durante el toque.

- En Safari para iPhone/iPad y Chrome para Android, abre la página y toca **Probar / activar audio**. Debes escuchar un tono breve y el estado debe indicar `Audio activo (running)`. Después puedes reproducir acordes y progresiones normalmente.
- Si vuelves a la pestaña después de cambiar de aplicación, bloquear el dispositivo o recibir una llamada, el sistema puede suspender o interrumpir el contexto. Toca de nuevo **Probar / activar audio** o **Reproducir**.
- Si no escuchas el tono de prueba, comprueba el volumen multimedia del dispositivo y la salida seleccionada (altavoz, auriculares o Bluetooth). El mensaje de estado mostrará si el navegador mantiene el contexto suspendido/interrumpido.
- En Android Chrome también se aplica la política de autoplay de Web Audio: la activación debe proceder de un gesto como tocar un botón.

La aplicación no puede forzar la reproducción automática ni anular las restricciones del sistema operativo. Referencias: [política de autoplay de Chrome](https://developer.chrome.com/blog/autoplay#web_audio), [estado y reanudación de AudioContext (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state) y [AudioContext.resume() (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume).

## Publicar con GitHub Pages

El repositorio está preparado para publicar el archivo `index.html` desde la raíz:

1. Sube el contenido del repositorio a GitHub.
2. Abre **Settings → Pages** en el repositorio.
3. En **Build and deployment**, selecciona **Deploy from a branch**.
4. Elige la rama `main` y la carpeta `/(root)`; guarda los cambios.
5. GitHub Pages publicará la aplicación en la URL que indique esa sección. Para un repositorio normal suele tener el formato `https://USUARIO.github.io/REPOSITORIO/`.

No se necesita configurar un workflow de compilación porque la aplicación ya está lista para servirse como sitio estático.

## Instrumento Warm Pad (muestra C4)

- `Warm Pad · Muestra C4` es un instrumento sampleado polifónico derivado de una grabación de una sola nota C4.
- Cada nota de un acorde utiliza su propia instancia de `AudioBufferSourceNode`, transpuesta respecto a C4 mediante `playbackRate`; las voces se pueden mantener y deslizar entre acordes sin volver a disparar el ataque en cada pulso.
- El archivo incluye el ataque de la grabación y una región de sustain con crossfade para bucles largos. El final de cada voz se controla con una envolvente de liberación.
- El rango práctico de transposición es amplio, pero una sola muestra no conserva exactamente el mismo carácter tímbrico en todas las octavas. Para mejorar la fidelidad se pueden añadir muestras adicionales en otros registros en una futura iteración.
- La muestra se carga desde `assets/warm-pad-c4-loop.wav` y se decodifica localmente en el navegador; no se envía a ningún servidor.

## Importación y exportación MIDI

- La importación acepta archivos `.mid` y `.midi` de tipo 0 o 1.
- Las notas con ataques suficientemente próximos se agrupan para proponer acordes. El umbral de agrupación se puede ajustar.
- Al importar, se puede reemplazar la progresión actual o añadir los acordes al final.
- La exportación genera un MIDI tipo 1 con tempo, notas, octavas, duraciones y marcadores de texto con la nomenclatura de los acordes.
- La importación reconstruye una progresión a partir de los eventos MIDI; no pretende inferir por sí sola toda la función armónica de una composición polifónica.

Los archivos MIDI se procesan en el navegador; la aplicación no los sube a un servicio externo.

## Pruebas automatizadas

Las pruebas de navegador usan Python, pytest y Playwright. Para preparar el entorno:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

python -m pip install -r requirements-dev.txt
python -m playwright install chromium
pytest -q
```

Las pruebas cubren la carga de la aplicación, la biblioteca de presets, las inversiones `C7(b9)/E` y `F/A`, y el ciclo de exportación/importación MIDI.

## Alcance y limitaciones conocidas

- La biblioteca contiene los tipos y voicings definidos en el catálogo actual; no enumera todas las grafías teóricas ni todas las disposiciones posibles.
- Algunas colecciones de notas admiten varias interpretaciones armónicas. La raíz manual permite resolver parte de esas ambigüedades.
- El Live Score representa las notas y una propuesta de conducción de voces. No es todavía un editor de partituras editorial ni una herramienta de grabado musical profesional.
- Al importar MIDI, los ataques próximos se agrupan en acordes; una línea melódica se convierte en una secuencia de grupos de notas, no en una progresión armónica inferida musicalmente.
- El glide es una transición sintetizada entre voces; el resultado depende también del timbre elegido y de la disposición de notas.

## Licencia

Este repositorio se publica inicialmente **sin archivo de licencia**. La visibilidad pública de GitHub no concede por sí misma permiso general para reutilizar, modificar o redistribuir el código. Añade una licencia cuando se decida expresamente cómo se quiere compartir el proyecto.
