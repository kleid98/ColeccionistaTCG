# Resumen de continuidad

> Este archivo permite seguir el proyecto en una conversación nueva sin haber visto la anterior. Solo guarda el resumen más reciente.
> Generado el 2026-12-21, por la noche.

## 1. Qué es y en qué punto está

Analista de inversión en cartas coleccionables para Ale (España, EUR): **Riftbound** como foco y **Pokémon TCG**. Cada día revisa el
mercado, aprende algo y avisa de las compras con mejor valor esperado (EV) a 24 meses. Funciona solo, con dos tareas programadas en
claude.ai que trabajan sobre este repositorio (`kleid98/ColeccionistaTCG`, rama `main`).

El 21-dic-2026 se revisó el proyecto entero y se aplicaron 6 de las 7 mejoras propuestas. Todo está subido a `main` (commit `4dcdb94`).
**La rutina nueva todavía no se ha ejecutado nunca**: se estrena el 22-dic a las 8:37. Con los escenarios corregidos, **nada supera el listón**.

## 2. Decisiones clave y por qué

El perfil completo (presupuesto ilimitado, idiomas, canales, listón, horizonte) está en `CLAUDE.md`. Lo que conviene saber además:

- **Listón del +15 %/año**: Ale lo bajó desde el 20 % el 13-dic.
- **Se recomiendan tanto cartas como sellado** (Ale, 21-dic). El 80/20 es orientación para la cartera, no un filtro.
- **Idiomas: inglés, español, japonés y chino, y todo EV con su idioma** (Ale, 21-dic por la noche; primero dijo solo inglés y español, y después
  añadió japonés y chino). Riftbound no existe en español. Con `*`, el precio de Cardmarket mezcla o puede mezclar idiomas. **En chino se siguen 5
  productos, aún sin EV, y en español no hay ninguno**: faltan precedentes de reventa en EUR. Para el español se usa `precio_manual_eur`.
- **La mejora 3 no se aplicó porque Ale la rechazó** ("quiero que me recomiendes tanto cartas como sellado"). Consistía en filtrar las cartas
  con precios sin movimiento y buscar ventas reales, también de gradeadas. No aplicarla sin que lo pida.
- **Escenarios con precedentes en EUR, no de EE. UU.**: el EV anterior era demasiado optimista. Lorcana sets 2-6 están a 0,8-1,2 veces su PVP en
  EE. UU., pero a unas 0,6 en Cardmarket. El caso malo ahora es malo de verdad.
- **Prueba de prudencia**: solo es 🟢 si aguanta el 15 % al pasar 5 puntos de probabilidad del mejor escenario al peor. Evita recomendar
  productos que dependen de una probabilidad puesta a ojo.
- **El EV lo calcula el script, no la IA a mano**, para que sea coherente de un día a otro.
- **Radiance Case y K/DA Couture dejaron de recomendarse el 21-dic**: de +19,6 % a +10,4 %/año y de +16,1 % a +6,3 %/año. Las 4 predicciones del
  14-dic siguen registradas tal cual para medir el error.
- **Mensaje de una línea los días sin novedades**: los avisos llevaban semanas repitiendo los mismos productos.

## 3. Qué se ha creado

**En el repositorio** (la tabla de quién escribe cada archivo está en `CLAUDE.md`):
- `scripts/cardmarket.py`: descarga los precios oficiales, guarda la foto diaria y genera los informes de datos. Es lo único que hay que ejecutar.
- `scripts/ev.py`: EV, señales, watchlist y cartera. Lo usa el anterior.
- `datos/cardmarket/seguimiento.json`: productos vigilados y sus escenarios (propios en `esc`, compartidos en `clase`).
- `datos/cartera.json`: compras de Ale. **Está vacío.**
- Generados por el script, no editar a mano: `watchlist.md`, `cartera.md`, `datos/cardmarket/ultimo.md`, `datos/ev_historico.csv`.
- `conocimiento/principios.md` (v3) y `conocimiento/aprendizajes.md` (resumido por temas), `predicciones.md`, `informes/`.
- `archivo/`: versiones antiguas de la watchlist, los aprendizajes y la calibración.

**Tareas programadas** (claude.ai/code/routines), ambas activas y con Opus 5.6:

| Tarea | ID | Cuándo (hora de Madrid) |
|---|---|---|
| Coleccionista TCG diario | `trig_01UJnNhHQMAUYuXJGVmyaS75` | Cada día, 8:37 |
| Resumen semanal TCG | `trig_01BjwN9fDHtFKd7mMojuE7KC` | Domingos, 10:42 |

Sus instrucciones remiten a `CLAUDE.md` (la diaria aún tenía el texto viejo del 20 %; corregida el 21-dic por la noche): para cambiar la rutina, basta con cambiar ese archivo. Cada ejecución empieza una sesión nueva.

## 4. Configuración y credenciales

No hay ninguna clave ni contraseña: los archivos de precios de Cardmarket son públicos. El acceso de las tareas al repositorio lo dio Ale
añadiéndolo a cada tarea en claude.ai/code/routines.

## 5. Pendiente

1. **Comprobar la ejecución del 22-dic**: que haya un `informes/2026-12-22.md`, que se haya subido a `main`, que haya estudiado 2 cartas y 2 productos
   sellados nuevos, y que el mensaje siga el formato nuevo.
2. **Saber si Ale ha comprado algo**: se le ha preguntado dos veces y aún no ha contestado. Hacen falta producto, idioma, cantidad, fecha y precio total con envío.
3. **Ampliar las cartas con escenarios**: solo hay 4, todas de Riftbound y ninguna de Pokémon. Lo irá haciendo la rutina.
4. **Mediados de marzo de 2027**: primera revisión útil de las predicciones.

No hay nada a medias.

## 6. A tener en cuenta

- **La web de Cardmarket bloquea los accesos automáticos.** Un intento de entrar como si fuera un navegador fue rechazado por los permisos. Usar solo
  los archivos oficiales; tampoco Bright Data para saltarse el bloqueo. Su API no admite solicitudes nuevas.
- **Los mismos archivos existen para otros juegos** (18 One Piece, 19 Lorcana, 21 Star Wars Unlimited). De ahí salen los precedentes en EUR.
- **Faltan días en el histórico de precios** casi siempre porque Cardmarket no regenera la guía cada noche; no es un fallo del script. El 7-dic tampoco
  hay informe, y no se investigó por qué.
- **Si las tareas dejan de subir informes (error 403)**, mirar primero si el repositorio sigue añadido en cada tarea. Eso solo lo puede arreglar Ale. Pasó
  en noviembre, y se perdieron los informes del 2 al 9 y el resumen de la semana 47.
- **Precios viejos en cartas**: el `trend` no se mueve sin ventas (319 de 427 cartas de Riftbound iguales entre el 15 y el 21-dic). Compararlo con low, avg7 y avg30.
- **Las probabilidades siguen siendo estimaciones**, sobre todo en cartas. Algunos casos malos de Pokémon son supuestos, y así consta en su motivo.
- **No está garantizado que un día sin novedades no llegue notificación**: solo se acorta el mensaje.
- Volver a ejecutar el script el mismo día regenera la foto del histórico sin cambios reales; si solo se está probando, descartar ese archivo antes del commit.

## 7. Preferencias de Ale

Las de inversión están en `CLAUDE.md`. Además:
- Responder siempre en español, claro y directo.
- Trabaja directamente sobre `main`; no crear pull requests salvo que lo pida.
- Cuando pide "propón", primero la propuesta y después aplicar lo que confirme.
- No sugerir cómo ni cuándo vender: lo decide Ale.
