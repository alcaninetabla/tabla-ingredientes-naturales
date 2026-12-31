# Estudio Alcan: bases de marca y plan semanal

Fuentes de los módulos que se insertan en el artefacto "Estudio Alcan".

- `bases.js`: productos (RelaxDent, VitalBalm, Nutriblend, Prime Source perro) y los 17 temas de producto o ingrediente (códigos AL1 a AL17). Los textos salen de las fichas y capacitaciones de Alcanine.
- `plan.js`: mención de producto, plan semanal por pilares y las instrucciones del guion de 60 segundos.
- `aplicar.py`: aplica ambos módulos sobre el `index.html` de la versión anterior del artefacto:
  `python3 -I aplicar.py <index anterior> <index nuevo> bases.js plan.js`
