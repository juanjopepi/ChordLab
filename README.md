# ChordLab

**ChordLab** es una aplicación web para construir acordes sobre un pentagrama, reconocer su nomenclatura, crear progresiones y visualizar la conducción de voces mientras suenan.

La aplicación es estática y autocontenida: no necesita servidor propio, base de datos, compilación ni dependencias JavaScript externas. Puede ejecutarse localmente o publicarse directamente con GitHub Pages.

## Funcionalidades

- **Constructor visual de acordes:** añade y elimina notas directamente sobre un pentagrama o utiliza el selector cromático.
- **Registro amplio y voces duplicadas:** rango de C0 a B8; permite repetir una misma altura en octavas diferentes (por ejemplo, C3, C4 y C5).
- **Reconocimiento armónico:** identifica tipos habituales de acordes, extensiones y alteraciones, y permite fijar la raíz cuando una colección de notas admite varias interpretaciones.
- **Inversiones:** detección a partir de la nota real más grave y selección manual del bajo cuando se utiliza el selector cromático. Ejemplos: `F/A`, `C7(b9)/E`.
- **Biblioteca de acordes:** presets por raíz, tipo, inversión y octava, con opciones para cargarlos en el editor o añadirlos directamente a la progresión.
- **Progresiones editables:** reordenación de acordes y duración individual de cada uno.
- **Live Score:** pentagrama animado, etiquetas de acordes, conducción de voces, desplazamiento horizontal automático y seguimiento desde el inicio hasta el final.
- **Reproducción:** timbres sintetizados, control de tempo y glide entre acordes.
- **MIDI:** importación de Standard MIDI Files tipo 0 y 1, y exportación de progresiones a MIDI.

## Ejecutar localmente

1. Descarga o clona este repositorio.
2. Abre `index.html` con una versión reciente de Chrome, Edge o Firefox.
3. Interactúa con la aplicación. La primera reproducción puede requerir que pulses un control para que el navegador habilite el audio.

No hay `npm install`, proceso de build ni backend.

## Publicar con GitHub Pages

El repositorio está preparado para publicar el archivo `index.html` desde la raíz:

1. Sube el contenido del repositorio a GitHub.
2. Abre **Settings → Pages** en el repositorio.
3. En **Build and deployment**, selecciona **Deploy from a branch**.
4. Elige la rama `main` y la carpeta `/(root)`; guarda los cambios.
5. GitHub Pages publicará la aplicación en la URL que indique esa sección. Para un repositorio normal suele tener el formato `https://USUARIO.github.io/REPOSITORIO/`.

No se necesita configurar un workflow de compilación porque la aplicación ya está lista para servirse como sitio estático.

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
