# Principios del inversor (v2, 2026-11-01)

Perfil acordado con Ale en la sesión del 2026-11-01: 100 % inversión y presupuesto ilimitado.
El foco es Riftbound, se buscan las mejores oportunidades de cualquier tamaño, con EV a 24 meses ≥ +15 %/año neto, y Ale decide.
El método completo está en `CLAUDE.md`.

## 1. El EV manda
- Solo se recomienda lo que supera **+15 %/año neto a 24 meses** (≈ +32 % en 24 meses), calculado por escenarios con probabilidades justificadas. Listón bajado del +20 % al +15 % por decisión de Ale el 2026-12-13.
- Siempre se muestra el **peor caso** y la **confianza**. Un EV alto con confianza baja se dice tal cual.
- Las probabilidades se calibran con el registro de `predicciones.md`. Si las predicciones fallan en una dirección de forma sistemática, se corrigen.

## 2. Precio de entrada
- **El beneficio se hace al comprar.** Las semanas del lanzamiento y las preventas suelen ser la peor entrada.
  Ejemplo: Riftbound Radiance pasó de 238 $ en preventa (28-sep-2026) a unos 124 $ (26-oct). En Cardmarket, su trend es de 114,73 € (31-oct), con un PVP europeo de 127,99 €.
- Lo que sigue imprimiéndose tiende a bajar entre 4 y 10 semanas después de salir.
- Referencia de precio en Cardmarket: `trend`. `low` sirve para saber hasta dónde se puede negociar, pero no es un precio de mercado.
  Si el `low` está por encima del `trend`, el trend va con retraso y la entrada real es el `low`.
- **Regla de entrada (calibración 2026-W48)**: no recomendar sellado reciente, preventas ni productos de sorteo mientras su trend caiga más de un 3 % a 7 días. Si llegan al objetivo todavía cayendo, entrada escalonada: un tercio al llegar y el resto cuando lleve 2 semanas con Δ7d entre -3 % y +3 %. Motivo: en W47-W48, 20 de 23 señales "esperar" acertaron la dirección a 7 días.
- **Suelo de los productos maduros (calibración 2026-W50)**: si un producto lleva más de 6 semanas a la venta y 2 semanas seguidas con Δ7d entre -3 % y +3 %, su trend se toma como suelo de corto plazo. No se espera a que baje más: se decide solo por el EV al precio de hoy (o al low de un vendedor fiable). La señal "esperar" queda para lo que caiga más de un 3 % a 7 días o tenga un motivo concreto para bajar (reimpresión anunciada, preventa o lanzamiento próximo). Motivo: en W50 la señal "esperar" acertó solo 4 de 14 en productos maduros y planos (Radiance, Vendetta, Delta Reign), y 11 de 15 en los que caían con un motivo concreto (sin contar K/DA).
- **Contraste de las dos reglas anteriores con el histórico (2026-W51)**: en las 25 fotos de `datos/cardmarket/historico/` (47 productos del seguimiento, ventanas solapadas), lo que caía más de un 3 % a 7 días siguió bajando la semana siguiente el 73 % de las veces (media -3,3 %; solo diciembre, 62 % y -2,4 %), y lo plano se comportó como una moneda al aire (diciembre: 46 %, media -0,4 %). Las reglas se mantienen. Para medir la señal "esperar", puntuar solo los productos que caían más de un 3 % cuando se dio.

## 3. Singles (80 % orientativo)
- Gradeadas: preferibles en Pokémon (PSA 10 o CGC 10). La nota define el precio, así que hay que comparar ventas por nota.
- Sin gradear: solo de vendedores con buena reputación y fotos claras del anverso y el reverso. Descontar un 5-10 % por riesgo de estado.
- Riftbound: el mercado de gradeadas aún es pequeño, así que se aceptan sin gradear para Overnumbered, Signature, Ultimate y Alt Art.
- Evitar las cartas con muy pocas ventas, donde el precio justo no es fiable, o rebajar mucho su confianza.

## 4. Sellado (20 % orientativo)
- Para guardar: comprar cerca del PVP o por debajo, con algún catalizador (que deje de imprimirse, chase fuertes, precedente).
- El Pokémon moderno tiene un EV de apertura/precio de solo 0,5-0,6 (pokemonpricetracker, 31-oct-2026): su precio lo sostiene la demanda del sellado, y es muy sensible a las reimpresiones de TPCi.
- Riftbound: el primer set (Origins) va un +87 % sobre su PVP al año. Spiritforged y Unleashed van un +20-27 % en 6-9 meses (en precios de EE. UU.).

## 5. Idiomas y canales
- Riftbound: solo inglés. Pokémon: inglés y japonés.
- Canales: Cardmarket, tiendas españolas y europeas, y eBay (gradeadas; con aduanas e IVA del 21 % si es de fuera de la UE). Nada de Wallapop ni Vinted.

## 6. Riesgos que vigilar siempre
- Reimpresiones (TPCi es agresiva; Riot, todavía por ver).
- Riftbound es un juego joven: el riesgo de que el juego no despegue se refleja en el escenario malo de todas sus oportunidades.
- La banlist y el metajuego mueven las singles jugables. Las de coleccionista (Signature, Overnumbered) dependen más del crecimiento general del juego.
- Concentración: aunque el presupuesto sea ilimitado, avisar si muchas oportunidades dependen del mismo factor de riesgo.
