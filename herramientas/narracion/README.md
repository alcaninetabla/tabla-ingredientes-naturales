# Narración de reels con ElevenLabs

Genera la voz de un guion de Estudio Alcan con los tiempos de cada palabra, para el karaoke exacto.

La clave de ElevenLabs no va en este repositorio: está guardada como secreto de red del entorno de Claude Code
("Alcanine Video Creator") y el proxy la agrega a cada llamada a `api.elevenlabs.io`.

1. Descargar el guion desde la base del artefacto (colección `guiones`, documento con el código del dato, por ejemplo `S9`)
   a `<dir>/guiones/guiones/<código>.json`.
2. `python3 -I narrar.py <dir> <código> <voice_id>`: crea `<dir>/narr/voces/<código>.mp3` y `<dir>/narr/<código>_raw.json`.
   La voz "yaya" es `wkOalMfuWPGjxwnPsr3a` (requiere plan de pago de ElevenLabs).
3. `python3 -I indice.py <dir>/narr <nombre de la voz> <código>`: agrega los tiempos a `<dir>/narr/voces/indice.json`.
4. Publicar el artefacto con `voces/<código>.mp3` y `voces/indice.json` como archivos adjuntos.

Si el texto del guion cambia después de narrarlo, la página lo detecta (firma del texto) y pide volver a narrar.
