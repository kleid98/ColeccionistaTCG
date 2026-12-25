# Registro de predicciones

Cada oportunidad que se recomienda se apunta aquí para revisarla en el futuro y calibrar las probabilidades.
Precios en EUR (Cardmarket `trend`, salvo que se indique otra cosa). Horizonte: 24 meses.

| Fecha | Juego | Producto/carta (idProduct) | Precio entrada | Escenarios (prob → precio 24m) | EV anual | Peor caso | Confianza | Revisión (fecha: precio, Δ) |
|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | Riftbound | K/DA Couture Collection Box EN (920098) | 178,1 € (trend 173,09 + 5) | 25 % → 450 · 40 % → 260 · 35 % → 150 | +17,9 % | -22,5 % | Baja | 2026-12-21: 178,61 €, +3,2 %. Escenarios corregidos ese día (ver abajo) |
| 2026-12-14 | Riftbound | Radiance Case EN (897516) | 566 € (trend 551,04 + 15) | 20 % → 1.260 · 45 % → 870 · 35 % → 540 | +16,3 % | -12,2 % | Media-baja | 2026-12-21: 520,68 €, -5,5 %. Escenarios corregidos ese día (ver abajo) |
| 2026-12-14 | Pokémon | Delta Reign Booster Bundle EN (903945) | 35,5 € (trend 32,48 + 3) | 25 % → 70 · 45 % → 55 · 30 % → 33 | +16,3 % | -14,5 % | Baja | 2026-12-21: 34,80 €, +7,1 %. Escenarios corregidos ese día (ver abajo) |
| 2026-12-14 | Riftbound | Radiance Booster Display EN (897515) | 95,6 € (trend 91,58 + 4) | 20 % → 210 · 45 % → 145 · 35 % → 90 | +15,6 % | -13,4 % | Media-baja | 2026-12-21: 94,74 €, +3,5 %. Escenarios corregidos ese día (ver abajo) |
| 2026-12-25 | Pokémon | Pitch Black Pokémon Center Elite Trainer Box EN (885543) | 98,59 € (trend 93,59 + 5) | 15 % → 260 · 45 % → 190 · 25 % → 110 · 15 % → 60 | +22,6 % | -44,0 % | Media-baja | Pendiente (primera revisión: 2026-12-27) |

**Cómo se usa**: se añade una fila solo cuando un producto pasa a 🟢 comprar. La revisión se hace los domingos y se sustituye la anterior,
no se acumulan. El EV de cada día queda en `datos/ev_historico.csv`, así que no hace falta repetirlo aquí.

## Corrección del 2026-12-21
Las 4 predicciones del 14-dic usaban escenarios demasiado optimistas: el caso normal partía de precios de EE. UU. y el caso malo
apenas bajaba del precio de compra. Se mantienen en la tabla tal como se registraron, porque sirven para medir el error, pero
**ninguna sigue recomendada**. Con los escenarios nuevos (precedentes en EUR) y el precio del 21-dic:

| Producto | EV anual al registrarla | EV anual corregido | Señal |
|---|---|---|---|
| Radiance Case | +16,3 % | +10,4 % | 🟡 cerca |
| Delta Reign Booster Bundle | +16,3 % | +11,7 % | 🟡 cerca |
| Radiance Booster Display | +15,6 % | +7,8 % | 🔴 no |
| K/DA Couture Collection Box | +17,9 % | +6,3 % | 🔴 no |

## Calibración
- Primera revisión útil de los escenarios: mediados de marzo de 2027 (3 meses). Antes, los cambios de precio son ruido para un horizonte de 24 meses.
- Señal "esperar" si cae más de un 3 % a 7 días: respaldada por el histórico (ver `conocimiento/principios.md` §2). Marcador diario anterior: 101 de 158 (64 %); se deja de llevar a mano.
- Error detectado el 21-dic: usar precios de EE. UU. como caso normal sin comprobar el precio europeo.

El registro diario de calibración hasta el 21-dic está en `archivo/predicciones-calibracion-2026.md`.
