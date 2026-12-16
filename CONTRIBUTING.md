# Guía de contribución

ChordLab debe evolucionar de forma acumulativa. No elimines ni sustituyas comportamientos existentes para implementar una mejora nueva sin acordarlo primero.

Antes de integrar cambios, comprueba como mínimo:

- Constructor: notas duplicadas en octavas distintas (por ejemplo, C3 + C4 + C5).
- Registro: notas en los extremos del rango C0–B8.
- Armonía: detección de F, F/A y C7(b9)/E.
- Biblioteca: carga en el editor y adición directa a la progresión.
- Progresión: duraciones individuales y desplazamiento proporcional.
- Live Score: arranque desde el primer acorde, seguimiento continuo y cierre natural.
- MIDI: exportación y posterior importación de una progresión con inversiones y octavas duplicadas.

Mantén la aplicación ejecutable sin build ni dependencias JavaScript externas, salvo que se acuerde explícitamente un cambio de arquitectura.
