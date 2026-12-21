# Principios del inversor (v3, 2026-12-21)

Perfil acordado con Ale en la sesión del 2026-11-01: 100 % inversión y presupuesto ilimitado.
El foco es Riftbound, se buscan las mejores oportunidades de cualquier tamaño, con EV a 24 meses ≥ +15 %/año neto, y Ale decide.
El método completo está en `CLAUDE.md`.

## 1. El EV manda
- Solo se recomienda lo que supera **+15 %/año neto a 24 meses** (≈ +32 % en 24 meses), calculado por escenarios con probabilidades justificadas. Listón bajado del +20 % al +15 % por decisión de Ale el 2026-12-13.
- **Prueba de prudencia**: solo se recomienda lo que sigue pasando el listón al mover 5 puntos de probabilidad del mejor escenario al peor (lo calcula el script).
- **Los escenarios se apoyan en precios en EUR de productos parecidos**, sobre todo en Cardmarket. Un precio de EE. UU. solo sirve como caso muy bueno o como apoyo.
- **El caso malo tiene que ser malo de verdad**: por debajo del precio de compra y con un precedente (Lorcana sets 2-6 a 0,6× su PVP; Star Wars Unlimited a 0,35×). Si el peor caso pierde menos de un 20 %, revisar el escenario.
- Siempre se muestra el **peor caso** y la **confianza**. Un EV alto con confianza baja se dice tal cual.
- Las probabilidades se calibran con el registro de `predicciones.md`. Si las predicciones fallan en una dirección de forma sistemática, se corrigen.

## 2. Precio de entrada
- **El beneficio se hace al comprar.** Las semanas del lanzamiento y las preventas suelen ser la peor entrada.
  Ejemplo: Riftbound Radiance pasó de 238 $ en preventa (28-sep-2026) a unos 124 $ (26-oct). En Cardmarket, su trend es de 114,73 € (31-oct), con un PVP europeo de 127,99 €.
- Lo que sigue imprimiéndose tiende a bajar entre 4 y 10 semanas después de salir.
- Referencia de precio en Cardmarket: `trend`. `low` sirve para saber hasta dónde se puede negociar, pero no es un precio de mercado.
  Si el `low` está por encima del `trend`, el trend va con retraso y la entrada real es el `low`.
- **Regla de entrada (calibración 2026-W48)**: no recomendar sellado reciente, preventas ni productos de sorteo mientras su trend caiga más de un 3 % a 7 días. El script lo marca como 🟠: pasa el listón, pero se espera a que deje de caer. Motivo: en W47-W48, 20 de 23 señales "esperar" acertaron la dirección a 7 días.
- **Suelo de los productos maduros (calibración 2026-W50)**: si un producto lleva más de 6 semanas a la venta y 2 semanas seguidas con Δ7d entre -3 % y +3 %, su trend se toma como suelo de corto plazo. No se espera a que baje más: se decide solo por el EV al precio de hoy (o al low de un vendedor fiable). La señal "esperar" queda para lo que caiga más de un 3 % a 7 días o tenga un motivo concreto para bajar (reimpresión anunciada, preventa o lanzamiento próximo). Motivo: en W50 la señal "esperar" acertó solo 4 de 14 en productos maduros y planos (Radiance, Vendetta, Delta Reign), y 11 de 15 en los que caían con un motivo concreto (sin contar K/DA).
- **Contraste de las dos reglas anteriores con el histórico (2026-W51)**: en las 25 fotos de `datos/cardmarket/historico/` (47 productos del seguimiento, ventanas solapadas), lo que caía más de un 3 % a 7 días siguió bajando la semana siguiente el 73 % de las veces (media -3,3 %; solo diciembre, 62 % y -2,4 %), y lo plano se comportó como una moneda al aire (diciembre: 46 %, media -0,4 %). Las reglas se mantienen. Para medir la señal "esperar", puntuar solo los productos que caían más de un 3 % cuando se dio.

## 3. Cartas
- **Se recomiendan tanto cartas como sellado** (Ale, 2026-12-21). El reparto 80/20 es una orientación para la cartera, no un filtro: manda el EV.
- Gradeadas: preferibles en Pokémon (PSA 10 o CGC 10). La nota define el precio, así que hay que comparar ventas por nota.
- Sin gradear: solo de vendedores con buena reputación y fotos claras del anverso y el reverso. Descontar un 5-10 % por riesgo de estado.
- Riftbound: el mercado de gradeadas aún es pequeño, así que se aceptan sin gradear para Overnumbered, Signature, Ultimate y Alt Art.
- Evitar las cartas con muy pocas ventas, donde el precio justo no es fiable, o rebajar mucho su confianza.

## 4. Sellado
- Para guardar: comprar cerca del PVP o por debajo, con algún catalizador (que deje de imprimirse, chase fuertes, precedente).
- El Pokémon moderno tiene un EV de apertura/precio de solo 0,5-0,6 (pokemonpricetracker, 31-oct-2026): su precio lo sostiene la demanda del sellado, y es muy sensible a las reimpresiones de TPCi.
- Riftbound en Cardmarket (21-dic-2026): Origins va un +17 % sobre su PVP a los 14 meses; Spiritforged +6 % y Unleashed +2 %; Vendetta -12 % y Radiance -26 %. Más precedentes en `aprendizajes.md`.

## 5. Idiomas y canales
- Inglés, español, japonés y chino (Ale, 2026-12-21). Riftbound no existe en español ni en japonés: inglés o chino. Todo EV se da con su idioma.
- En Pokémon, el precio de Cardmarket mezcla idiomas: antes de recomendar, comprobar el precio real en el idioma recomendado.
- Canales: Cardmarket, tiendas españolas y europeas, y eBay (gradeadas; con aduanas e IVA del 21 % si es de fuera de la UE). Nada de Wallapop ni Vinted.

## 6. Riesgos que vigilar siempre
- Reimpresiones (TPCi es agresiva; Riot ya reimprime Origins).
- Riftbound es un juego joven: el riesgo de que el juego no despegue se refleja en el escenario malo de todas sus oportunidades.
- La banlist y el metajuego mueven las singles jugables. Las de coleccionista (Signature, Overnumbered) dependen más del crecimiento general del juego.
- Concentración: aunque el presupuesto sea ilimitado, avisar si muchas oportunidades dependen del mismo factor de riesgo.
