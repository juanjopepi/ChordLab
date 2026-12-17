# Changelog

## 0.18 — Warm Pad sampleado

- Nuevo instrumento polifónico `Warm Pad · Muestra C4`, basado en la grabación C4 proporcionada para ChordLab.
- Añadido `assets/warm-pad-c4-loop.wav`, con ataque original y región de sustain preparada con crossfade para bucles largos.
- Cada voz se reproduce desde su propio `AudioBufferSourceNode`; la transposición por `playbackRate` mantiene las octavas y permite glide entre acordes.
- Envolvente de ataque breve para evitar clicks sin re-disparar el ataque en cada cambio de acorde, y release suave al terminar cada voz.
- Carga y decodificación bajo demanda; el resto de instrumentos sintetizados no cambia.
- Las pruebas ahora sirven la aplicación por HTTP local para verificar la carga del recurso de audio.


## 0.17 — Buscador avanzado de acordes

- Búsqueda por nomenclatura completa, sufijos, notas en el bajo e inversiones (por ejemplo, `C7(b9)/E` y `F/A`).
- Búsqueda por descripciones y vocabulario musical en español, además de símbolos de acordes.
- Reconocimiento de nombres de notas en español (Do, Re, Mi, Fa, Sol, La, Si) y alteraciones.
- Abreviaturas de acordes disminuidos, aumentados y semidisminuidos (`Cdim7`, `C°7`, `Cø7`).
- Filtro por familia armónica y accesos rápidos para tipos habituales.
- Resultados desplazables sin recortar el catálogo; los selectores completos originales siguen disponibles.
- Seleccionar un resultado aplica raíz, tipo e inversión a la biblioteca existente; se conservan carga en editor y adición directa a progresión.
- Pruebas automatizadas para búsqueda simbólica, descripciones, inversiones y filtros.


## 0.16 — Compatibilidad de audio móvil

- Reanudación del AudioContext tanto desde estado `suspended` como `interrupted`; recreación si el contexto ya está `closed`.
- Activación y prueba de salida de audio mediante un botón que genera un tono breve.
- Priming silencioso del grafo de Web Audio y comprobación explícita de que el contexto alcanza `running`.
- Diagnóstico visible si el navegador interrumpe el audio al cambiar de pestaña o aplicación.
- Documentación de uso y solución de problemas en Safari iOS y Chrome Android. No se requieren muestras ni recursos de audio externos.

## 0.15 — Biblioteca de acordes y MIDI

- Biblioteca de presets por raíz, tipo, inversión y octava.
- Catálogo de 70 patrones/voicings derivados del vocabulario armónico implementado.
- Importación de Standard MIDI Files tipo 0 y 1.
- Exportación MIDI tipo 1 con tempo, notas, duraciones y marcadores de nomenclatura.

## Funcionalidades acumuladas antes de 0.15

- Constructor de acordes en pentagrama y selector cromático.
- Reconocimiento de acordes e inversiones, con bajo manual opcional.
- Voces duplicadas por octava y rango de C0 a B8.
- Progresiones con duraciones por acorde y espaciado rítmico proporcional.
- Live Score con etiquetas, desplazamiento automático y seguimiento continuo.
- Reproducción sintetizada con control de tempo y glide.
