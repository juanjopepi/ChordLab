# Changelog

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
