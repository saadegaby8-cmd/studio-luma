# Studio Luma — Guía para publicarlo (desde la tablet)

Este paquete es tu app de generación de imágenes, **separada de ML×TN Sync**,
lista para correr sola en su propio host y dominio.

## 🎬 Cine 1.5: Kling O3 por Higgsfield (con referencias)

**Una sola película · Kling O3 (Higgsfield)**: el mismo Kling O3 con tus caras y tus prendas como referencia (elementos), pero por Higgsfield, ~US$0,071/s (por fal ~US$0,112/s). Tomas de 15 s encadenadas desde el último cuadro. La ruta del modelo se prueba sola (`kling-video/o3/pro/reference-to-video` y parecidas; una ruta que no existe no cobra); si Higgsfield la tiene en otra, se carga en `HIGGSFIELD_KLING_O3`.

## 🎬 Cine 1.4: precios reales de Seedance y Kling 3.0 en una sola película

- **Seedance 2.5 por resolución** (lo que cobró Higgsfield con el 30 % de la cuenta): 480p ~US$0,17/s (borradores), **720p ~US$0,32/s** (20 s = US$6,46), 1080p ~US$0,65/s (estimado). Se elige en el paso 3.
- **Una sola película · Kling 3.0 (Higgsfield)**: lo más barato (~US$0,05–0,10/s), tomas de 15 s de corrido encadenadas desde el último cuadro. Ojo: por la API de Higgsfield, Kling 3.0 sólo recibe el primer cuadro y el texto: los personajes que aparecen después salen descriptos, no con sus caras ni sus prendas exactas. Ideal para borradores del recorrido.
- **Sin texto en la imagen**: el cierre (título y logo) lo pone sólo la placa final; el video ya no escribe "Summer Season" encima.

## 🎬 Cine 1.3: UNA SOLA PELÍCULA (el prompt es la película)

El modo principal de Cine ahora es **una sola película**: la escena y la **línea de tiempo segundo a segundo** van en UN prompt, con las referencias de tu elenco (cada personaje con su cara y su cuerpo con la prenda), y el video sale **de corrido, sin cortes ni cambios de plano**. **Sólo se dibuja y se aprueba el primer cuadro** (de ahí arranca); los demás puntos del director son la línea de tiempo (se editan como texto).

- **Kling O3 (fal)**: tomas de hasta 15 s; la siguiente arranca en el **último cuadro filmado** de la anterior, así el dron no corta nunca. Acepta sus caras.
- **Seedance 2.5 (Higgsfield)**: hasta 30 s de corrido. Prueba primero con sus caras; si el filtro de ByteDance las rechaza, va de nuevo sólo con sus cuerpos con la prenda (sin cara).
- **Punto a punto** (el modo de antes: cada punto dibujado y filmado de uno al siguiente) queda como opción.

## 🎞 Cine 1.2.1: sin collages

Gemini pegaba el dibujo del punto anterior (la vista aérea) como fondo detrás de la modelo parada en la arena: un collage, con la playa encima de la montaña. Ahora el punto anterior sólo se usa de referencia cuando la cámara está más o menos igual y no hay gente; el mundo se mantiene por la descripción. Cada pedido dice dónde está la cámara (a qué altura, a qué distancia, hacia dónde mira, qué lente) y que es UNA foto real desde ahí, con el horizonte y la escala que corresponden. El inspector ahora también marca los collages (fondo pegado, horizonte que no coincide, escalas imposibles) y el punto se rehace solo.

## 🎞 Cine 1.2: Seedance 2.5 en UNA toma (por Higgsfield)

En "Motor del video" está **Seedance 2.5 · Higgsfield**: en vez de filmar de punto a punto, hace **una sola toma de corrido de hasta 30 s** con todos los puntos aprobados como referencia y la **línea de tiempo en segundos** en el pedido ("0 s: arranca en el punto 1; 0-5 s: el dron pasa la montaña y llega al punto 2; 5-10 s: …"). Si la película dura más de 30 s, se hacen tomas de hasta 30 s que arrancan donde terminó la anterior.

**Ojo:** Seedance es de ByteDance y su filtro rechaza referencias con caras fotorrealistas que parecen personas reales (por fal ya las rechazó). Por Higgsfield puede pasar o no: si la rechaza, Cine lo dice claro y no prueba otro motor por su cuenta (un pedido rechazado normalmente no se cobra). Cuesta ~US$0,175 por segundo (por fal sería ~US$0,47, por eso va por Higgsfield). Si la ruta del modelo en Higgsfield cambia, se carga en la variable `HIGGSFIELD_SEEDANCE25`.

## 🎞 Cine 1.1: tus personajes y tus prendas de verdad, la acción que pediste, motores y la placa con tu logo

Lo que fallaba en el primer comercial y cómo quedó:

- **Caras y prendas**: cada personaje que se ve en un punto lleva ahora TODAS sus referencias: su cara HD, su perfil y su retrato, su cuerpo con la prenda de frente y de espalda (probador) y la foto real de la prenda, más su descripción. El pedido dice cuántas personas hay y quiénes (nadie de más). El punto anterior sólo se usa para el paisaje (se le dice que ignore a la gente).
- **El inspector de elenco** revisa TODOS los puntos con gente: que cada uno sea él o ella (cara y pelo), que tenga SU prenda, que no haya gente de más y que haga la acción pedida; si no da la nota, el punto se rehace una vez con sus correcciones. Si se ve una sola, también pasa el inspector de Fotos (la prenda con lupa y la anatomía).
- **La acción la manda el texto, no el 3D**: la guía del set ahora sólo da la cámara (posición, altura, ángulo, lente). El director sigue la idea al pie de la letra, escena por escena (la pareja SOBRE el yate en la bahía, la surfer SURFEANDO una ola) y nombra en cada punto a todos los que se ven. En el set hay **yate de lujo**, **tabla de surf**, **ola** y la pose **surfeando**, y los personajes pueden estar en altura (sobre la cubierta).
- **Motores**: los puntos con **Gemini** o **Marketing Studio de Higgsfield** (más barato); el video con **Kling O3 por fal** (llega exacto al punto siguiente: plano continuo) o **Kling 3.0 de Higgsfield** (más barato: arranca en el punto pero no llega exacto al siguiente). Higgsfield aparece si cargaste la clave.
- **La placa final**: tu **logo grande** entrando con el **título** (ej. SUMMER SEASON 2027) y la línea, al final del comercial. El logo se sube desde el paso 3 ("⬆ Subir / cambiar mi logo"; es el mismo de Comerciales y Reels).

## ⚡ Probador más rápido

El probador (su cuerpo sin cabeza con la prenda: frente, espalda y 3/4) ahora sale **en una sola imagen de Gemini con las 3 vistas juntas** (como la hoja del retrato) y se corta en 3: misma prenda y misma luz en las tres, y en segundos en vez de minutos. Si Gemini no la hace, va Seedream como antes pero con **las 3 vistas a la vez** (antes iban una atrás de la otra). El control de que no asome la cabeza también corre en paralelo. Calidad: 4K (variable `PROBADOR_CALIDAD`).

## 🎞 CINE: de una idea a un corto o un comercial (menú aparte, /cine)

**Dónde:** la pestaña **🎞 Cine** de la barra.

1. **La idea**: la escribís como se la contarías a un director ("comercial de mi temporada de verano: empieza con el dron muy alto en el cielo, una playa paradisíaca al atardecer, baja a toda velocidad, recorre la isla y se posa sobre mis personajes con los trajes de baño…"). Elegís si es comercial o corto, la duración (15 a 60 s), si lleva voz en off, y **el elenco**: cada personaje (con retrato aprobado) con su prenda y su color de Mis prendas.
2. **🎬 El director arma la película** (Claude): el **mundo** (lugar, época, hora, atmósfera), la **luz**, el **set 3D** (mar, isla, arena, palmeras, rocas, sombrillas, reposeras, cabaña, barco, muelle, sol, árboles, edificios, muebles…), dónde está cada personaje y su pose, y el **recorrido de la cámara**: **puntos clave** en el tiempo (el dron muy alto → baja sobre el agua → se posa sobre cada personaje…). Entre puntos la cámara vuela de corrido (3 a 10 s); un punto puede ser un ✂ corte. También la voz en off y el cartel final.
3. **🌍 El set 3D** (en otra pestaña): el mundo con sus objetos, los maniquíes de tu elenco (cada uno de un color) y la **línea dorada del dron**. Podés sumar, mover, girar, agrandar o borrar objetos, mover personajes y cambiarles la pose, cambiar la luz, ver desde la cámara de cada punto y **📍 guardar la cámara** donde la dejes. **▶ Volar el recorrido** es el animatic (el vuelo entero, con sus tiempos) y **⏺ Bajar en video** lo graba. **✓ Usar como guía de todos los puntos** guarda la vista de cada punto como guía de su dibujo.
4. **Los puntos clave** se dibujan con Gemini en estilo cine (fotograma de comercial, cámara de cine, lentes anamórficos), con la guía del 3D, el punto anterior (el mismo mundo y la misma luz) y, para cada personaje que se ve, su **Cara HD**, su cuerpo con la prenda (probador) y la foto real de la prenda. Si se ve una sola de cerca, pasa el inspector de Fotos. Los aprobás (o corregís y ↻).
5. **🎥 Filmar**: cada tramo arranca **exacto** en un punto y termina **exacto** en el siguiente (Kling O3 por fal, con foto de inicio y de final y las caras de quienes aparecen como elementos): unidos, **un solo plano continuo**. Después, el color y el grano de cine, la voz en off y el cartel final (y tu logo, si querés). ~US$0,11 por segundo de video + ~US$0,10 por punto.

Por ahora sale en vertical (9:16), para Instagram.

## 🎞 Storyboard: modo Cine (storyboard v2.0.0)

Al crear el storyboard elegís la **Cámara**: **📱 Celular** (real, como una creadora, como hasta ahora) o **🎬 Cine** (como un comercial de lencería de alta gama). En Cine:

- **El director** escribe con lenguaje de cine: travelling hacia ella, steadicam, arcos alrededor, grúa desde arriba, detalles con poco foco; nada de trucos de celular como tapar la cámara.
- **Los cuadros** se piden como fotogramas de un comercial filmado con cámara de cine y lentes anamórficos: luz con intención, fondo desenfocado, un leve halo en las luces, grano fino de 35 mm y color de cine (la piel real y la prenda nítida, como siempre).
- **El video** se pide con cámara de cine a 24 cuadros, movimientos suaves sin temblor (cada movimiento del cuadro pasa a su versión de cine: se acerca → travelling lento, gira alrededor → arco, en mano → steadicam, etc.).
- **En el montaje**: 24 cuadros, un poco más de contraste, colores algo más suaves y cálidos, grano de película y una viñeta suave.

Se puede cambiar después en el paso 4 ("Cámara del reel"): el color de cine se aplica al volver a unir; para que los cuadros y el video cambien, hay que rehacerlos y volver a filmar.

## 🎬 Escena 3D del reel + animatic (storyboard v1.9.0)

En el Storyboard, **🧍 Escena 3D y animatic** abre el Estudio 3D con **todo el reel**: abajo, una línea de tiempo con los momentos (sus segundos). Es **una sola escena** (tu lugar de fondo, la luz) con **una cámara por momento**: así todos los cuadros comparten el mismo espacio y la misma luz.

- **🎬 El director arma la escena**: lee el storyboard y, para cada momento, ubica a la modelo, elige su pose de **inicio** y de **final** (si se mueve: de espalda → se da vuelta, de pie → presenta el precio…), la cámara (desde el plano y el ángulo del cuadro) y la **luz** de todo el reel. Una llamada a Claude, centavos.
- **▶ Ver animatic**: el reel en movimiento, cada momento en sus segundos, el maniquí pasando de la pose de inicio a la de final y la cámara con su movimiento (se acerca, se aleja, gira alrededor, paneo, la acompaña, en mano). **⏺ Bajar en video** lo graba y lo baja (webm).
- Por momento: **▶ Inicio / ⏹ Final** (qué pose estás editando), **✕ Sin final**, las poses armadas, mover partes, **⇋ Espejo** (la pose del otro lado), la cámara (ángulo, plano, lente, **inclinada**, movimiento).
- **La luz**: ventana de costado, atardecer dorado, luz de aro, estudio suave o de noche con velador. Se ve en el maniquí y va en el pedido de **cada cuadro y de cada video**.
- **✓ Usar en todos los cuadros**: la foto de inicio de cada momento queda como **guía de pose y cámara** de su cuadro (con la descripción de la cámara y de las poses de inicio y final). Después, en el storyboard, "🎨 Dibujar los que faltan".

El "🧍 Pose 3D" de cada cuadro abre la misma escena en ese momento. Todo el 3D corre en tu navegador.

## 🧍 Estudio 3D: armá la pose y la cámara con un maniquí (storyboard v1.8.0)

Como los "film studios" de IA: en cada cuadro del Storyboard, **🧍 Pose 3D** abre el Estudio 3D (en una pestaña nueva). Ahí:

- **El maniquí** (gris, articulado, con nariz para ver hacia dónde mira): tocás una parte (brazo, codo, mano, cabeza, pecho, cintura, piernas…) y la girás con el aro. O elegís una **pose armada**: de pie, mano en la cadera, presenta el precio con la palma, señala al costado, de espalda mirando por sobre el hombro, se acomoda el bretel, mano en el pelo, selfie en el espejo, camina, sentada, de rodillas, acostada.
- **Moverla / girarla** en el lugar, y **otro maniquí** si querés dos personas.
- **La cámara**: a los ojos, desde abajo, desde arriba, cenital o desde atrás; detalle, primer plano, medio, americano o entero; el **lente** (16 a 85 mm); y la girás arrastrando. Siempre ves el encuadre 9:16 tal cual sale.
- **Tu lugar de fondo** (de Mis lugares), para ubicarla en el espacio.

**✓ Usar esta pose en el cuadro** guarda una foto de la escena como **guía de pose y cámara**. Al dibujar ese cuadro (↻), Gemini la recibe primero, rotulada como guía (la pose, el lugar en el cuadro y el ángulo, no el cuerpo ni la ropa ni el lugar), junto con su cara, la prenda y tu lugar de siempre, y la pasa el inspector. La escena queda guardada en el cuadro para retocarla; "Quitar" vuelve al plano y ángulo de antes. Todo el 3D corre en tu navegador: no cuesta nada extra.

## 🗣 Storyboard: momentos en que habla a cámara (storyboard v1.7.0)

Al crear el storyboard está tildado **"🗣 Que hable a cámara"**: el director elige 1 o 2 momentos (el gancho y/o el cierre) en que ella **le habla a la cámara**, de frente, en primer plano o plano medio, y escribe **qué dice** en cada uno. Esos cuadros se aprueban igual que el resto (su cara, la prenda, tu lugar), se filman desde el cuadro aprobado y después se le **sincroniza la boca** con su voz (el mismo lip-sync de Filmado, Sync 2 Pro, ~US$0,08/s). Si el lip-sync falla, su voz va igual encima, sin mover la boca, y el cuadro lo dice.

**La voz por momento.** Con momentos que hablan, la voz ya no es una narración corrida: cada momento tiene **lo que dice** (a cámara o en off), y cada parte cae justo en su momento; los subtítulos también. En cada cuadro: **🗣 Habla a cámara** (sí/no) y el texto; si es mucho texto para sus segundos, avisa. Cambiar lo que dice un momento que habla obliga a refilmarlo (la boca tiene que decir lo nuevo). Sin momentos que hablan, todo sigue como antes (una sola voz en off).

## 🧍 Mis personajes en Fotos

Los personajes (Personajes → ficha, con retrato aprobado) ahora aparecen en **Fotos** como modelos, primero en la grilla y con 🧍 adelante del nombre, y también en el selector de modelo de cada pieza del set. Al elegir uno, además de su retrato viajan su **Cara HD** (cara, ojos y perfil, si están aprobadas) y su **cuerpo entero**, rotulados como la misma modelo: los rasgos salen mucho más fieles que con una sola foto de avatar. Para Seedream va directo su cara HD. Los avatares de siempre siguen igual.

## 🖐 Storyboard: el precio aparece sobre su mano (storyboard v1.6.0)

Si le diste un precio al director, un momento de frente lo **presenta con la mano**: en su línea de tiempo, en un segundo dado, ella levanta la mano abierta al costado (palma para arriba, como mostrando algo que flota) y sonríe. Al unir el reel, se busca **dónde quedó su mano** en el video filmado y el precio aparece **justo sobre la palma**, con un pop y subiendo apenas. Lo mismo para talles o promo señalando con el dedo.

En cada cuadro: el cartel, **en qué segundo aparece** y **🖐 Lo presenta con la mano** (sí = sobre su palma; no = entra deslizándose de costado). Si en el video no se le ve la mano levantada, el cartel entra de costado y el cuadro lo avisa: sumá a la línea de tiempo que levanta la mano. Si refilmás el momento, la mano se vuelve a buscar.

## 🎯 Storyboard: cuadro final cuando se da vuelta + inspector de identidad (storyboard v1.5.0)

**El problema:** un momento que arrancaba de espalda perdía el peinado y la cara al darse vuelta. El cuadro de arranque no mostraba su cara, así que el video la inventaba al girar; y el pelo visto de atrás lo inventaba Gemini.

**Cuadro final.** Si un momento arranca de espalda (o con la cara fuera de cuadro) y se da vuelta, el director le pone un **cuadro final**: el último segundo, ya girada, dibujado con su **Cara HD** y con el cuadro de arranque como referencia (mismo lugar, luz, prenda y peinado). Lo aprobás junto con el de arranque, y el video va **del primero al final** (Kling O3 por fal con foto de inicio y de final y su cara de referencia). Se puede agregar o sacar a mano ("🎯 Termina con…", vacío = sin final) y rehacer sólo el final ("↻ Final").

**Por fal cuando arranca sin cara.** Higgsfield (imagen a video) sólo recibe el cuadro de arranque. Si ahí no se le ve la cara (de espalda o un detalle) o el momento tiene cuadro final, ese momento se filma por fal aunque hayas elegido Higgsfield, y el cuadro lo avisa.

**El pelo visto de atrás.** Los cuadros de espalda piden el mismo peinado y color de pelo de las referencias (sin raíces oscuras inventadas, mismo rodete o colita, mismos mechones).

**Inspector de identidad.** Además del de la prenda y la anatomía, cada cuadro con ella pasa por un inspector de identidad: su cara (rasgos, pecas, lunares), el color del pelo (raíces incluidas), el peinado, el maquillaje y las joyas, contra su Cara HD y el primer cuadro del reel. Si no da la nota, se rehace una vez con lo que encontró.

## 🎬 Storyboard por momentos: el director pregunta, la ficha de la prenda, el inspector y los carteles (storyboard v1.4.0)

**Momentos de 3 a 5 s, sin segundos pagados de más.** El reel ya no son cuadros de 2 s (Kling cobra 3 s como mínimo, así que se pagaba de más): ahora son momentos de 3, 4 o 5 s. Cada uno tiene su foto de arranque (el cuadro que aprobás) y su **línea de tiempo** ("0-2 s: gira la cadera · 2-4 s: mira por sobre el hombro"). Se filma **de corrido** desde esa foto, siguiendo la línea, y dura exactamente lo que se paga. Entre momentos hay corte. Un reel de 15 s son 3 a 5 momentos; si uno sale mal, se refilma sólo ese. Todo se pide **sin sonido** (con sonido Kling cobra 1,5x).

**El director pregunta primero.** "Empezar" hace que Claude mire la prenda, el lugar y el retrato de ella, y te pregunta: el pelo, el maquillaje, las uñas y las joyas (siempre), y, si faltan, el precio, los talles, la promo y el cierre. Tocás una opción o escribís, y "Escribir el storyboard con esto". Su look queda escrito (paso 3 → "💇 Su look") y va en **todos** los cuadros y en el video.

**La prenda como en Fotos.** Cada color de la prenda tiene su **ficha técnica** (la misma que arma Fotos: tela, color, estampa, escote, costuras, espalda y errores a evitar; se hace una vez y queda guardada). Los cuadros llevan la ficha y las reglas de fidelidad de tela, costuras, herrajes y escote de Fotos; el video lleva la ficha en inglés y el prompt negativo.

**El inspector de Fotos.** Cada cuadro dibujado pasa por el inspector (prenda contra las fotos reales y anatomía). Si no llega a la nota mínima (la de Ajustes, 7 por defecto), lo rehace **una vez** con sus correcciones y se queda con el mejor. El cuadro muestra la nota y lo que encontró.

**Motion: carteles, precio y cartel final.** Cada momento puede tener su **cartel en pantalla** (precio, talles, promo: el director sólo los pone con datos que le diste). En el paso 4: carteles sí/no, **cartel final** (título y llamado, por defecto el precio y "Escribinos por DM"), el **precio**, el **golpe en los cortes** y **tu logo** (el que subiste en Filmado → Motion). Cambiar esto no vuelve a filmar: "✂️ Volver a unir".

**Filmar uno solo.** Cada cuadro aprobado tiene "🎬 Filmar solo este (~US$…)" con su precio (segundos × precio del motor).

## 🎨 Storyboard: Marketing Studio de Higgsfield como motor de cuadros (storyboard v1.2.0)

- **Motor de los cuadros** (paso 2): **Gemini (Nano Banana)**, ~US$0,10 por cuadro, o
  **Marketing Studio · Higgsfield**, desde ~US$0,011 por cuadro (`HIGGSFIELD_PRECIO_MS`).
- **Marketing Studio recibe exactamente lo mismo que Gemini**: el mismo pedido, con el rol de
  cada imagen, y las mismas referencias en el mismo orden (lugar, primer cuadro, probador,
  foto real, Cara HD), hasta 16. Va por `marketing-studio/image` en 9:16, `2k` y calidad `high`
  (`HIGGSFIELD_MS_RESOLUCION`, `HIGGSFIELD_MS_CALIDAD`).
- **Para comparar**, cada cuadro tiene **⇄ Con …**, que lo rehace con el otro motor, y
  **↶ Anterior**, que vuelve a la imagen de antes (se puede ir y volver). Cada cuadro dice con
  qué motor salió.
- **Si Marketing Studio falla en un cuadro**, sale con Gemini (y si Gemini lo rechaza, con
  Seedream), y el cuadro lo avisa.
- Ojo: los modelos tipo GPT Image suelen ser más estrictos con la lencería puesta. Comparalos
  con tus propios cuadros.

## 🔑 Higgsfield: el video del Storyboard, más barato (storyboard v1.1.0)

**La clave** se puede **pegar en la app**: Storyboard → paso 4 → "🔑 Cargar o cambiar la clave de Higgsfield" (Key ID y Key Secret, o los dos juntos con ":"). Queda guardada en tu cuenta, el secreto no se vuelve a mostrar y tiene prioridad sobre Railway. "Probar la clave" dice si no la encuentra, si Higgsfield la rechaza (con su mensaje) o si anda.

**O** se carga en Railway → Variables:
- `HIGGSFIELD_KEY_ID` y `HIGGSFIELD_KEY_SECRET`, o bien `HIGGSFIELD_API_KEY` con `ID:SECRETO`.

En el Storyboard (paso 4) está **🔑 Probar la clave de Higgsfield**.

**Motor del video**, elegible en el paso 4:

| Motor | Precio | Cómo filma |
|---|---|---|
| **Kling 3.0 Pro · Higgsfield** (por defecto si hay clave) | US$0,095/s | El cuadro aprobado es el primer cuadro (`image_url`), y el pedido dice sólo qué se mueve. |
| **Kling 3.0 Standard · Higgsfield** | US$0,071/s | Igual, más barato. |
| **Kling O3 · fal** | US$0,112/s | Además recibe a ella y a la prenda como referencias. |

- Si Higgsfield falla en un tramo, ese tramo sale por fal y el cuadro lo avisa.
- Con el descuento de Higgsfield ("Select models", 3 modelos) los precios bajan a la mitad.
  Conviene elegir **Kling 3.0 Pro (imagen a video)**, Kling 3.0 Standard y Kling O3.
- Las rutas se pueden cambiar sin tocar código: `HIGGSFIELD_KLING_PRO` y `HIGGSFIELD_KLING_STD`.
  Los precios, con `HIGGSFIELD_PRECIO_PRO` y `HIGGSFIELD_PRECIO_STD`.
- Los cuadros siguen con **Gemini** (Higgsfield no tiene Nano Banana). Soul 2 con Soul ID queda
  para comparar más adelante.

## 🎬 Storyboard: la base de los videos hiperrealistas (storyboard v1.0.0)

**Dónde:** Reels → **🎬 Storyboard (hiperrealista)**, o la pestaña **🎬 Storyboard** de la barra
de arriba.

**Antes de arrancar**, cargá los activos:
- **la modelo con su Cara HD aprobada** (Personajes → ficha);
- **la prenda en Mis prendas, con su probador** (el cuerpo sin cabeza con la prenda; si falta,
  se hace solo la primera vez);
- **tu lugar en Mis lugares** (fotos del lugar vacío).

**El flujo:**
1. **Qué reel querés**: elegís la modelo, la prenda y sus colores, el lugar, la duración (10,
   15, 20 o 30 s) y una idea opcional. Tocás **✍️ Escribir el storyboard**.
2. **El guion segundo a segundo**: Claude escribe los cuadros, de 1 a 3 s cada uno.
   - Cada cuadro tiene su plano, su ángulo, su cámara, qué se ve y qué se mueve.
   - Además escribe su voz corrida.
   - Reglas: cada cuadro cambia de plano y de ángulo, hay detalles de la tela, su cara aparece
     cada 5 s, y la prenda siempre va con volumen.
3. **El storyboard**: **Gemini (Nano Banana)** dibuja cada cuadro en 9:16 combinando, rotulados:
   - tu lugar (la foto se saca adentro de ese lugar);
   - su cuerpo con la prenda (probador de frente, espalda y costado, más la foto real);
   - su cara en 4K (Cara HD de frente, macro de ojos y piel, perfil);
   - desde el segundo cuadro, el primero como referencia de la misma sesión (pelo, maquillaje,
     luz).

   Si Gemini rechaza un cuadro (filtro), lo dibuja Seedream y el cuadro lo avisa.
   - **🧪 Dibujar los 3 primeros (prueba)**: para ver la calidad antes de pagar todo
     (~US$0,10 por cuadro).
   - En cada cuadro podés cambiar qué se ve, el plano, el ángulo y los segundos (queda marcado
     para volver a dibujar). También **↻ Rehacer** con "qué corregir", **⬆ Mía** (subir tu
     imagen) y **✓ Aprobar**.
   - **Nada se filma hasta aprobar todos los cuadros.**
4. **El video**: cada cuadro aprobado es el **primer cuadro exacto** de su tramo.
   - Kling sigue desde esa imagen 3 s, con ella y la prenda como referencias, y se corta a los
     segundos del cuadro.
   - Se une con cortes secos, subtítulos y **su voz** (la de su ficha: MiniMax o la clonada).
   - Va a tu Drive. ~US$0,34 por cuadro (un storyboard de 12 s con 6 cuadros ≈ US$2).
   - **✂️ Volver a unir** rehace el montaje (por ejemplo si cambiaste la voz) sin volver a filmar.

## 📸 Toma única: cada video arranca de una foto clave suya (filmado v3.10.0)

En la primera prueba real con Kling la línea de tiempo funcionó (cortes, ángulos, detalles, Mi
lugar), pero **la cara se perdió** y el negro salió gris. El motivo: el video arrancaba de cero y,
con 7 cortes en 15 s, la identidad se diluía. Ahora:
- **Cada video arranca de una foto clave** de su primer tramo, hecha con la Cara HD, el probador
  y Mi lugar (se revisa y se puede rehacer o arreglarle la cara). Kling sigue desde ese cuadro y
  el prompt le pide mantener esa cara idéntica.
- **Videos más cortos, de 5 a 8 s** (`FILMADO_SEG_VIDEO_TOMA`), para que la cara se "recargue"
  seguido.
- **Los cortes caen en un tramo donde se le ve la cara** (primer plano, plano medio, americano,
  entero o espejo; ni de espaldas, ni cenital, ni por sobre el hombro). El plan de Claude pide un
  tramo así cada 5 a 8 s.
- **Sólo esos tramos llevan foto clave**: 3 o 4 por reel (~US$0,11 cada una), no una por tramo.
- **El flujo**: armar el plan → 📸 Hacer las fotos clave → revisarlas → 🎥 Filmar.

## 🎬 La toma única pasa a Kling 3.0 (filmado v3.9.0)

**Seedance (2.0 y 2.5) por fal rechaza cualquier cara fotorrealista en las referencias**:
"likenesses of real people", aunque la cara sea de IA. Es una política de ByteDance contra los
deepfakes y no se puede (ni se debe) esquivar.

Por eso "Una toma, segundo a segundo" ahora filma con **Kling 3.0**, que sí acepta su cara:
- **Videos de hasta 15 s**: un reel de 20 s son 2 videos y uno de 30 s, 2 o 3.
- **El mismo prompt**: la línea de tiempo segundo a segundo con plano, ángulo, movimiento y
  micro-acción, compacta para entrar en lo que acepta Kling.
- **Las referencias**:
  - ella como @Element1 (Cara HD de frente, retrato y cuerpo sin cara);
  - la prenda como @Element2 (el probador y una foto real);
  - Mi lugar como @Image1.
- **Los videos se reparten** para que no quede uno de 1 s al final.
- **Mucho más barato**: ~US$0,11 por segundo (un reel de 20 s ≈ US$2,50).

Seedance 2.5 sigue en la lista de motores, pero sólo sirve para tomas sin ella (la prenda sola).

## ⏳ Filmado: el plan se arma en segundo plano (filmado v3.8.1)

Antes, mientras Claude armaba el plan, la página quedaba esperando colgada. Con muchas tomas eso
podía tardar varios minutos y, si la conexión se cortaba, la ruedita giraba para siempre. Ahora:
- El plan se arma **en segundo plano** y se ve un reloj ("Claude está armando el plan… 1:05").
  Podés recargar o dejar la página: al volver, sigue contando y aparece el plan cuando termina.
- Claude piensa el plan en modo **"medio"** (antes "alto"): sale igual de bueno en la mitad del
  tiempo. Se cambia con `FILMADO_ESFUERZO_PLAN=high` en Railway.
- En los modos sin fotos clave no escribe los textos de las fotos (menos para escribir, más rápido).
- Si falla, lo dice con el motivo; si Claude no está disponible, va la plantilla editable.

## 🎬 Una toma, segundo a segundo (Seedance 2.5) y la voz por fal (filmado v3.8.0, personajes v1.11.0)

### Una toma, segundo a segundo
El reel ya no se arma con muchos videos sueltos: **UN video de Seedance 2.5 de hasta 30 s**
cuyo prompt es una **línea de tiempo segundo a segundo**. Cada tramo tiene su plano, su ángulo,
su movimiento y su micro-acción, con un corte seco entre tramo y tramo:

    [0s-1s] plano detalle, a la altura de los ojos, se acerca despacio: sus dedos recorren el encaje
    [1s-3s] plano americano, desde abajo, en mano: se tira el pelo para atrás
    [3s-5s] detalle, de perfil: se acomoda un bretel
    …

- Es el ritmo nuevo por defecto en Filmado (paso 1, "⏱️ Ritmo": **Una toma, segundo a segundo**).
  El motor pasa solo a Seedance 2.5.
- Como sale todo de una generación, son la misma chica, la misma prenda y la misma luz en todos
  los cortes. Las referencias son el kit:
  - Mi lugar;
  - la Cara HD (si la aprobaste);
  - el retrato;
  - su cuerpo sin cabeza;
  - el probador de la prenda con una foto real.
- El plan de Claude da tramos de **1, 2 o 3 segundos enteros** (Seedance 2.5 sigue segundos
  enteros).
- El video se corta en sus tramos (cada uno se ve y se revisa en el plan) y se une con la
  edición de siempre y **su voz corrida** encima.
- Se hace un video nuevo sólo si cambia el color (con la mano tapando la cámara) o si se pasa
  de 30 s.
- **Costo:** ~US$0,47 por segundo a 720p (un reel de 30 s ≈ US$14). Con
  `FILMADO_RESOLUCION_TOMA=480p` sale la mitad, pero se ve peor.
- "Por segundo" (cada tramo un video aparte con su foto clave) y "Tomas largas" siguen estando.

### La voz por fal (MiniMax Speech)
En **Personajes → ficha → 🎙️ Su voz**:
- **Motor de la voz**: Gemini (la de antes) o **MiniMax por fal**, que es más natural, con pausas
  y emoción. Las pausas del guion ("..." y " — ") se respetan.
- **🎙️ Clonar una voz** (~US$1, una vez): subí un audio de 30 s a 1 minuto de una persona
  hablando tranquila, sin música (sirve un audio de WhatsApp). Es la única manera de tener
  **acento rioplatense de verdad**. Apenas se clona, se escucha una frase de prueba.
- **▶ Probar la voz** con el texto que quieras.
- Con MiniMax, todos sus reels (Reels, Filmado y la voz corrida) hablan con esa voz. Si fal
  falla, esa voz sale con Gemini para que el reel no se frene.

## 🔍 Cara HD: primeros planos súper detallados de su cara (personajes v1.10.0, filmado v3.7.0, reels v2.21.0, cambio v1.7.0)

Los videos hiperrealistas salen así porque la referencia de la cara es un primer plano con
**todo el detalle**: poros, pelusa, lunares, iris y sombras. Los motores copian la textura de
piel que ven: si ven una cara chica y lavada, la dibujan lisa.

**Dónde:** Personajes → la ficha → **🔍 Cara HD** (debajo de la hoja de identidad).

1. **🔍 Hacer las 3** (~US$0,45, a 4K desde el retrato aprobado):
   - **Cara de frente**: un primer plano que ocupa todo el cuadro.
   - **Ojos y piel (macro)**: de la frente a la nariz, con el iris y las pestañas.
   - **Perfil 3/4 con sombras**: con luz de ventana de costado.
2. Revisalas. Si es ella, **✓ Es ella: aprobar**. Si no, escribí qué corregir ("los ojos son
   más verdes", "tiene un lunar en la mejilla") y **↻ Rehacer**.
3. Listo: desde ahí **todas** las fotos y videos usan la Cara HD.
   - **Cara de frente**: reemplaza al recorte chico del retrato en las fotos clave de Filmado,
     las escenas de Reels, Cambio de conjunto, el arreglo de cara y la referencia de Kling (es
     su foto principal).
   - **Ojos y piel**: va como referencia extra en las fotos clave de Filmado ("copiá su
     textura de piel").
   - **Perfil 3/4**: se guarda, pero todavía ningún módulo lo usa.

Además, los pedidos de fotos piden piel hiperreal: poros, pelusa, lunares, brillo natural,
pestañas y reflejos en los ojos, sin filtro de belleza. Si cambiás el retrato, la Cara HD se
borra (era de otra cara) y hay que hacerla de nuevo. El "8K" es una palabra de estilo: los
motores sacan hasta 4K, y lo que da el realismo es la referencia en detalle.

## ⏱️ Filmado: ritmo por segundo (filmado v3.6.0)

Lo que hace que los reels con IA parezcan filmados de verdad: **cada 1,5 a 2,5 segundos cambia la
toma, con otro ángulo y otro plano**. Es el ritmo nuevo de Filmado (paso 1, "⏱️ Ritmo de las
tomas"), y viene elegido en los reels nuevos (los viejos siguen como estaban).

- **El plan**: el director arma 13 a 16 tomas para 30 s (9 a 11 para 20 s), cada una con su
  propio prompt de una **micro-acción** (los dedos recorren el encaje, se acomoda un bretel, el
  elástico se estira y vuelve, gira la cadera un cuarto, se mira al espejo).
  - Nunca dos tomas seguidas con el mismo ángulo o el mismo plano, y por lo menos 6 ángulos
    distintos en el reel.
  - Por lo menos 4 **planos detalle** de la tela, las costuras, los breteles y el cierre.
  - La prenda siempre **con volumen**: puesta, en la mano, en percha o en busto, nunca chata en
    una pila. Siempre la misma chica, nunca otras modelos.
- **Ángulo** (nuevo en cada toma, también en el ritmo normal): a la altura de los ojos, desde
  abajo, desde arriba, cenital, de perfil, 3/4, por sobre el hombro, desde atrás, inclinado y
  desde el piso. Va en el pedido de la foto clave y en el del video.
- **Cómo se filma**: cada toma se filma con lo mínimo del motor (3 s) y en el reel queda su
  parte del medio (1,2 a 3 s, el campo "Segundos en el reel"). Así el movimiento ya está
  arrancado. Cada toma cuesta unos US$0,40 de video, más su foto clave.
- **La voz corrida**: en este ritmo las tomas son mudas y su voz es **una sola narración** (el
  cuadro "🎙️ Su voz, corrida encima de todos los cortes"), así la entonación no se corta en cada
  toma.
  - Se graba una vez y va encima del reel unido, con sus subtítulos.
  - Si es un poco más larga que las tomas, se apura hasta un 12 %; si igual no entra, el último
    cuadro se sostiene.
  - Cambiar el texto no vuelve a filmar nada.
- Sólo con "voz de fondo" (con lip-sync, una toma que habla dura lo que dice).

## 🧍 Referencias: el menú, Mis prendas y el probador que se ve y se rehace (referencias v1.1.0, reels v2.20.0, filmado v3.5.0, cambio v1.6.0)

**Dónde está:** en **Reels → 🧍 Referencias (lugares, prendas y probador)**, en la pestaña
**🧍 Referencias** de la barra de arriba de Fotos y en el link de Personajes. Tiene dos pestañas:

- **📍 Mis lugares**: tus lugares (fotos del lugar vacío), como antes.
- **👗 Mis prendas y probador** (la ficha de producto):
  1. Cargás la prenda **una vez**: nombre, descripción y sus colores (1 a 3 fotos por color).
     Después podés sumar colores.
  2. Elegís la modelo y en cada color tocás **🧍 Hacer probador** (~US$0,21): su cuerpo sin
     cabeza con ese color puesto, de frente, espalda y 3/4, sobre gris. Tarda 1 a 3 minutos.
  3. Lo revisás. Si está bien, **✓ Aprobar**. Si no, escribís qué corregir ("el encaje es más
     fino", "la bombacha es colaless") y **↻ Rehacer**.

**Cómo se usa en los reels:** en **Filmado** (paso 1, "👗 Usar una prenda de Mis prendas": van
todos sus colores), en **Reels hablando** (paso 1, "👗 O usá una prenda de Mis prendas": la
prenda y el color, y se completan el título y la descripción) y en **Cambio de conjunto** ("👗
Usar una prenda de Mis prendas": prendas con 2 colores o más). El reel usa las fotos de la ficha y
**el último probador que hiciste ahí** para esa modelo, sin volver a pagarlo. Si un color todavía
no tiene probador, se hace solo la primera vez y queda guardado en la ficha.

## 🧍 El kit de referencias también en Reels y Cambio de conjunto (reels v2.19.0, cambio v1.5.0, filmado v3.4.0)

- **Probador de 3 vistas**: frente, espalda y **3/4 de perfil** (el calce de costado, para los
  giros), como las hojas de referencia de lencería. Unos US$0,21 por prenda, una sola vez: el
  mismo probador sirve para Filmado, Reels y Cambio de conjunto.
- **Reels hablando**: su cuerpo entero va siempre **sin cara**. Con la plantilla "Mirá lo que llevo
  puesto hoy" (la prenda puesta), Seedream recibe el **probador** (frente y espalda) más una foto
  real del producto. Nuevo selector **"📍 Mi lugar"**: la primera escena arranca adentro de tu
  lugar real y las demás la siguen.
- **Cambio de conjunto**: cuerpo sin cara en todas las fotos; el **probador** de cada color en las
  fotos en que lo tiene puesto (en "agarra" lo sostiene en la mano, así que ahí van tus fotos del
  producto); y **"📍 Mi lugar"** para la primera foto (las demás salen de ella). Se elige al crear
  el video.

## 🧍 Kit de referencias: Mis lugares, probador y cuerpo sin cara (filmado v3.3.0, referencias v1.0.0)

Para que los reels de **Filmado de cero** se vean reales, cada toma ahora le pasa al motor
(Kling / Seedance y las fotos clave de Seedream) un **kit de referencias** limpio:

- **📍 Mis lugares** (`/referencias`): tus lugares, siempre iguales. Hasta 4 vistas del **mismo
  lugar vacío**: plano abierto, plano medio, un rincón y el espejo. Lo mejor son **fotos reales**
  con el celular (de pie, a la altura de los ojos, con buena luz y sin gente). Si no tenés, lo
  describís y la IA genera las vistas (unos US$0,04 cada una). En Filmado, paso 1, elegís
  **"Mi lugar"**: las fotos clave arrancan en ese lugar y Kling lo recibe como @Image1. Cada toma
  usa la vista que mejor le va (abierto para planos enteros, medio para primeros planos y espejo
  para el espejo).
- **Cuerpo sin cara**: su cuerpo entero de frente (y de espalda) va **sin la cabeza**. La
  identidad la da sólo la foto de la cara, así el motor no ve "dos caras" para mezclar.
- **🧍 Probador** (activado por defecto): antes de filmar se hace, por cada color, **su cuerpo sin
  cabeza con la prenda puesta, de frente, de espalda y de 3/4, sobre fondo gris** (3 fotos Seedream,
  unos US$0,21 por color y una sola vez, porque queda guardado). Ésa es la referencia de la
  prenda para las tomas con ella, más una foto real para el color verdadero. Las tomas sólo de
  producto siguen usando tus fotos de la prenda. Los probadores aparecen arriba del plan.
  Si alguno no sale, esa toma usa tus fotos como antes.

Se puede apagar el probador en el paso 1 ("Probador: No"). El kit se arma una vez por reel.

## ✨ Motion en Reels, Filmado y Videos (reels v2.18.0, filmado v3.2.0, videos v2.11.0)

En **Reels** y **Filmado** manda la voz, así que el motion **no corre ningún tiempo**:

- **Subtítulos animados:**
  - *Palabra por palabra:* se van marcando en amarillo a medida que se dicen, estilo TikTok.
  - *Pop:* cada frase entra con rebote.
  - *En caja:* fondo de color, estilo Instagram.
  - *Clásico:* como siempre.
- **Tipografía:** las 6 de Motion.
- **Efecto en los cortes:** flash, zoom punch, whip o glitch justo en cada cambio de tramo,
  sin mover la voz ni los subtítulos.
- **Tu logo** en una esquina (el que se subió en Comerciales → ✨ Motion).
- **En Reels**, con subtítulos animados, el precio y los talles saltan como un sticker
  inclinado y el llamado a la acción entra con rebote.
- **Dónde está:** en Reels, en el paso "4) Generar el reel". En Filmado, en "✂️ Edición":
  se cambia y se vuelve a unir, sin pagar.
- **Arreglo:** el precio y los talles salían como "$ 24.900/NTalles…". Ahora van en dos
  renglones.

En **Videos**:

- **Transiciones nuevas:** ✨ Whip, Zoom, Flash, Glitch y Desliza.
- **✨ Cortes en el beat** de la música de fondo. Los subtítulos se acomodan a los cortes reales.
- **Subtítulos animados** y tipografía, como en Reels.
- **✨ Mi logo** en una esquina.

## ✨ Motion: el motion designer de Studio Luma (motion v1.0.0, comerciales v2.0.0)

Un módulo nuevo, `motion_luma.py`, con todo lo que hace que un video se vea de agencia.
Lo comparten todas las secciones y hoy ya está en **Comerciales**, en la tarjeta **✨ Motion**:

- **Estilo de motion:** decide todo junto.
  - *Película:* cortes en el beat, títulos de cine, pasa por negro entre actos.
  - *Energía:* cortes al beat, whips, zooms, flashes, destellos en los golpes y texto kinetic.
  - *Editorial:* lento, con fundidos y serif itálica.
  - *UGC:* cortes, deslizar y textos palabra por palabra.
- **Cortes en el beat:** la app escucha la música (la que está en Terminación), encuentra
  los golpes y hace caer cada corte en uno. Las tomas solo se acortan, nunca se inventa video.
- **Transiciones:** una por corte, a elección o según el estilo. Hay corte seco, fundido,
  negro, whip pan, whip hacia arriba, zoom, desliza, flash, glitch y círculo. Donde cambia
  el acto va la transición "entre actos" del estilo.
- **Títulos animados:** fundido, sube enmascarado, máquina de escribir, palabra por
  palabra, rebote, tracking de cine, desliza y sticker.
- **Tipografías propias:** en `fuentes/` (licencia OFL): Impacto, Condensada, Elegante,
  Elegante itálica, Moderna y Limpia.
- **Texto kinetic:** frases cortas de a una, grandes y al ritmo de la música (por ejemplo
  BOLSILLOS · A LOS DOS LADOS · NO SE SUBE).
- **Tu logo:** se sube una vez por cuenta. Va en una esquina todo el video y en la **placa
  final animada** (el logo crece y entra el texto). Si es un JPG con fondo blanco o negro
  parejo, el fondo se saca solo.
- **Ritmo "Rampa":** en cada toma, arranca rápido y frena en cámara lenta en el momento clave.
- **El director** ahora elige también el estilo de motion y las frases kinetic, y puede
  usar la rampa. El plan ANTES QUE EL SOL viene con *Película* y sus tres frases.

Todo se arma por pedazos, así ffmpeg nunca tiene más de dos videos abiertos y no se come
la memoria del servidor. Si algo del motion falla, el comercial se arma como antes.

## 🔗 Comerciales: el video ya no se corta y se puede pegar de nuevo (comerciales v1.9.1)

**El problema:** con el título **escrito sobre la toma**, el comercial terminaba a los ~4 s.
La capa del título duraba lo mismo que el título y el pegado cortaba el video ahí. Quedaba
la primera toma y la placa, aunque todas las tomas hubieran salido. Ahora el título dura lo
que el video, y si alguna vez lo achica se descarta: mejor sin título que cortado.

**🔗 Pegar de nuevo** (en el historial): vuelve a pegar las tomas que ya salieron, con la
terminación que está en pantalla (grade, títulos, placa y música). **No genera ni cobra
nada.** Sirve para el comercial que te salió cortado y para cambiar títulos o el grade sin
volver a pagar.

**Si una toma falla**, se reintenta una vez. Si sigue sin salir, se saltea, se pegan las
demás y aparece el aviso.

**Si el servidor se reinicia** a mitad de camino (por ejemplo, al publicar una versión nueva),
a los 20 minutos sin señales el comercial pasa a error con el botón **🔗 Pegar lo que salió**.
Si lo volvés a **Generar** con el mismo material, las tomas que ya habían salido se reusan
y no se pagan otra vez (quedan guardadas 7 días).

## 🎬 Planes listos en Comerciales (comerciales v1.9.0)

Un comercial ya dirigido para un set de fotos. En **Comerciales → Foto por foto**, abajo del
director: **🎬 Plan listo → Aplicar plan**. Al elegir el plan aparece la lista de fotos **en el
orden en que hay que subirlas**; la foto 1 es la toma 1. Se cargan, como si lo hubiera hecho
el director, el acto, el motor (IA o cámara), el ritmo, los segundos y la acción de cada toma
(con su inglés), el look (película, corte, franjas, grano y viñeta) y los títulos.

**Short deportivo · ANTES QUE EL SOL:** 8 fotos y unos 24 s más la placa. Abre a contraluz
con el título encima, siguen dos estocadas rápidas (el drop) y las tomas de los bolsillos, y
cierra sentada en la tribuna; la placa final es LUMA. Probá primero una toma (la de los
bolsillos) antes de hacer todo.

Para sumar otro: una entrada más en `PLANES_LISTOS` (comerciales.py).

## 🎬 Escenas listas en Fotos (v2.67.1)

Una producción ya armada: lugar, luz, estilo y poses, cada una con su ángulo de cámara.
**Dónde:** en Fotos, arriba de "Plantilla de artículo": **🎬 Escena lista → Cargar**.

**Cómo se usa:** cargás la escena, elegís el avatar, subís las fotos de la prenda y en
**🎬 Elegir poses del set** tildás las poses de la escena que quieras (cada una ya trae su
ángulo, que se puede cambiar). Las poses de siempre quedan destildadas.

**Short deportivo con bolsillos · estilo película:** escaleras de un estadio y costanera
al amanecer, sol rasante y look teal y naranja, top deportivo y zapatillas, pelo atado.
Son 12 poses; vienen tildadas las 4 imprescindibles: las dos manos en los bolsillos, el
bolsillo derecho, el izquierdo y la zancada de espalda.

**Color del short (v2.67.1):** al lado de la escena, un selector con negro, bordó, celeste,
azul eléctrico, azul oscuro, beige, chocolate y gris oscuro. Cada uno carga el color real, la
parte de arriba y las zapatillas (en "Piezas") y los accesorios que le van. Por ejemplo,
bordó va con top crema, zapatillas blancas y gomita bordó, y beige con top chocolate y zapatillas
crema. Con la escena ya cargada, cambiar el color cambia solo esas tres cosas.

Para sumar otra escena: una entrada más en `ESCENAS_LISTAS` (imagenes_ia.py).

## 👗 Cambio de conjunto (en Reels → pestaña "Cambio de conjunto", v1.1.0)

El video de Instagram en el que la modelo tiene puesto un conjunto, agarra otro, se lo trae
al pecho y aparece con ese puesto, y así con varios colores. Todo con la modelo de IA.

**El truco es un corte escondido:** el clip de un color termina con ella sosteniendo el
conjunto siguiente contra el pecho, y el clip siguiente arranca en esa MISMA pose pero ya con
el conjunto nuevo puesto. Un destello blanco cortito tapa lo que no calce exacto.

**Dónde:** en **Reels**, arriba, la pestaña **👗 Cambio de conjunto (hasta 5 colores)**
(Personajes también lleva directo ahí).

**Cómo se usa:**
1. Elegí la modelo (personaje), el lugar y los colores en orden, cada uno con 1 a 3 fotos
   del producto. Entre 2 y 5 colores.
2. **📸 Crear y sacar las fotos.** Salen con Seedream, con su cara, su cuerpo entero y su
   cuerpo escrito, y a cada una se le arregla la cara con Nano Banana. Cada foto sale de la
   anterior, así el lugar y la pose calzan:
   - "Color 1 puesto";
   - "Con el color 1, agarra el 2";
   - ✂ "Mismo gesto, ya con el color 2"; y así.
3. Revisá sobre todo los pares de cada corte. **↻ Rehacer** rehace esa foto y las que salen
   de ella.
4. **🎬 Armar el video.** Seedance anima cada tramo con foto de inicio y foto de final, y la
   app los pega a 1080x1920 con el destello en cada corte. Queda en tu Drive.

**Costo** con 3 colores: 5 fotos (~US$0,70 con la cara arreglada) + 3 clips de 5 s con
Seedance Pro (~US$2,20). Seedance 2.0 es más fino y sale el doble. Armarlo de nuevo sin
cambiar fotos no vuelve a pagar los clips.

Variables: `FAL_SEEDANCE_PRO_MODEL`, `FAL_SEEDANCE2_I2V_MODEL`, `CAMBIOS_PRECIO_SEEDANCE_PRO`,
`CAMBIOS_PRECIO_SEEDANCE2`.

## Reels con Seedream: su cuerpo, no una modelo flaca estándar (reels v2.15.1, fotos v2.66.1)

A Seedream no le llegaba nada del cuerpo de ella: sólo la cara recortada y el retrato (un
plano medio, sin cadera ni piernas). Con eso dibujaba una modelo flaca estándar. Ahora:
- **Su cuerpo va escrito PRIMERO** en el pedido ("HER BODY… do NOT start from a standard slim
  model"), sacado de la ficha de cuerpo de su avatar (contextura, busto, cola, abdomen,
  altura) y de la contextura y altura de su ficha de personaje.
- **Su foto de cuerpo entero** (de la hoja) viaja a Seedream como referencia de proporciones
  (no de pose, ropa ni fondo). Con Qwen no entra (tiene 3 lugares), pero el cuerpo escrito sí.
- **Claude** mantiene el cuerpo al reescribir el pedido (antes podía sacarlo) y al revisar
  controla que la foto muestre ESE cuerpo y no uno más flaco.
- **👁 Ver qué le mando** (en cada escena): muestra gratis el texto y las imágenes que le
  llegan a Seedream, y avisa si falta el cuerpo o la foto de cuerpo entero.

Para que funcione: el personaje tiene que tener la **hoja** generada (la vista de cuerpo
entero) y el cuerpo cargado: la ficha de cuerpo del avatar en Fotos, o "Contextura" y
"Altura" en la ficha del personaje (ej: "atlética, busto grande, cola grande" y "1,65").

## La cara y los pedidos con Seedream (reels v2.15.0, fotos v2.66.0)

Seedream es el mejor para lencería, pero no se puede entrenar (es cerrado, de ByteDance), le
cambia la cara a la modelo y no siempre respeta lo que se le pide. Se arregla por dos lados:

### 🙂 Arreglar la cara (Reels → cada escena)

Seedream hace la escena (calidad, prenda, lugar) y después el botón **🙂 Arreglar la cara**
le pone la cara de ella:
- Gemini ubica la cara en la escena y se recorta SOLO la cabeza (un recorte de cara no tiene
  lencería, así que Nano Banana no la bloquea).
- Nano Banana rehace esa cabeza con su cara y su retrato, conservando el ángulo, la mirada,
  la expresión, el pelo y la luz.
- Se pega de vuelta con el borde difuminado y el mismo tono de piel: el resto de la foto
  (cuerpo, prenda, fondo) no cambia ni un píxel.
- Si Nano Banana igual bloquea, lo hace `fal-ai/face-swap` (más blando, sin filtro), y la
  escena lo dice.
- **↩ Volver a la de antes** devuelve la escena original (aunque la hayas arreglado dos veces).
  Cuesta como una imagen 1K de Nano Banana (~US$0,07).

### Claude escribe el pedido y revisa la foto (Reels y Fotos)

- **Escribe:** tu pedido le llega a Seedream corto, en inglés y con TU toma primero (pose,
  manos, encuadre, lugar, luz), y después las reglas de identidad y de prenda. Antes la toma
  quedaba enterrada en un pedido larguísimo y Seedream agarraba lo que quería.
- **Revisa:** Claude mira la foto y la compara con lo que pediste (la toma, la prenda, la cara
  y la anatomía). Si da menos de 8/10, la pide UNA vez más con la corrección exacta y queda la
  mejor de las dos. La nota dice qué no cumplió.
- En **Fotos** sólo actúa cuando escribiste algo (la toma, el fondo, la luz o indicaciones);
  en las poses del listado no. **Si editás el prompt a mano, Claude no lo toca.** La vista
  previa del prompt no llama a Claude.
- En **Reels** actúa en las escenas de Seedream y Qwen.
- Si Claude no puede (sin clave, se niega, falla), sale la foto con el pedido de siempre.
  Si el reintento lo rebota el filtro, queda la primera foto.
- Se apaga en **Fotos → Ajustes → "Claude con Seedream"**. Cuesta unos centavos de Claude por
  foto, más una foto de Seedream cuando la repite.

## Personajes: entrenar un modelo que la conozca a ella (personajes v1.9.0)

Es lo del video de Instagram ("Micaela"): Claude planea 25 fotos distintas de la misma
chica, con esas fotos se entrena un modelo, y a partir de ahí sale siempre ella. Acá está
dentro de Personajes → Ficha → Entrenamiento, en dos pasos:

1. **📸 Armar el set para entrenar** (~US$2,50): Claude (o Gemini, si Claude no está)
   planea 25 fotos bien distintas: unas 10 caras (frente, 3/4, perfil, desde arriba y
   abajo), unos 8 planos medios y 7 cuerpos enteros, con luces, lugares, ropa simple y
   expresiones variadas (nada de lencería: es para aprender la cara). Salen con el motor
   de fotos de Personajes y su retrato, y caen en la galería marcadas **Set**. **Borrá
   las que no se le parezcan**: el modelo aprende de lo que quede.
2. **🧠 Entrenar → Fotos (Qwen 2511)** (prueba de 100 pasos ~US$0,40; completo de 1000
   ~US$4): entrena un LoRA de **Qwen Image Edit 2511**, el motor sin filtro de lencería.
   Se entrena con pares "su retrato → ella en cada foto", así aprende a sacarla a ELLA
   partiendo de su retrato. Hacen falta por lo menos 10 fotos (lo ideal, 20 a 25).

**Probarlo:** en la tarjeta del LoRA, escribí qué foto querés y, si querés, subí la prenda
(hasta 2 fotos). Sale una foto con su retrato + la prenda + su LoRA (~US$0,08), marcada
**LoRA** en la galería. Esas fotos no vuelven al set de entrenamiento. Compará con las
fotos de siempre: si se le parece más y respeta la prenda, lo conectamos a Reels y Fotos.

Variables: `FAL_QWEN_TRAINER` (`fal-ai/qwen-image-edit-2511-trainer`), `FAL_QWEN_LORA`
(`fal-ai/qwen-image-edit-2511/lora`), `PERSONAJES_PRECIO_PASO_FOTO` y
`PERSONAJES_PRECIO_LORA_FOTO`. Los LoRAs de video (Wan 2.2) siguen igual.

## Claude como director en Comerciales y guionista en Reels (comerciales v1.8.0, reels v2.14.0)

Claude no genera imágenes ni video: recibe texto e imágenes y devuelve texto. Lo que hace
bien es DIRIGIR, y eso es lo que hace acá (como en los reels de "GPT vs Claude", donde el
modelo de lenguaje escribe las tomas y un motor de video las filma):

- **Comerciales**: al lado de "Que el director decida" hay un selector, **Director: Claude
  Opus 5.5 / Gemini** (viene en Claude). Claude mira las mismas fotos y cuadros de video
  con el mismo brief de director y devuelve la misma propuesta (historia, orden, tomas,
  descartes, look, títulos, comienzo y fin de Kling), que pasa por la misma limpieza. La
  nota dice quién dirigió y cuánto costó.
- **Reels**: opción **Guion y preguntas: Claude Opus 5.5 / Gemini** (viene en Claude).
  Escribe el guion y hace las preguntas de directora de arte (de la escena y del lugar).
  Al escribir el guion, la pantalla dice quién lo escribió.
- **Si Claude falla** (no está la clave, la clave no sirve, límite de pedidos, se niega,
  no devuelve JSON), lo hace Gemini y se avisa el motivo. Nunca se queda sin director.
- Las fotos, las escenas y los videos los siguen haciendo los mismos motores (Kling,
  Seedance, Seedream, Qwen, OmniHuman, Gemini imagen): esto no cambia qué se paga en fal.

Técnica: `claude_director.py`, con el SDK oficial `anthropic` (en requirements.txt). La clave
va en Railway como `ANTHROPIC_API_KEY` (también se acepta `CLAUDE_API_KEY`). Modelo
`claude-opus-5-5` con esfuerzo `high` (cambiables con `CLAUDE_DIRECTOR_MODEL` y
`CLAUDE_DIRECTOR_EFFORT`), el brief como sistema y el material como mensaje, y el respaldo
automático de Anthropic por si su filtro se niega (`fallbacks: "default"`). Cada dirección se
anota en el presupuesto (`director_claude`, `reel_claude`) a US$4 / US$20 por millón de
tokens: un comercial con 10 fotos anda en 5 a 15 centavos, un guion en 1 a 3.

## Archivos que van al repo (los 6, en la RAÍZ del repo)
- `main.py` — el cascarón que levanta la app en la raíz "/"
- `imagenes_ia.py` — la app de fotos (lo que ya venías usando)
- `videos_luma.py` — los videos de producto (pestaña 🎬 Videos)
- `personajes.py` — tu persona digital (pestaña 👤 Personajes)
- `requirements.txt` — las librerías que instala Railway
- `Procfile` — cómo se arranca la app

## Pasos (todo desde el navegador de la tablet)

### 1) Crear el repositorio en GitHub
- Entrá a GitHub → New repository → nombre `studio-luma` → Create.
- Subí los 4 archivos a la raíz (Add file → Upload files).

### 2) Crear el proyecto en Railway
- Railway → New Project → Deploy from GitHub repo → elegí `studio-luma`.
- **NO lo pongas dentro del proyecto de ML×TN.** Es un proyecto nuevo.
- Railway detecta Python y hace el build solo.

### 3) Agregar Redis (nuevo, propio de Studio Luma)
- Dentro del proyecto → New → Database → Redis.
- Copiá su URL de conexión y cargala como variable `REDIS_URL` (ver paso 4).

### 4) Cargar las variables de entorno (Settings → Variables)
- `REDIS_URL`      = (la del Redis nuevo)
- `GEMINI_API_KEY` = tu API key de Google — **usá una NUEVA, separada** de la
  de tu negocio, así medís el gasto de Studio Luma aparte.
- (Opcionales de Google Drive, solo si vas a usar la galería.)
- `IMAGENES_PREFIX` NO hace falta tocarla: el `main.py` ya la deja en "" (raíz).

### 5) Generar dominio de prueba
- Settings → Networking → Generate Domain.
- Te da algo tipo `studio-luma-production.up.railway.app`. Entrá y probá.

### 6) Conectar tu dominio propio
- Settings → Networking → Custom Domain → escribí tu dominio
  (ej. `app.studioluma.com`).
- Railway te da un registro **CNAME**. Cargalo en el panel DNS de donde
  compraste el dominio. En minutos/horas queda con HTTPS automático.

## Fotos con Seedream: por qué salían todas las poses iguales

Seedream es un editor multi-referencia: **copia la composición de la primera
imagen que recibe**. Le mandábamos el retrato entero del avatar (plano medio,
de frente, mirando a cámara) y todas las tomas del set salían con esa misma
pose aunque el texto pidiera otra. Ahora le va **sólo la cara** del avatar:
Gemini ubica el recuadro una vez (queda en caché por avatar), se recorta con
margen para el pelo, y el prompt le aclara que esa imagen es identidad y nada
más. La pose la manda el texto. Se apaga en Ajustes → "Seedream: mandar sólo
la cara del avatar" si preferís el retrato entero.

Y había dos inconsistencias más entre motores, ya corregidas:
- **La "Pose" escrita en el formulario de Generar pisaba las poses del set.**
  Con Nano Banana la pose forzada de cada toma mandaba; con Seedream mandaba el
  texto del formulario, así que si ahí había algo escrito (o venía de una
  plantilla) TODAS las tomas salían con esa pose. Ahora los dos motores usan
  la misma prioridad: pose forzada del plan > pose escrita > pool por sorteo.
  En una toma del set con pose del plan, la "Pose" del formulario no entra.
- **Seedream no hace paneles.** La toma "21:9 con 2 paneles" del set básico
  salía como UNA foto apaisada con una sola pose (siempre la 0) que después se
  recortaba. Con Seedream cada panel pasa a ser una toma 4:5 con su propia
  pose del pool. El motor queda fijado al crear el set.

**El checker de salida de Seedream.** Cuando fal dice "The content could not be
processed because it contained material flagged by a content checker" y tardó
50 a 65 s, es el checker de SALIDA de ByteDance: la imagen se generó, se revisó
y se tiró. No se apaga desde fal. En la prueba del 14/9 pasaba la toma de
frente y rebotaban 4 de 5 con las poses variadas: en lencería, la acostada en
el piso, la de espalda con la mano en la nuca o la de acomodarse el bretel le
disparan el checker. Por eso:
- En lencería y baño, cada pose del pool usa su **versión de catálogo** (misma
  variedad: parada, sentada, de espalda, caminando, perfil…) con menos riesgo.
  Ajuste "Seedream: poses de catálogo en lencería y baño" (sí por defecto).
- Si igual rebota, la toma se **reintenta sola con la pose segura** en el mismo
  Seedream Pro, antes de sanear el prompt y de caer al modelo de respaldo. Y el
  rechazo del checker ya no dispara los 4 reintentos "a ciegas" que había para
  errores de validación (cada uno de ~60 s): eso era la seguidilla de fallos
  de 50 s en el panel de fal.
- El saneado del prompt también baja los superlativos del cuerpo ("extra
  grande y voluminoso", "volumen marcado"): al checker le pesan más que a la
  foto; queda "talle grande", que es lo que importa para el calce.

**¿Hay algo mejor que Seedream para lencería con poses provocativas?** El
checker de salida de Seedream no se apaga, así que para poses provocativas
hay que ir a un modelo de pesos abiertos, que en fal no tiene checker propio.
Las dos opciones probadas en la app (se cambian en Ajustes → Motor FLUX →
"Modelo try-on", sin tocar código):
- `fal-ai/qwen-image-edit-2511` (Alibaba, Apache 2.0): multi-referencia,
  identidad fuerte, acepta LoRA (se le puede entrenar la avatar), US$0,035
  por megapíxel. Es el que usan los generadores de lencería "sin filtro".
- `fal-ai/flux-2/edit` (Black Forest Labs, pesos abiertos): multi-referencia
  hasta 4 imágenes (la persona + 3 vistas de la prenda), US$0,012/MP.
- `bytedance/seedream/v5/pro/edit`: la mejor calidad de imagen, pero con su
  checker de salida. Queda como opción para poses de catálogo.
Ojo: en Qwen y FLUX, apagar el safety checker de fal (`enable_safety_checker`)
**requiere que la cuenta de fal esté habilitada para contenido sin filtro**;
sin eso fal lo revisa igual. Se pide desde el panel de fal. La app ya manda
a cada motor sólo los parámetros que entiende (guidance y safety_tolerance
sólo a FLUX), le manda a FLUX como mucho 4 referencias, y aplica las poses de
catálogo y el reintento con pose segura sólo cuando el motor es Seedream.

**Breteles duplicados / "producto fantasma" con varias fotos del conjunto.**
Los editores de fal reciben las fotos del producto sin ningún texto entre
medio (a diferencia de Nano Banana, donde cada foto viaja con su rótulo). Con
la foto del corpiño, la de la bombacha y la de espalda, el motor entendía que
eran tres prendas y las sumaba: la modelo salía con 4 breteles en vez de 2 y
con un arnés de más encima del real. Desde v2.41.0 el prompt de fal dice por
número qué es cada foto ("image 2 = FRONT view; image 3 = the BOTTOM piece;
image 4 = BACK view"), que son vistas de UN solo conjunto (un top y una parte
de abajo), que un bretel que aparece en dos fotos se dibuja una sola vez y que
la cantidad de breteles es la de la foto de frente. Usa las etiquetas que le
pusiste a cada foto (frente / abajo / espalda / detalle...), así que conviene
etiquetarlas; sin etiquetas, la foto de espalda igual se marca como espalda
por el plan del set. Con FLUX.2 (4 referencias en total) rotula sólo las 3
fotos que de verdad viajan.

**El rechazo del checker que "moría" sin reintento (v2.41.1).** En producción
el 422 de Seedream trae las dos frases juntas: "Error validating the input" y
"flagged by a content checker". La app miraba primero la de "validating" y
cortaba ahí, así que la pose segura y el saneado del prompt nunca llegaban a
correr. Ahora el checker se detecta primero. Además el saneado cambia marcas
de revistas para adultos que se escriban en la pose ("modelo Playboy de los
70" → "1970s glamour magazine"): el checker las lee como pedido de desnudo
aunque la prenda esté puesta. Y el detalle exacto del rechazo queda en "Ver
diagnóstico".

## El "cuadrito" ya no pisa la toma escrita (v2.64.0)

"Probé las fotos con fal y siguen con el mismo problema: creo que el pedido del cuadrito
se pone por delante del escrito por mí en tema poses." Exacto: el desplegable **Encuadre
de la prenda** del formulario iba en el prompt ANTES de tu toma, diciendo "manda sobre el
tamaño de plano de cualquier pose", y el "Encuadre" libre lo repetía después. Tu toma
escrita quedaba reducida a "postura y gesto".

Ahora, en el set, una toma escrita por vos no lleva ninguno de los dos encuadres del
formulario: tu texto decide qué entra en el cuadro. Las tomas tildadas del listado siguen
usando el encuadre elegido, como siempre. Además, en el prompt de Seedream/FLUX tu toma va
al TOPE, justo después de la identidad y antes de los bloques de la prenda (enterrada
después de seis renglones de prenda perdía), y el ángulo que le elegiste a mano va pegado a
ella.

## La toma escrita manda en Seedream/FLUX (v2.63.0)

"En el set de mujer, cuando escribo las tomas fal no respeta lo que pido, hace lo que
quiere." Pasaban dos cosas:

- **La toma viajaba en castellano.** Seedream, Qwen y FLUX leen inglés. Tu toma entera iba
  tal cual la escribiste más dos o tres palabras sueltas en inglés sacadas por palabra
  clave ("SITTING", "LEANING on it"): el motor se quedaba con esas dos palabras e inventaba
  el resto. Ahora la toma se traduce ENTERA al inglés con Gemini, literal y técnica, y
  también el escenario, la luz y el encuadre que escribiste. La traducción queda en caché
  por texto: la misma toma no se vuelve a traducir. Si la traducción falla, va como antes
  (castellano más pistas) y no se cae nada. La nota del trabajo dice "· en inglés".
- **El set le sumaba un ángulo automático.** Cada toma del set rotaba sola la cámara
  ("cámara baja a la altura de la cintura, piernas largas") aunque la toma la hubieras
  escrito vos, y le peleaba a "primer plano de la cara". En una toma escrita ya no hay
  ángulo automático: tu texto decide dónde está la cámara. El ángulo que elegís a mano en
  esa toma sí sigue valiendo.

Además, la toma escrita va con un encabezado propio: "THE SHOT, written by the
photographer: follow it literally and completely (posture, gesture, hands, gaze, framing,
what is in frame and where she is); do not swap any part of it for a generic catalog pose,
do not add another framing or camera angle". Las poses del listado (el set de siempre)
siguen igual que estaban.

## Nenas / nenes: de 6 meses a 18 años (v2.62.0)

El menú "Edad / talle" de Nenas / Nenes (y el de cada prenda del pack) ahora va de
**bebé de 6 meses a 1 año** hasta **16 a 18 años**: 0-1, 1-2, 2-4, 4-6, 6-8, 8-10,
10-12, 12-14, 14-16 y 16-18. Cada talle tiene su etapa, y la etapa cambia tres cosas:

- **Las poses.** Un bebé no corre ni salta: sus poses son acostado boca arriba sobre una
  manta, sentado con apoyo con un sonajero, gateando hacia la cámara, boca abajo
  levantando la cabeza, de costado, con un peluche, agarrándose los pies. De 1 a 2 años:
  de pie agarrado de un sillón, pasitos inseguros, apilando cubos, en cuclillas, de la
  mano de un adulto que queda fuera de cuadro, pidiendo upa. De 14 a 18: relajado y
  canchero, caminando con una mochila, sentado en un murito mirando el mar, apoyado en una
  pared con los brazos cruzados, con auriculares, con la mano en el pelo; el prompt dice
  "nunca una pose de modelo adulta". Los talles de 2 a 14 siguen con las poses de chico
  de siempre. En todas las etapas la pose 4 es de espaldas (la usa la vista trasera).
- **Cómo se lo nombra.** "una beba de 8 meses" / "un bebé de 8 meses", "un nene de 1 año
  y medio", "una chica adolescente de 17 años". En inglés (Seedream/Qwen/FLUX):
  "8-month-old baby girl", "18-month-old toddler boy", "17-year-old teenage girl".
- **La prenda sola.** Para bebé el prompt describe una prenda de bebé (body, enterito,
  ranita; corta, ancha y redondita, cuello amplio, broches en la entrepierna). Para
  adolescente, un molde juvenil con las proporciones de un cuerpo adolescente, sencillo y
  deportivo, sin exagerar curvas y siempre sin copas, push-up ni relleno.

"bebé", "beba" y "adolescente" en Producto, Descripción, Piezas o Aclaraciones también
marcan la prenda como de kids.

## Nenas / nenes con modelo: por qué "no andaba" (v2.42.0)

Con modelo (pijamas, ponchos, remeras, buzos, vestidos) la toma se bloqueaba o
salía cualquier cosa por tres motivos que se juntaban:

- **El prompt nombraba justo lo que no queríamos.** Decía "PROHIBIDO: malla,
  bikini, ropa interior, poses sexualizadas" al lado de "una nena de 7 años",
  y arriba iba la instrucción de marca de los Ajustes ("LUMA Íntima, ropa
  interior y prendas íntimas"). Los filtros de imagen leen esas palabras como
  si fueran el pedido, aunque estén en una prohibición, y bloquean. Ahora el
  prompt de kids va sin la instrucción de marca, sin nombrar la marca, y dice
  en positivo lo que sí queremos ("la prenda puesta completa, cara lavada,
  como un catálogo de ropa de chicos").
- **Si el motor estaba en FLUX, la nena iba a Seedream.** Seedream recibía el
  prompt de kids (largo y en castellano) y lo rechazaba ("Error validating
  the input") o lo tiraba su checker. Ahora nenas/nenes van SIEMPRE a Nano
  Banana, esté el motor como esté.
- **El reintento tras un bloqueo repetía el mismo prompt.** Ahora reintenta
  con un prompt mínimo y neutro (450 caracteres: quién, la prenda de la foto,
  pose, escenario).

Además, la regla "malla o ropa interior → prenda sola" miraba también la ficha
automática, que podía decir "no es ropa interior" y mandaba el pijama a prenda
sola sin avisar. Ahora mira sólo lo que escribís vos (Producto, Descripción,
Piezas, Aclaraciones), y si lo manda a prenda sola te dice qué palabra fue
("la palabra "malla" en Piezas") al arrancar y en el resultado.

**El menú de nenas/nenes es el mismo de adultos (v2.43.0).** Al elegir "Nenas /
Nenes" en "¿Qué vas a fotografiar?", el panel Generar queda igual que para
adultos: se esconden los avatares y el tilde "Sin avatar" (el chico lo inventa
siempre la IA), y el cajón de apariencia pregunta nena o nene, edad/talle,
etnia, pelo (rubio, castaño, morocho, pelirrojo, rulos...), ojos, altura para
su edad, peinado y un detalle libre. En Opciones avanzadas se esconde lo que
es de cuerpo adulto (busto, cola, abdomen, contextura, edad, altura, bombacha
haciendo juego). "Generar imágenes" hace una toma 4:5 con una pose de chico al
azar; "Set completo" usa el mismo selector de poses de siempre, pero con las
poses de chico (de pie riéndose, corriendo, sentado jugando, de espaldas,
saltando...) más el producto colgado. No hay más cajón ni botón aparte de
kids, ni set de nenas separado. Las prendas solas (mallas, bikinis, o
cualquier prenda sin modelo) van por la pestaña **Producto**, como siempre.

**Kids respeta el motor de Ajustes (v2.45.0).** En v2.42 había forzado Nano
Banana para nenas/nenes porque Seedream rechazaba el prompt de kids (largo y
en castellano). Ahora, si el motor de Ajustes es FLUX/Seedream, la nena va a
fal con un prompt propio en inglés, corto y limpio (quién es, rasgos, la
prenda de las fotos rotuladas por número, la pose de chico en inglés,
escenario y luz), y en automático el rescate a fal también aplica a kids. Y
si un pedido de kids llega sin decir "con modelo" (página vieja en caché,
plantilla guardada), igual va con modelo: sólo cae a "prenda sola" (maniquí
fantasma) cuando lo que escribiste dice malla/bikini/ropa interior, y en ese
caso "Ver diagnóstico" muestra en la nota de la toma qué palabra fue.
Los restos de "prohibido menores" de la pestaña Producto y del prompt de
producto se sacaron: la prenda sola sirve para adultos o chicos por igual.

## Estilo de foto: ahora también "vintage de revista" (v2.47.0)

El selector **Estilo** (en Generar, arriba de todo) define la vibra de la foto:
la prenda siempre la manda la foto real, el estilo manda la fotografía. Se
usa igual en la foto suelta, en el set de poses y en el set de colores.

Estilos disponibles:
- **Instagram casual realista** (el que viene puesto): foto tomada al pasar
  con un celular, poses sin posar, piel con textura.
- **Catálogo sobrio**: estudio, fondo neutro, luz pareja, colores fieles.
- **Editorial / campaña**: dirección de arte, luz con intención.
- **Vintage de revista (film, grano)** *(nuevo)*: película de 35 mm tipo
  Kodak Portra escaneada. Grano visible y parejo, colores lavados y
  desaturados con dominante cálida, contraste suave, negros levantados y
  lechosos, halos alrededor de las luces fuertes, foco de lente antiguo y
  bordes del cuadro un poco más oscuros. Le prohíbe expresamente el marco
  blanco, las perforaciones de película, la fecha impresa y cualquier texto,
  que es lo que los modelos suelen agregar solos cuando se les pide "vintage".
- **Vintage suave (apenas de film)** *(nuevo)*: lo mismo pero discreto, para
  cuando el vintage completo queda demasiado. Grano fino, un punto menos de
  saturación, contraste medio y nitidez natural.

**Un arreglo que venía de antes:** el estilo elegido llegaba al motor Seedream
como parámetro pero el código nunca lo usaba, así que con Seedream el selector
no hacía nada (sólo funcionaba con Gemini). Ahora cada estilo tiene además una
versión corta en inglés, que es lo que ese motor necesita: su prompt tiene que
ser breve, y el bloque largo en castellano lo confunde y le baja la fidelidad
a la prenda.

## La cámara ahora también se mueve (v2.48.0)

**El problema:** todas las fotos salían frontales. Lo único que cambiaba era la
modelo — de frente, de perfil, de espalda — pero el set se veía siempre igual,
desde el mismo lugar y a la misma altura. Como si la modelo se moviera y el
fotógrafo estuviera clavado en el piso.

**Por qué pasaba:** el listado de poses describe qué hace la modelo y cuánto
cuerpo entra en el cuadro, pero en ningún renglón del prompt se decía dónde
está parada la cámara. Sin esa indicación, los motores la ponen siempre a la
altura de los ojos y de frente, que es su opción por defecto.

**Qué se agregó:** un listado de 9 posiciones de cámara que rota con el mismo
número que las poses, así en un set de 6 fotos hay 6 cámaras distintas y ninguna
se repite:

1. A la altura de los ojos, de frente (la de siempre).
2. Baja, a la altura de la cintura, apenas hacia arriba (contrapicado suave):
   piernas largas, figura imponente.
3. Alta, apenas por encima de su cara, mirando un poco hacia abajo (picado
   suave), como cuando la foto la saca alguien más alto.
4. Corrida a un costado, en diagonal a unos 45°: el lugar se ve en perspectiva.
5. Muy baja, casi apoyada en el piso, apuntando hacia arriba.
6. Bastante alta, picado marcado, como desde una escalera o un balcón.
7. Lejos con teleobjetivo: perspectiva comprimida, el fondo aplanado y pegado
   a ella.
8. Cerca con gran angular leve: más profundidad y se ve más del lugar.
9. Detrás de algo del lugar (hojas, el marco de una puerta, una percha), que
   queda desenfocado en el borde: foto robada, no posada.

**Dos límites puestos a propósito:**

- **La cámara nunca le gana al encuadre.** Si está pedido el encuadre por zona
  (por ejemplo "de la cintura para abajo" para una bombacha), la cámara sólo
  cambia desde dónde se mira; qué parte del cuerpo entra en el cuadro lo sigue
  fijando el encuadre. Cada renglón de cámara lo dice explícitamente.
- **En lencería y mallas, los dos contrapicados fuertes (2 y 5) se reemplazan
  por la cámara neutra.** Son justamente los ángulos que despiertan al checker
  de salida de Seedream y hacen rebotar la imagen.

Funciona en los dos motores: en Nano Banana (tanto en el set de paneles como en
la foto suelta) y en Seedream/FLUX, que necesita la versión corta en inglés.
Si escribís vos la pose a mano, no se agrega cámara: manda lo que vos pediste.

## Reels: el error "Audio duration must be between 5 and 14.8 seconds" (v2.11.0)

MiniMax H3 Max pide entre 5 y 14,8 segundos de voz por tramo. La app ya agregaba
silencio a los tramos cortos, pero igual rebotaba con un 422 en tramos que en la
pantalla figuraban **arriba** del mínimo, tipo "5,1 s".

**Por qué:** el encabezado de un mp3 declara ~0,05 s de más que lo que realmente
suena (es el retardo del codificador). Un tramo que la app mostraba como 5,1 s
decodificaba 5,02 y el decodificador de fal medía todavía un poco menos: no
llegaba a 5 y lo rechazaba. Como para nosotros pasaba el mínimo, no se le
agregaba silencio y no había forma de darse cuenta mirando la pantalla.

**Qué cambió:** el relleno ahora mira los segundos que **decodifica** el archivo
(no los que declara) y agrega silencio con margen de sobra, hasta 5,8 s. Después
verifica que la pista haya quedado larga de verdad antes de mandarla a fal. El
silencio de más no se ve ni se escucha: el tramo se corta al largo real de la
voz cuando se arma el video.

Si te pasó, no hace falta rehacer nada: tocá **Generar reel** de nuevo.

## Comerciales: un módulo nuevo para videos estilo campaña (comerciales v1.0.0)

Pedido: "un video estilo Rip Curl con estas fotos, movimientos lentos". Videos está
hecho para la vidriera blanca (su prompt de IA ordena fondo blanco y velocidad real) y
Reels para el personaje hablando. Así que va un módulo aparte, `comerciales.py`, en
**/comerciales** (pestaña 🎥 Comerciales en Fotos y link en Videos). Dos maneras:

1. **Kling arma el comercial.** Las fotos van como REFERENCIA (hasta 7) a **Kling 3.0
   Omni** en fal (`fal-ai/kling-video/o3/standard/reference-to-video`, y la versión
   Pro): la 1 es la cara de la modelo, la 2 a la 4 más vistas de ella, la 5 a la 7 el
   lugar. Kling inventa las tomas manteniendo a la misma modelo y la misma prenda, en
   **multi-shot**: hasta 6 tomas y 15 s por tanda; 30 s son dos tandas pegadas. Las
   tomas salen de una **plantilla** (Surf estilo Rip Curl, Playa, Urbano: 12 tomas de
   30 s cada una, escritas en inglés para el motor y en castellano para la pantalla) o
   las escribe ella (se traducen en una llamada). Cada toma con sus segundos. Si fal
   rechaza un campo del pedido (422) se prueban variantes cada vez más simples: sin
   negativo, sin fotos de lugar, sin cfg, un solo prompt, sin formato.
   Precio estimado por segundo: Standard 0,084 USD, Pro 0,112 (ajustables por variable
   de entorno). Las rutas del modelo también, por si fal las cambia.
2. **Foto por foto.** Cada foto es una toma, en su orden. Con la **cámara de edición**
   (una deriva lenta distinta por toma: entra, sale, se corre, baja, va a la cara;
   gratis) o con **IA** (image-to-video de fal, Seedance/Wan/LTX/MiniMax, con un prompt
   de LOCACIÓN: conserva el fondo real, cámara lenta, viento, olas; y el clip se estira
   1,5× si se pide cámara lenta).

Para las dos, la terminación: cortes secos o fundidos (corto 0,5 s, largo 1 s, por
negro), **grade de película** (teal y naranja medido sobre las fotos reales para que el
mar no salga amarillo; cálido; frío; blanco y negro), grano fino, viñeta, franjas de cine
opcionales, **placa final** con el nombre de la marca y una línea chica, y la **misma
cortina musical** que se sube en Videos (una por cuenta), con fade final.

**Y con TUS tomas tal cual (v1.1.0).** "¿Kling no sirve para usar con mis tomas?" Sí,
de dos maneras. (a) En **foto por foto**, Kling imagen a video (`kling-video/o3/…/
image-to-video`, Standard o Pro) es ahora el motor por defecto: tu foto es el PRIMER
CUADRO literal y Kling la continúa, con el clip del largo exacto pedido (3 a 8 s) y la
cámara lenta filmada por él, no estirada. (b) En **Kling arma el comercial**, cada toma
puede llevar **una de tus fotos como guía**: esa foto viaja como referencia de imagen y
la toma la nombra (@ImageN) para copiar su encuadre, su lugar y su luz; hasta 3 fotos de
guía distintas por tanda.

**"Me dio 4 segundos nada más, armó mal" (v1.7.1).** Las capturas del panel de fal lo
mostraron: `kling-video/o3/standard/reference-to-video` rechazaba el pedido con "Input
should be '1', '2', … or '15'": la duración de CADA toma del multi-shot va como texto
("3"), no como número. Se caían las tres variantes con multi-shot y pasaba la de un solo
prompt: Kling filmaba 3 s a su gusto y el comercial salía corto y armado a su manera.
Ahora las duraciones van como texto, hay una variante más (sin la duración total, con el
multi-shot) antes de rendirse al prompt único, y además:
- **Detalle del armado**: cada trabajo guarda qué entró, toma por toma (foto con cámara,
  foto con IA, video, tanda de Kling), cuánto se pidió y cuánto salió; se ve debajo del
  video y en "Ver" del historial. Es lo que hay que mandar cuando algo sale raro.
- **Pegado verificado**: el pegado se mide contra lo que suman las tomas; si queda corto
  se rehace recodificando (y con fundidos, a corte seco); si sigue corto, el trabajo avisa
  en vez de entregar un video mocho.
- El brief del mixto aclara que el material real NO se descarta por inventar comienzo y
  fin: lo inventado se suma.

**Mixto: Kling inventa el comienzo y el fin, el medio va foto por foto (v1.7.0).** "Combinar
Kling comercial con Kling foto a foto: comercial para principio y fin, foto a foto para las
tomas." En el modo foto por foto hay un tilde (activado) "Comienzo y fin inventados por
Kling con tus fotos de referencia": son tomas que NO están en el material y que Kling filma
con las fotos como referencia de la modelo y el traje (el lugar al amanecer, la camioneta
llegando, ella alejándose hacia el mar). Hasta 3 tomas y 10 s por tanda, se pagan como
Kling con referencias (Standard o Pro, a elección). El director las escribe en castellano
y en inglés cuando el tilde está puesto (si no, el brief se lo prohíbe); se editan como
una toma por línea "segundos | qué pasa". Al armar: tanda de comienzo → tomas reales
(fotos y videos, tal cual) → tanda de fin, y encima la apertura, el cierre, el grade y la
música de siempre. Las fijas se igualan a la textura de los clips también en este modo.

**"El director nunca acomodó los videos, los agarró como quiso" (v1.6.1).** El modelo
puede escribir bien la historia y aun así devolver las tomas en el orden en que llegó el
material. Ahora es a prueba de eso: cada toma trae su parte (comienzo, acción, fin) y la
secuencia **se reordena por parte** en el server, conservando el orden interno de cada
una; una toma sin parte va como acción. Y el brief le avisa: "si te queda en el mismo orden
en que llegó el material, casi seguro está mal".

**Como su edición en Canva: comienzo, acción y fin (v1.6.0).** Ella armó a mano un video
de 39 s con sus clips y una línea que se sigue sola. Lo medí cuadro por cuadro y el módulo
aprende de ahí:
- **Comienzo, acción y fin.** Las tres partes de la historia se llaman así en el brief y en
  la pantalla (antes "acto 1, 2, 3"). Con varias modelos la historia es una: el hilo es la
  acción, las modelos se alternan.
- **Título estilo campaña** (nuevo, por defecto): una línea chica arriba ("NEW SEASON"), el
  título grande en sans negrita ("SUMMER 2027") y otra chica abajo ("SWIMWEAR"), escrito
  sobre la primera toma; en negro si la toma es clara y en blanco si es oscura (se mide el
  centro del cuadro). El estilo película (serif, créditos) sigue disponible. El director
  escribe las tres líneas.
- **Grade luminoso** (nuevo, por defecto): su video tiene un brillo medio de 135, igual que
  las fotos; "luminoso" no tiñe, sólo un toque de contraste y color. "Película" queda para
  surf dramático.
- **Velocidad real de base**: "normal" es el ritmo por defecto; "lenta" sólo donde suma
  (agua, pelo, el retrato del fin).
- **Guía por plantilla**: el orden que ella armó en Canva (camioneta → se prepara → va al
  agua → retratos → primer plano) va en el brief como guía de la plantilla Surf; Playa y
  Urbano tienen la suya.

**Apertura y cierre, como una película (v1.5.0).** "Los comerciales empiezan con un
título, algo para hacerte entrar, estilo prólogo de película, al igual que un final." Ahora
hay **Apertura** y **Cierre** en la Terminación, cada uno con tres modos: sobre negro
(una placa de 2,5 s con fundido, antes de la primera toma o después de la última),
escrito sobre la toma (el texto entra y sale con fundido sobre la primera o la última
toma, mientras ya pasa algo) o sin título. Tipografía de créditos: serif grande y una
línea chica en versalitas espaciadas; sobre la toma va con sombra para que se lea. El
**director escribe los dos textos** junto con la historia: la apertura es un gancho de 2 a
5 palabras con la idea del comercial ("Antes que el sol", "Donde rompe la ola"), nunca la
marca; el cierre es la marca o una frase corta, con el @ o la colección en la línea chica.
Y elige el modo de cada uno. Todo se puede cambiar antes de armar. El tilde viejo "Placa
final" sigue valiendo como cierre sobre negro.

**El director cuenta una historia, elige el orden y también mira videos (v1.4.0).** "Los
videos tienen que contar una historia, no pueden ser movimientos y nada más; el director
tiene que elegir qué toma va primero; y que pueda mirar y poner videos, hay algunos que
hizo que me gustaron." Tres cosas, que van juntas:
1. **Historia.** El brief del director cambia de raíz: primero mira TODO el material y
   escribe una historia corta en tres actos con lo que hay (el mundo y la llegada; la
   preparación y la acción; el clímax y el cierre emocional), y recién después arma la
   secuencia para contarla. Ella puede escribir la historia que quiere contar y una
   duración objetivo (15, 30, 45 o 60 s); el director la respeta.
2. **Orden y descartes.** El orden en que se subió el material ya no importa: el director
   devuelve la **secuencia** (qué material, en qué orden, en qué acto) y los **descartes**
   con su motivo. La pantalla reordena el material como la secuencia, muestra la historia
   (título, sinopsis, actos), el acto de cada toma, y deja las descartadas al final sin
   tilde y con su motivo; cada toma tiene un tilde "usar" para sacarla o volver a meterla.
   Lo que el modelo olvida nombrar queda como descarte, nunca desaparece.
3. **Videos como material.** Se pueden subir videos (mp4/mov, hasta 200 MB y 120 s) junto
   con las fotos, y traer **clips de comerciales anteriores** desde el historial (botón
   "Clips" → miniaturas → "+ usar"). El director los mira como tres cuadros (inicio, medio,
   final) más su duración, y elige qué parte usar ("desde" y segundos). Al armar, el video
   va tal cual, recortado, al ritmo pedido (lenta 1,5×, real, rápida), y no cuesta nada.
   En "Kling arma el comercial" sólo se usan las fotos.
Compatibilidad: el pedido viejo con `foto_ids` sigue andando.

**"No hay motor para videos de 1 segundo" (v1.3.1).** No lo hay: Kling baja hasta 3 s,
Seedance y Wan hasta 5. Se hace como en cualquier edición: se filma el mínimo y se corta.
En foto por foto las tomas con IA ahora pueden durar 1, 1,5 o 2 s (flashes): se le pide al
motor su mínimo, se corta al largo pedido y se paga el mínimo (Kling 3 s). En las lentas
el flash también va estirado 1,5×. El director sabe que la rápida puede ser un flash de 1
o 1,5 s, ideal de a dos o tres seguidos. En "Kling arma el comercial" las tomas del
multi-shot ya aceptaban 1 s.

**Foto fija y clip de IA no pegan (v1.3.0).** "La combinación de imagen fija y en
movimiento no sale bien, las calidades son distintas." Es así: la toma de cámara sale del
original a 2400 px, nítida, y el clip de Kling Standard a 720p, más blando. Dos cosas:
1. **Mezcla de tomas**, nueva opción del modo foto por foto: "Todas con IA" (por defecto:
   misma textura en todo el video, cobra vida todo), "Que el director elija" o "Todas con
   cámara". El director recibe la mezcla en su brief y la respeta; el pedido la fuerza
   igual por si el modelo se olvida.
2. **Igualar textura** (activado): si el video mezcla, cada toma fija se baja a la
   resolución real del motor (720 o 1080 según el motor) y se vuelve a subir, más un
   desenfoque leve, para que quede del mismo palo que los clips. Medido sobre la foto 04:
   bordes 5,95 nítida, 4,79 sólo reescalada. Con "Todas con IA" no hace falta.
Para clips más nítidos, Kling Pro entrega 1080p (0,112 USD/s contra 0,084).

**El primer comercial real salió oscuro (v1.2.2).** Medido sobre el video que salió: brillo
medio 88 contra 139 de las fotos. Aislando cada parte del look sobre las fotos reales, el
grade no oscurecía nada (145 → 144) y la **viñeta** de ffmpeg con su ángulo por defecto
(PI/5) bajaba de 145 a 104. Ahora va con PI/12: oscurece un 5 % y sólo cierra apenas las
esquinas.

**Y la cámara lenta era tibia.** En el mismo video, 6 cuadros seguidos de una toma de Kling
(0,2 s entre cuadro y cuadro): la cabeza giraba 90° en 1,2 s, velocidad de la vida. Ahora
en las tomas **lentas**, con el estirado activado (viene activado), a Kling se le pide un
clip más corto (los segundos ÷ 1,5, mínimo 3) y se estira en la mesa de edición hasta el
largo pedido: cámara lenta de verdad y más barata (una toma de 4 s pide 3 a Kling).

**"Failed to fetch" (v1.2.1).** Con 10 fotos del celular el pedido pesaba 30 o 40 MB en un
solo JSON y el navegador cortaba la conexión. Ahora cada foto se sube al server **de a una,
apenas se elige, tal cual, sin achicar** (se guarda a resolución completa, con la rotación
del EXIF aplicada; 7 días), y el director y el armado mandan sólo los ids. Para el video la
foto va a 2400 px como mucho (la salida es 1080×1920: más píxeles no suman) y para que el
director la mire, a 900 px. La miniatura de la pantalla es aparte. Si una subida falla se
reintenta 3 veces, y si se corta la conexión el mensaje lo dice y las fotos ya subidas
quedan. Un id vencido o raro devuelve un aviso claro y no sale del directorio de la cuenta.

**El director (v1.2.0).** "Una IA con skills de comercial que para cada imagen pida qué
movimiento darle, cámara lenta o rápida, o dejarla foto; y que entienda el estilo." En el
modo foto por foto hay un botón **"Que el director decida"**: un modelo de visión con un
brief de director de comerciales (Rip Curl, Billabong, Roxy) mira TODAS las fotos en su
orden y, por cada una, propone **motor** (IA para que cobre vida, o cámara para dejarla
foto con una deriva), **ritmo** (lenta, real o rápida), **segundos**, **qué pasa** en la
toma (en castellano para la pantalla y en inglés para el motor) y **por qué**, en una
línea. Entiende el estilo de dos lados: la plantilla elegida y lo que ella escribe con sus
palabras ("estilo Rip Curl crudo con energía", "romántico y dorado"), que manda. Y define
el **look** completo (grade, tipo de corte, franjas de cine, grano y qué música le iría),
que se aplica solo a la Terminación; todo se puede corregir después. Lo que devuelve el
modelo se acota siempre (una toma por foto, valores válidos, segundos de las listas).
El **ritmo** existe ahora por toma: cambia el prompt de la IA (cámara lenta, velocidad
real o un golpe de energía), el estirado de los clips (1,5×, tal cual o 0,85×) y la
deriva de cámara (apenas, más recorrido, o de golpe frenando como un flash).

**Primer comercial real (v1.1.1).** fal aceptó el pedido, lo puso en cola y recién al pedir
el resultado devolvió `422: Prompt must not exceed 512 characters` (el texto de cada toma
del multi-shot tiene ese tope). Dos arreglos: el prompt por toma se arma corto y se
recorta en palabra entera a 512 como máximo (medido: el peor caso da 512 justo), y las
variantes del pedido se prueban también cuando el rechazo llega con el resultado, no
sólo al enviar.

Probado con las 10 fotos reales de surf por la tubería completa de ffmpeg (10 tomas de
cámara, fundido largo, película, cine, placa, música: 18,5 s en 90 s de CPU) y las
rutas HTTP con un fal simulado que rechaza el primer pedido y acepta la variante.

## ESTA TOMA al tope: pose, plano, cámara y rincón mandan de verdad (v2.61.0)

Pedido: "solucioname el enfoque, las poses y el recorrido del lugar sin cambiar la
modelo ni la prenda". Leí un pedido completo de una toma de set tal como le llega a
Gemini: **20.000 caracteres**, y la pose, el tamaño de plano, la cámara y el rincón
estaban **a la mitad**, después de renglones que los contradecían. Lo que cambia:

1. **El bloque "ESTA TOMA" va arriba**, en el primer cuarto del pedido, justo después
   del cuerpo, la época y lo que ella escribió, y ANTES de la identidad y la prenda. Dice
   explícitamente: "la modelo y la prenda NO cambian, cambia sólo esto". Al final del
   pedido hay una **revisión final** que remite a ese bloque.
2. **Sin renglones que lo contradigan.** La "Puesta en escena" decía "Pose: natural,
   espontánea y relajada" y "Encuadre: cuerpo entero de pies a cabeza" ANTES de la pose
   obligatoria y del plano americano; ahora remiten a ESTA TOMA. El bloque de ENERGÍA
   pedía "manos en el pelo o en la cintura", "variá la mirada", "se apoya, se sienta o
   se recuesta": otra pose encima de la pedida. En la toma individual la energía va
   **dentro** de la pose. Y con una época elegida, el PROHIBIDO del final ya no tacha
   "inventar aros y pulseras": los de la onda sí van.
3. **Rincones de exterior.** Los 10 rincones eran de interior (pared, puerta, ventana,
   mueble, esquina de dos paredes, pasillo). En una pileta, "contra la ventana" no
   significa nada. Si el escenario es al aire libre (pileta, playa, jardín, terraza,
   calle, campo…) se rota por 10 rincones de exterior: al borde del agua, la entrada,
   bajo una palmera, el punto más abierto con el cielo, la reposera o el banco, el piso,
   una fachada o muro, la escalera o desnivel, el camino, entre plantas. Si nombra un
   interior (living, local, habitación) gana el interior. En los dos motores.

Sin época ni lugar, y con la variación automática apagada, el pedido queda como estaba.

## La apoyada muestra el frente de la prenda, y la época es una lista cerrada (v2.60.1)

Dos cosas más del mismo set de los 80:

1. **En la toma "apoyada" salió otra bikini, con otros colores.** Esa pose era "DE
   PERFIL puro": de costado la prenda casi no se ve y el modelo la reinventa. Ahora es
   **de tres cuartos**, con el frente de la prenda entero a la vista y la orden de
   copiar su diseño y colores exactos (en los dos motores, mujer y hombre). Además en
   Seedream el bloque que cuida **dónde va cada color de la prenda** (GARMENT PANELS)
   era un "extra" y, con una época elegida, era el primero que se caía por largo:
   pasa a los esenciales, y el tope del prompt sube de 4.200 a 4.500 (se midió que
   hasta 4.641 anda) para no perder tampoco las aclaraciones de la usuaria. Medido en
   las 140 combinaciones época × pose: el bloque de paneles está en todas.
2. **El maquillaje cambiaba entre fotos (rubor en una, no en otra).** La época pasa a
   ser una **lista cerrada**: cada ítem (peinado, cada elemento del maquillaje, cada
   accesorio, las uñas) va en TODAS las tomas con la misma intensidad; nada se saca en
   una ni se agrega en otra. Y en las tomas siguientes del set se compara **ítem por
   ítem** con la toma previa.

## La época ya no pelea con el pelo del avatar (v2.60.0)

En un set de 4 con "Onda de la modelo: años 80", dos fotos salieron con la onda
(pelo batido, sombra celeste, argollas) y dos con el pelo natural del avatar. El
pedido tenía **dos órdenes contradictorias sobre el pelo**: "copiá EXACTO el pelo de
la foto del avatar / de las tomas previas" y "peinala como en los 80". Y la onda iba
al final del pedido, donde ya se había visto que se ignora. El modelo resolvía la
pelea al azar, toma por toma.

Ahora hay una sola lectura posible, en los dos motores:

- **La onda va al tope del pedido**, junto al tipo de cuerpo, antes que la identidad.
- **El avatar y las tomas previas aportan la PERSONA** (cara, color natural de pelo,
  piel y físico). El rótulo de cada imagen y el bloque de identidad dicen que el
  **peinado, maquillaje, uñas y accesorios NO se copian de esas fotos**: los define
  la onda, aunque en la foto de referencia esté al natural.
- **En las tomas siguientes del set**, el bloque de consistencia pide el mismo
  arreglo que en las tomas previas, y si una salió al natural, que no la imite.
- **Seedream**: la línea STYLING va pegada a la identidad (antes de la prenda) y la
  identidad aclara que el peinado no sale de la foto de referencia.

Sin época elegida, el pedido queda exactamente como estaba.

## Un botón para apagar la variación automática, y las épocas con un solo look (v2.59.0)

Un set de 4 salió mal: la modelo cambiaba de peinado en cada foto, un top salió de
otro color y los ángulos elegidos no se respetaron. Dos causas eran mías:

1. **Cada época ofrecía alternativas** ("pelo batido… *o* una cola alta con
   scrunchie… *o*…" — siete en la de los 80). El modelo elegía una distinta en cada
   toma. Ahora cada época es **un solo look fijo**, y el prompt ordena **el mismo
   peinado, maquillaje y accesorios en todas las tomas del set**.
2. **El tamaño de plano decía que "manda sobre la cámara"**: le estaba diciendo al
   modelo que ignore el ángulo elegido a mano. Ahora dice que el ángulo se respeta
   tal cual y que el plano sólo define cuánto cuerpo entra desde ese ángulo.

Y para que nunca más quedes atada a lo automático, en **Ajustes → Ajustes técnicos**
hay un interruptor nuevo: **"Variación automática por toma (cámara, recorrido,
encuadre)"**. En **No**, la app vuelve a como era antes de la v2.48: la pose trae su
propio encuadre, la cámara va **sólo si la elegís a mano** en el selector, y no se
recorre el lugar. Vale para los dos motores. Viene en **Sí**.

## Si Gemini bloquea una toma de lencería, reintenta con la pose de catálogo (v2.58.0)

Con el diagnóstico completo de un set de colores (4 tomas: pasaron *de perfil* y
*detalle de espalda*, se bloquearon *de frente* y *en el piso*) quedó claro que
**lo nuevo no era el problema**: las dos bloqueadas llevaban cámara de frente y
cuerpo entero, lo más neutro que hay. Lo que las bloqueaba era **el texto de la
pose** en ropa interior:

- *De frente*: "cadera quebrada, una mano jugando con el pelo… media sonrisa **cómplice**".
- *En el piso*: "tirada en el piso (… **la cama**), el entorno **tocando la piel**,
  mirada **a cámara desde abajo**".

Sumado a un cuerpo definido como "busto grande, glúteos grandes", Gemini lo lee
como sugerente y corta.

Para Seedream ya existía una **versión de catálogo** de cada pose delicada. Para
Gemini no: cuando bloqueaba, reintentaba sin las tomas previas pero **con la misma
pose**, y volvía a bloquear.

**Ahora:** si Gemini bloquea una toma de lencería o malla, se reintenta **una sola
vez** con la versión de catálogo de esa pose (de pie derecha y relajada · sentada
en el piso con las piernas plegadas a un costado · etc.) y una expresión tranquila.
Si la pose original pasa, **te queda la original**: la de catálogo sólo aparece
cuando hace falta. En el diagnóstico la toma dice *"reintento con pose de catálogo
(Gemini bloqueó la original)"*.

## Por qué se bloqueaban tomas de lencería (v2.57.0)

Con IMAGE_SAFETY bloqueándose tomas del set de colores, fui a mirar el prompt real.
Aparecieron dos cosas que se me habían pasado al agregar la cámara, el recorrido y
el encuadre.

### El renglón que mantiene el tono de catálogo se estaba cayendo

El prompt de Seedream tiene un tope de 4.200 caracteres. Los bloques se dividen en
**esenciales** (nunca se tiran) y **extras** (se van cayendo de atrás para adelante
hasta entrar). El bloque que dice *"estilo catálogo de lencería moderno tipo
Intimissimi / Aerie, actitud relajada y elegante"* estaba entre los **extras**.

Los renglones nuevos de cámara, parte del lugar y tamaño de plano entraron como
**esenciales** y se comían **1.190 de los 4.200** caracteres. Con una descripción
real de producto, eso empujaba fuera **6 bloques**… y uno de los primeros en caer
era justo el del tono de catálogo. Sin ese renglón, la foto se va para otro lado.

Dos arreglos: el bloque de categoría pasa a **esencial** (no se cae nunca) y las
notas en inglés de los tres renglones nuevos se escribieron **compactas** — de
1.190 a **649** caracteres, sin perder lo que dicen. El castellano, que va a Nano
Banana y no tiene tope, quedó igual de explicado.

### En lencería no había freno para los encuadres cerrados

Cuando armé la rotación de encuadres le puse el freno de lencería a las **cámaras**
(los contrapicados fuertes no salen) pero **me olvidé de los tamaños de plano**. Así
que en ropa interior podía tocarle *"plano corto: el cuadro corta a la altura del
pecho"* o *"cuerpo entero ajustado, llenando el cuadro"* — que es exactamente el
tipo de imagen que hace saltar el filtro.

Ahora en lencería y mallas esos dos quedan fuera de la rotación, y quedan los otros
cuatro (cuerpo entero, de la cintura para arriba, de la rodilla para arriba y ella
chica en el lugar), así que la variedad no se resiente.

## La onda de la modelo: hacer producciones de época (v2.56.0)

Para hacer una producción **de los 80** había que escribirle a mano el pelo, el
maquillaje, las uñas y los aros en el campo de accesorios, y aun así salía a
medias. Ahora hay un selector, **"Onda de la modelo (época)"**, con paquetes
completos y coherentes:

| Estilo | Qué le hace a la modelo |
|---|---|
| Natural | Nada: queda como en la ficha (es lo que viene puesto). |
| **Años 80** | Pelo batido con mucho volumen, sombras celestes o violetas hasta la ceja, rubor en diagonal, labios fucsia, aros grandes, uñas largas rojas. |
| **Años 90** | Lacio con raya al medio, labios marrones con delineado oscuro, cejas finas, choker fino, broches mariposa. |
| **Y2K / 2000** | Mechas claras en la cara, gloss brillante, sombras con glitter, lentes chiquitos ovalados, todo con brillo. |
| **Años 70** | Ondas suaves o afro, párpados en tierra y dorado, piel bronceada, argollas grandes, anteojos redondos. |
| **Años 50 / pin-up** | Rulos marcados y victory rolls, delineado con alita, labios rojo mate, pañuelo al pelo, aros de perla. |
| **Rockera** | Pelo despeinado con textura, ojos ahumados, varios anillos de plata, choker de cuero. |
| **Glam de noche** | Ondas grandes con brillo, ojos ahumados prolijos, iluminador, aros largos que brillan. |
| **Minimal / actual** | Pelo prolijo, cara lavada, aritos chicos dorados, uñas cortas. |
| **Deportiva** | Pelo atado, vincha, cara lavada, reloj deportivo. |

Cada uno define las cuatro cosas: **pelo, maquillaje, uñas y accesorios**.

**Lo que el estilo NO puede tocar** (está escrito en el prompt, en los dos idiomas):

- **La prenda.** Sigue siendo la real del producto, tal cual sus fotos, y tiene
  prohibido agregarle ropa de época encima — nada de camperas, calentadores ni
  chalecos que no estén en las fotos.
- **La cara.** Sigue siendo la misma persona del avatar: cambia el arreglo, no la
  identidad.
- **Lo que vos ya elegiste.** Si pusiste un peinado o escribiste accesorios en la
  ficha, esos mandan sobre los del estilo.

**El lugar y la decoración no los cambia**: eso sale de lo que escribas en
Fondo/escenario. Si querés la producción entera de los 80, poné también el lugar
ahí ("un salón con luces de neón y sillones de cuero").

Anda en los dos motores, en la foto suelta y en el set.

## Encuadres variados, sombra propia y nada de marcas ajenas (v2.55.0)

### Los encuadres eran casi todos iguales

En un set de cuatro salían **tres cuerpos enteros**. El motivo: las poses del
listado traen su propio tamaño de plano ("PLANO MEDIO", "CUERPO ENTERO"), pero
los renglones de **cámara** y de **parte del lugar** que agregamos antes empujan
los dos hacia lo abierto ("todo el ambiente por delante", "el piso ocupa la mayor
parte del cuadro", "de lejos con zoom") y le ganaban al de la pose.

Ahora el tamaño de plano es **su propio renglón obligatorio que rota** con la
toma, y **a la pose se le saca el suyo** para que no haya dos órdenes peleando.
Los seis encuadres que rotan: cuerpo entero · de la cintura para arriba · de la
rodilla para arriba · ella chica en el lugar · del pecho para arriba · cuerpo
entero bien pegado.

Tres excepciones pensadas: no se mete cuando manda el **encuadre de la prenda**
(bombacha, corpiño), cuando la pose **ya es un encuadre** (primer plano de cara,
detalle de prenda, detalle de espalda) o cuando el **ángulo elegido ya decide el
tamaño** ("Bien lejos, todo el lugar" y "Muy cerca, a un paso").

### Ahora proyecta sombra

No había **ninguna** regla de sombra propia: por eso quedaba pegada encima del
fondo, que es de lo que más delata una foto de IA. Ahora tiene que proyectar su
sombra sobre el piso, la pared o el mueble de al lado, con la forma y la dureza
que corresponden a la luz de la escena (sol fuerte = sombra marcada; interior
nublado = sombra suave), más una sombra de contacto más oscura donde el cuerpo
toca una superficie.

### Nada de marcas de otros en la escena

Salió una foto con una **botella de Coca-Cola** al lado de la toalla. No había
nada que lo impidiera: sólo estaba prohibido inventar logos *en la prenda*.
Ahora ningún objeto de la escena puede llevar logos, etiquetas ni nombres de
marcas reales — las botellas, vasos, toallas, bolsos y revistas van lisos o con
un diseño inventado sin texto legible.

### Apoyarse es apoyarse

La regla de contacto existía pero se rompía **de perfil contra algo vertical**:
parecía apoyada contra el marco de una ventana pero el hombro no llegaba a tocar.
Ahora el hombro y el brazo tienen que apoyar de verdad, aplastándose un poco
contra la superficie, y el cuerpo queda inclinado **hacia** el apoyo.

## En el celular ya se ven las opciones avanzadas (v2.54.0)

**El problema medido:** en un celular de 390x664, el encabezado —que queda pegado
arriba— ocupaba **292 px, el 44% de la pantalla**. Las nueve solapas (Generar,
Producto, Variar color, Editor, Avatares, Videos, Personajes, Ajustes,
Presupuesto) se apilaban en **tres renglones**. Con casi media pantalla tapada,
tocar "⚙️ Opciones avanzadas" abría un panel que no llegaba a verse.

**Qué cambió, sólo en pantallas de hasta 560 px:**

- Las solapas van en **un solo renglón que se corre con el dedo** (se ve la
  siguiente asomando, para que se note que hay más).
- El logo, el título y los márgenes del encabezado se achican.
- Al abrir un panel largo (Opciones avanzadas, Elegir poses del set, Set de
  colores) **la pantalla se lleva sola hasta ahí**: antes se abría por debajo de
  lo que estabas viendo y parecía que no había pasado nada.

**Resultado medido:** el encabezado pasó de **292 px a 98 px** (del 44% al 15% de
la pantalla), y al tocar "Opciones avanzadas" el primer control queda a la vista.

En la computadora no cambia nada (verificado a 1200, 820 y 600 px). Las otras
pantallas —Reels, Videos, Personajes— ya estaban bien porque tienen menos
solapas: 98 y 119 px.

**Queda pendiente:** el panel de opciones avanzadas abierto son unas **6
pantallas** de scroll en un celular. Se puede partir en secciones (Producto /
Modelo / Escena / Extras) si molesta.

## La diagonal, el dron, y que el recorrido no repita (v2.53.0)

Tres cosas que salían mal al probarlo:

### La diagonal salía frontal igual

El renglón decía "cámara corrida a un costado, en diagonal a unos 45 grados", y
el modelo movía la cámara pero **dejaba la foto frontal y simétrica**: el ángulo
estaba, la perspectiva no. Ahora el renglón describe **qué tiene que pasar en la
imagen**: las líneas del piso, las paredes y los muebles se van en diagonal hacia
un punto de fuga a un costado, se ven **dos caras** de las cosas (el frente y el
lateral), un hombro queda más cerca de la cámara que el otro, y está prohibido
que salga una foto frontal y simétrica. El "un paso al costado" también dice
ahora que las líneas salen inclinadas.

### "Desde arriba de todo" → "Desde el cielo (dron)"

No se entendía qué era. Ahora es lo que tiene que ser: la cámara **como un dron**,
muy por encima y apuntando hacia abajo. Si está acostada, sentada o en el piso es
**cenital puro** — la cámara justo encima, perpendicular, y **el fondo de la foto
es el piso** (la arena, el pasto, la alfombra, las sábanas), sin horizonte, sin
techo y sin paredes. Si está de pie, igual va muy por encima de su cabeza mirando
fuerte hacia abajo.

### El recorrido repetía el mismo rincón

Dos causas, las dos arregladas:

1. **Las tomas previas le arrastraban el fondo.** En Nano Banana, cada toma nueva
   recibe las anteriores como guía para que sea la misma persona. Ese bloque le
   decía "no copies la pose ni el encuadre"… **pero no decía nada del fondo**. Así
   que copiaba el rincón de la primera toma. Ahora le dice expresamente que lo que
   se ve detrás de ella tiene que ser **claramente distinto** al de las tomas
   previas, y que si se parece, la toma está mal.
2. **Los rincones se parecían entre sí.** "Contra una pared", "corrida a un borde"
   y "en el medio del ambiente" son tres cosas distintas de decir, pero **en una
   foto se ven casi iguales**. Los diez rincones se reescribieron para que cada uno
   diga **qué tiene que VERSE detrás de ella**: la pared llenando el fondo · el
   marco de una puerta con otro ambiente detrás · la ventana con lo que hay afuera ·
   todo el ambiente entre ella y la cámara · el mueble grande ocupando medio cuadro ·
   el piso ocupando casi todo · la esquina donde se juntan dos paredes · los
   escalones yéndose para arriba o para abajo · el pasillo alargándose a los lados ·
   plantas o ropa colgada entrando desenfocadas por delante.

## En tus poses escritas, el ángulo y el recorrido ahora sí valen (v2.52.0)

La v2.51.0 le puso ángulo y recorrido a las poses del listado, pero **en las
poses escritas por vos no se notaba nada**. Mirando el prompt renglón por renglón
aparecieron dos motivos:

1. **Tu pose no tenía prioridad.** Viajaba como un renglón más de la lista de
   puesta en escena (`- Pose: sentada en el mostrador`), mientras que las poses
   del listado van con un encabezado **"POSE DE ESTA TOMA (obligatoria, máxima
   prioridad)"**. Y el ángulo y la parte del lugar quedaban flotando sueltos más
   abajo, sin conexión con la pose, perdidos en un prompt de 11.000 caracteres.
   Ahora los tres van **juntos y en el mismo bloque obligatorio**, con la misma
   fuerza que una pose del listado.

2. **Se contradecían entre sí.** Si escribías "sentada en el mostrador" y el
   recorrido le decía "está en el umbral de una puerta", el modelo tenía dos
   órdenes incompatibles y tiraba una. Ahora, **si tu pose ya dice dónde está**
   (mostrador, espejo, ventana, pared, piso, cama, escalera, vidriera…), el
   recorrido **se calla**: manda lo que escribiste vos. Si tu pose no dice dónde
   ("riéndose con el pelo al viento"), ahí sí se le asigna una parte del lugar.

**De paso:** las poses escritas también rotan el ángulo con 🎲 Variado. Antes
sólo llevaban ángulo si se lo elegías a mano.

## Mis poses, y que el set recorra el lugar (v2.51.0)

### Mis poses: las que escribís vos, guardadas y tildables

Antes había un cuadro de texto donde escribías las poses del set, una por línea,
y **mandaban sobre los tildes**: o usabas las del listado o usabas las tuyas, no
se podían mezclar, no se podían tildar y no tenían ángulo de cámara.

Ahora tus poses son una lista igual que las de arriba:

- Las escribís una vez (podés pegar varias de una, una por línea) y **quedan
  guardadas en tu cuenta**.
- Cada una tiene su **tilde** y su **ángulo de cámara**, igual que las del listado.
- **Se combinan**: podés hacer un set con tres poses del listado y dos tuyas.
- Cada una tiene su tachito para borrarla.
- Si una dice "las prendas colgadas solas en una percha" o algo parecido, esa toma
  sale sin modelo — como ya pasaba antes.

### El set ahora recorre el lugar

**El problema:** con una puesta en escena armada (un local, una casa, la playa),
las seis tomas del set salían **todas en el mismo rincón**. Cambiaba la pose y
cambiaba la cámara, pero el lugar entero quedaba sin usar.

**Qué se agregó:** cada toma del set transcurre en **otra parte del mismo lugar**,
rotando: contra una pared o en una esquina · en el umbral o el marco de una puerta ·
junto a la ventana · al fondo del ambiente · junto al mueble grande que el lugar ya
tenga · en el piso · en el medio, despejada · corrida a un borde · en un escalón o
escalera · cerca de la entrada.

Son **relativos a propósito**: no nombran objetos concretos, describen una parte
del lugar que vos describiste. Y cada uno aclara dos cosas: que es **el mismo
lugar** de las otras tomas (no se cambia de local) y que **el lugar no se amuebla**.

Esto sólo se activa cuando describiste un escenario. Con un fondo liso de estudio
no hay nada que recorrer, y no se dice nada.

### "Apoyada" ya no le mete un mueble al lado

La pose de apoyarse seguía saliendo mal: en vez de llevarla hasta donde hay algo
para apoyarse, el modelo **le agregaba un mueble o una pared** justo al lado, en el
mismo punto donde ya estaba.

Las cuatro poses de apoyo (la de perfil y la "fundida con el ambiente", en el
listado de mujer y en el de hombre, más las dos de Seedream en inglés) ahora dicen
expresamente: **prohibido agregar un mueble, una pared, una baranda o un objeto que
el lugar no tenga; movela HASTA DONDE de verdad hay algo** (la pared, el marco de
una puerta, una columna, el mostrador). Si en todo el lugar no hay nada, no se
apoya en nada.

## 15 ángulos, con nombres que se entienden (v2.50.0)

Los 9 ángulos de la v2.49.0 tenían nombres de fotógrafo ("contrapicado suave",
"teleobjetivo", "gran angular") que no decían nada si no sos fotógrafa. Ahora son
**15** y cada uno se llama por lo que hace el fotógrafo:

| Nombre en el desplegable | Qué hace el fotógrafo |
|---|---|
| Normal, de frente | La de siempre: parado enfrente de ella. |
| Desde más abajo | Se agacha hasta la cintura y apunta un poco para arriba: las piernas se ven largas. |
| De costado, en diagonal | Se corre bastante a un costado: se ve el fondo en perspectiva. |
| Desde más arriba | La saca desde un poco más alto que su cara. Como cuando te la saca alguien más alto. |
| De lejos, con zoom | Se aleja y usa zoom: el fondo queda pegadito atrás y todo más prolijo. |
| Muy cerca, a un paso | Se le pone casi encima: foto íntima, como sacada por una amiga. |
| Desde el piso | Apoya la cámara casi en el piso: se ve el techo o el cielo detrás. |
| Bien lejos, todo el lugar | Se va bien atrás y entra todo el ambiente: ella chiquita adentro del lugar. |
| Desde arriba de todo | Se sube a una escalera o un banquito y la mira bien desde arriba. |
| Un paso al costado | Un pasito al costado: casi de frente pero el lugar deja de verse plano. |
| De cerca, se ve el lugar | Se acerca con un lente que agarra más ancho: se ve más del ambiente. |
| De costado del todo | Se para justo al lado y la toma de perfil, sin cambiarle la pose. |
| De abajo y de costado | Las dos juntas: agachado y corrido. El más "de revista". |
| Agachado, al pecho | Se agacha un poco, a la altura del pecho. Cambio chiquito que ya se nota. |
| Espiando, medio tapada | Desde atrás de unas plantas, una puerta o una percha: parece robada. |

**Además, en la pantalla hay un listado desplegable** ("📷 ¿Qué es cada ángulo?")
con esta misma explicación, tanto en el selector de poses del set como al lado
del campo de la foto suelta. Sale armado del mismo listado que usa el prompt, así
que si mañana se agrega un ángulo aparece solo también ahí.

**El orden importa:** están acomodados para que "🎲 Variado" alterne — alto, bajo,
lejos, cerca — y no te salgan dos parecidos seguidos. Un set de hasta 14 tomas no
repite ningún ángulo.

**En lencería y mallas** son tres los que se saltean cuando rota solo (los que
miran desde abajo, que hacen rebotar la imagen en Seedream). Quedan 12 rotando,
así que la variedad no se resiente. Si los elegís vos, se respetan igual.

## El ángulo de cámara ahora lo elegís vos, toma por toma (v2.49.0)

En la v2.48.0 la cámara empezó a moverse sola, pero no alcanzaba: no había forma
de decir *esta* toma la quiero desde abajo y *esta otra* de lejos. Ahora hay un
**selector de ángulo al lado de cada pose**.

**Dónde está:**

- **Set de poses** (🎬 Elegir poses del set): al lado de cada tilde, su propio
  desplegable de ángulo.
- **Foto suelta** (Generar): un campo "Ángulo de cámara" al lado de "Pose".
- **Regenerar una toma puntual**: un desplegable al lado del de la pose.

**Las opciones son las 9 de siempre** (ojos de frente · contrapicado suave ·
picado suave · diagonal a 45° · desde el piso · picado alto · teleobjetivo de
lejos · gran angular de cerca · foto robada) más **🎲 Variado**, que es lo que
viene puesto: rota sola y no repite ángulo dentro del set.

**Tres cosas que cambiaron por dentro:**

1. **"Variado" ahora rota por posición en el set, no por número de pose.** Antes,
   tildar la pose 1 y la 10 daba el mismo ángulo (hay 9 posiciones de cámara y el
   número de pose daba la vuelta). Ahora la primera toma del set usa el primer
   ángulo, la segunda el segundo, y así: nunca se repite.
2. **En lencería y mallas, "Variado" rota entre los ángulos seguros** en vez de
   mandarlos todos a la cámara neutra. Antes, esquivar los dos contrapicados que
   hacen rebotar la imagen en Seedream hacía que dos tomas salieran desde el
   mismo lugar — justo lo que se quería arreglar. Ahora esquiva esos dos y sigue
   habiendo variedad. **Si elegís vos el ángulo, se respeta igual**, aunque sea
   lencería: es tu decisión (ojo que ahí Seedream puede rebotar la imagen).
3. **Se sacó una regla vieja que clavaba la cámara.** El bloque de física del
   prompt decía "CÁMARA: a la altura de los ojos de un fotógrafo parado (~1,60 m)"
   con un "salvo que se pida otro ángulo" que el modelo ignoraba. **Ésa era la
   razón de fondo por la que todo salía frontal**, y por la que la v2.48.0 se
   notaba tan poco. Ahora esa regla dice que la altura la fija el renglón de
   cámara de la toma, y que la línea del horizonte tiene que corresponder a esa
   altura (cámara baja → se ve el techo; cámara alta → se ve más piso).

Si escribís la pose a mano y además elegís un ángulo, **valen las dos cosas**:
la pose sale tal cual la escribiste y la cámara se para donde pediste. Y el
ángulo nunca cambia el encuadre de la prenda: eso lo sigue mandando el encuadre.

Anda igual en los dos motores, Nano Banana y Seedream/FLUX.

## Encuadre de la prenda (adultos, v2.44.0)

El "Encuadre" escrito viajaba como un renglón más de la puesta en escena, y
cada pose del set trae su propio tamaño de plano ("CUERPO ENTERO", "PLANO
MEDIO") con la orden de respetarlo "exactamente". La pose siempre le ganaba, y
una bombacha salía de pies a cabeza. En Opciones avanzadas hay ahora un
selector **Encuadre de la prenda**: prenda de ABAJO (de la cintura para abajo,
sin cara), prenda de ABAJO de cerca (cintura a rodillas), prenda de ARRIBA (de
la cintura para arriba, con cara), prenda de ARRIBA de cerca (hombros a
cintura), plano medio, o cuerpo entero siempre. Ese encuadre MANDA sobre el
tamaño de plano de cualquier pose: la pose aporta la postura, la orientación y
el gesto, y a las poses del pool se les saca el "CUERPO ENTERO" / "FULL BODY".
Vale para la foto suelta, el set de poses (incluidos los paneles: todos con el
mismo encuadre) y el set de colores, en Nano Banana y en fal. Se guarda en las
plantillas de artículo. El campo de texto libre sigue existiendo como
"Encuadre extra". Si Nano Banana bloquea una toma sin cara (a veces pasa con la
cintura para abajo en lencería), el reintento seguro va sin el encuadre por
zona; con Qwen o FLUX no hay ese problema.

## La cámara recorre la prenda (videos v2.10.0)

"Ahí hice lo del video: no recorre la prenda, sólo hace zoom en la toma." El macro de
v2.9 ya era de verdad (se veía la copa acanalada, el bretel sobre la piel), pero la cámara
se quedaba quieta sobre UN detalle y apenas entraba. Ahora viaja:

- **Detalle (recorrido macro)**: Gemini ubica varios detalles de confección y la cámara va
  de uno al siguiente, ordenados de arriba hacia abajo (los breteles → la costura del
  escote → el elástico), hasta tres por toma, con zoom de macro y arranque y llegada
  suaves en cada tramo. Si en la foto hay un solo detalle, va del detalle al resto de la
  pieza. La misma foto dos veces en Detalle arranca por otro detalle.
- **Arriba, Abajo, Prenda entera**: la cámara baja por la pieza de arriba hacia abajo,
  viendo un 62% de ella por vez.

Cómo se hace: se recorta la zona que abarca todo el viaje, se la agranda con nitidez IA
hasta el ancho que necesita el zoom del viaje (no sólo el del video), y `zoompan` mueve la
ventana entre los puntos. En la lista cada toma dice el camino: "recorrido → el escote de
encaje → los breteles (recorte + nitidez IA ×4×2)". Medido en la prueba: el clip arranca
con el escote en el centro del cuadro y termina con los breteles en el centro.

## Mis fotos son las tomas: a Drive va sólo el video (videos v2.9.1)

"Si mis fotos ya son las tomas, por favor no las vuelvas a guardar en Drive: son fotos que
ya subí, que ya tengo, no que creo." Con "Mis fotos YA son las tomas" los cuadros del
trabajo son tus propias fotos, y el guardado las subía como "cuadro 1, cuadro 2…". Ahora en
ese modo a Drive va sólo lo nuevo: el video. Si el trabajo era "sólo cuadros", no sube nada
y lo dice ("Nada nuevo para guardar en Drive: tus fotos ya son tuyas"). Con "Sacarle el
fondo a mis fotos" sí se guardan, porque esas imágenes sobre blanco son nuevas.

## Macro de verdad: alguien mira la prenda y recorta el detalle (videos v2.9.0)

"El mapeo no funciona: no hay un worker mirando la prenda, algo se tiene que dar cuenta de
la prenda y pasarla en zoom en serio, en los detalles, costuras, breteles… no un zoom
normal." Tenía razón: el mapeo de v2.8 movía la cámara sobre la foto entera y, a lo sumo,
entraba al doble. A 2x un bretel sigue siendo un puntito.

Ahora una toma con 🎯 es otra cosa:

1. **Alguien mira la prenda.** Gemini ubica en tu foto la prenda, la pieza de arriba, la de
   abajo y una LISTA de detalles de confección, del más vendedor al menos: breteles y
   reguladores, escote y su costura, encaje o bordado, elástico o cintura con logo, cierre o
   broche, moño, etiqueta, ruedo. Cada uno con su recuadro ajustado.
2. **Se recorta ESE detalle de tu foto**, con un poco de aire y en el formato del video.
3. **Se lo agranda con nitidez IA** (fal `aura-sr`, super-resolución fiel: no dibuja
   nada nuevo) si al formato de salida le faltan píxeles; hasta dos pasadas (×4 y ×2) para
   un bretel chiquito. Si es una zona grande de una foto grande, no hace falta y no se cobra.
4. **La toma arranca ya sobre el detalle** y la cámara entra apenas (1,22).

"Detalle (macro real)" es eso. "Arriba", "Abajo" y "Prenda entera" hacen lo mismo con su
zona. La misma foto puesta dos veces en Detalle muestra dos detalles distintos (el escote,
después los breteles). En la lista cada toma dice qué macro es y cómo se hizo: "macro → los
breteles (recorte + nitidez IA ×4)". El presupuesto anticipa una mirada y una nitidez por
macro. Variables: `VIDEOS_UPSCALER` (modelo de fal, por defecto `fal-ai/aura-sr`) y
`VIDEOS_PRECIO_UPSCALE` (0,02 por defecto).

Medido en la prueba: en la foto con la prenda pintada, el clip macro arranca con el detalle
ocupando el cuadro y el recorte fijo de antes ni lo mostraba.

## Mis fotos con cámara: el mapeo de prenda (videos v2.8.0)

Con "Mis fotos YA son las tomas" y el motor **cámara**, el movimiento recortaba cada foto
hacia un punto fijo (el de la toma del catálogo: el macro al centro, el "de abajo" a un
62% de altura) pensado para el cuadro llave que dibuja la IA, siempre centrado y en fondo
blanco. En una foto tuya la prenda está donde está: el macro terminaba en la pared y el
"de abajo" en la rodilla.

Ahora cada toma de cámara tiene sus chips **🎯** (en "El video, toma por toma", sólo con
tus fotos): **Apagado / Prenda entera / Arriba / Abajo / Detalle (zoom)**. Se elige toma
por toma (v2.8.1) y se elige A QUÉ apunta (v2.8.2: "me dio prendido y no hizo zoom en
serio": las tomas "Mi foto N" caían en "la prenda entera", que en una foto de cuerpo entero
es casi todo el cuadro y no da zoom; ahora elegís "Detalle" y entra hasta el doble). Viene
en "Detalle" en los macros del frente y de la espalda, en "Abajo" en el macro de abajo, en
lo que pidan tus tomas escritas, y apagado en los planos abiertos. Gemini mira esa foto una
vez y ubica cuatro recuadros: la prenda entera, la pieza de arriba, la de abajo y el detalle
más vendedor (el escote, el encaje, el cruce de breteles, un moño…), y la cámara entra
hacia la zona elegida (si en esa foto no la encontró, a la prenda entera):

- **Plano entero, caminata, hero, de espalda** → la prenda entera (zoom hasta 1,45).
- **Medio 3/4** → la pieza de arriba.
- **Macro del frente / de la espalda** → el detalle (zoom hasta 2), o la pieza de arriba
  si no encontró un detalle.
- **Macro de abajo** → la pieza de abajo (zoom hasta 1,8).
- **Tomas tuyas** → por lo que dicen: "cintura", "ruedo", "short", "bombacha" van a la
  parte de abajo; "escote", "bretel", "encaje", "moño", "costura", "zoom" al detalle; lo
  demás a la prenda entera.

El movimiento termina con esa zona en el centro del cuadro, con un 15% de aire, sin
pasarse del zoom que admite la nitidez de la foto. Se mide en la prueba: en una foto con
la prenda pintada abajo a la derecha, el macro termina con el detalle en el centro y el
recorte fijo de antes lo dejaba al borde. Cada toma dice en la lista a qué apuntó
("cámara → el escote de encaje"). Vale también con "Sacarle el fondo a mis fotos". Cuesta
centésimas de centavo por foto (una mirada de Gemini, con caché: la misma foto en tres
tomas se mapea una vez). Si el mapa falla, va el recorte fijo de siempre y la toma lo dice.

## Videos de producto (pestaña 🎬 Videos, en `/videos`)

Hace el video de vidriera blanca: tu modelo con tu prenda parada en un limbo
blanco infinito —sin paredes, sin esquinas, sin horizonte, sólo la sombra de
contacto en el piso— y la cámara entrando hacia el detalle de la prenda.

Subís la foto de tu publicación (la que YA tiene a la modelo con la prenda
puesta) y sale de ahí: misma cara, mismo cuerpo, misma prenda.

**Son dos etapas, y por eso funciona.** Primero cada toma se dibuja como FOTO
con el mismo motor de imágenes de Luma (plano entero, medio 3/4, espalda, los
macros y el hero). Después cada una de esas fotos es el PRIMER CUADRO
literal del clip, y al modelo de video sólo se le pide el movimiento de cámara.
Los modelos de video no saben ponerle tu prenda a una modelo: si el clip arranca
de un flat-lay, inventan la prenda y la cara. Arrancando de un cuadro que ya es
exactamente lo que querés, sólo tienen que moverlo.

La PRIMERA toma es el ancla: las demás se generan mirándola, y por eso la cara,
la luz y el blanco no cambian de toma en toma. El inspector de prenda (el mismo
de las fotos) revisa esa toma ancla: si la prenda salió distinta de la real, la
rehace antes de gastar un peso en video.

### Varias modelos, varios colores (los "looks")

Un **look** es una modelo con su color. Si querés un video con cuatro modelos,
cada una con la prenda en otro color y cada una haciendo su toma, se prende
**"Varias modelos / varios colores"** arriba de las fotos:

- Cada foto muestra un numerito arriba a la izquierda: tocalo para mandarla al
  look 1, 2, 3 o 4. Tocando la foto (no el numerito) la ponés como la que
  **manda** en su look: de ella salen la cara, el cuerpo y el color.
- A cada look le podés poner nombre ("Coral", "Azul"). Ese nombre viaja al
  prompt como el color de esa toma, que es lo que evita que se le escape el
  color de la toma de al lado.
- Abajo de las tomas aparece **"De qué look sale cada toma"**: una fila por
  toma, en orden, y elegís de qué look sale.
- Hasta 4 looks y 12 fotos por video.

**Por qué hace falta y no alcanza con subir las fotos juntas.** El ancla es una
sola por look, no una por video: sin esto, las cuatro modelos salían con la cara
de la principal, porque todas las tomas miran a la primera. Y las fotos que no
son la principal entran al prompt como *la verdad del diseño de la prenda*, así
que pasarle cuatro colores juntos es pedirle una prenda de cuatro colores a la
vez — de ahí salían los tonos raros. Ahora cada toma ve SÓLO las fotos de su
look.

Ojo con el gasto: el inspector de prenda revisa **una vez por look** (antes era
una sola vez en todo el video), y cada revisión que sale mal paga un cuadro
extra. Con 4 looks eso son, como mucho, 4 cuadros más.

- **Las tomas las elegís vos.** Tocás las que querés y quedan en el orden en que
  las tocaste (el numerito del chip). Hasta 8 por video. Además del plano
  entero, el 3/4, la espalda, la caminata y el hero, están los macros: el del
  **frente** (escote, drapeado, costura), el de la **espalda** (breteles,
  cierre, terminación de atrás) y el de **abajo** (short, bombacha o bikini:
  cintura, ruedo, cómo calza).
- **Y si el detalle que querés no está en la lista, lo escribís vos.** El botón
  "+ Una toma mía" agrega un renglón donde ponés qué se ve, en castellano ("primer
  plano del ruedo del short, de costado"). Ese texto es el encuadre del cuadro
  llave, y para el clip se traduce solo al inglés, que es el idioma en el que los
  motores de video entienden mejor. Hasta 4 tomas tuyas por video.
  El renglón muestra el número de orden de esa toma, o un "–" si quedó afuera de
  la lista: escribir el texto no alcanzaba, había que tener el chip prendido, y
  el texto seguía en pantalla igual. Ahora, si escribís en una que estaba
  afuera, vuelve sola; y si igual quedó afuera, al generar te frena y te avisa
  en vez de sacar el video sin ella.
### Bajarle el precio: quién mueve cada toma

**El motor de video es el 90% de lo que sale un video.** Las 5 tomas de 6s por
defecto son US$0,51 de cuadros y US$4,50 de video. Por eso lo que baja la cuenta
no es ahorrar en las imágenes, es elegir bien quién mueve cada toma. En la lista
**"El video, toma por toma"** cada una tiene su motor:

- **Con IA** (Veo / Wan): mueve a la modelo de verdad — respira, camina, la tela
  se sacude. Es lo único que sirve donde el cuerpo se mueve.
- **Sólo cámara** (US$0): el movimiento lo hace ffmpeg recortando el cuadro,
  como en una mesa de edición. Tarda segundos, no cuesta nada, y el detalle sale
  pixel por pixel de la foto: no hay forma de que invente una costura. La contra
  es que mueve la CÁMARA, no a la modelo — en un macro no se nota, en un plano
  entero la modelo queda congelada y sí se nota (el panel te avisa en esas
  tomas).

Y con **"Mis fotos YA son las tomas"** no se dibuja ningún cuadro: la foto 1 es
la toma 1, la foto 2 la toma 2, y no pagás imágenes. Sirve cuando ya tenés las
fotos hechas en Luma y sólo querés el armado.

Las dos cosas juntas, en un video de 6 tomas con 2 de IA y 4 de cámara:
**US$1,80 contra US$6,01**. El estimador ya lo muestra desglosado antes de
generar.

- **La prenda deja de cambiar de toma en toma.** Antes de dibujar nada, Luma
  mira tus fotos y escribe una ficha de la prenda: el color exacto de cada
  parte, la tela y los detalles. Esa ficha va como TEXTO en todas las tomas —el
  texto no se desvía, una foto de referencia sí se interpreta— y el inspector
  revisa TODAS las tomas, no sólo la primera. Sin esto, un pijama bordó con
  encaje negro salía con la espalda negra satinada y lisa: otra prenda.
- **Marcá de qué lado es cada foto.** Debajo de cada una dice FRENTE, y
  tocándola cambia a PERFIL o ESPALDA. Con eso, el análisis de la prenda sabe
  cuál es la espalda de verdad (y si no le diste ninguna, avisa "deducida, sin
  foto" en vez de inventarla), y el inspector compara una toma de atrás contra
  las fotos de atrás, no contra el frente.
- **Los NO salen del análisis de TU prenda.** El mismo análisis que usa la app
  de fotos devuelve una lista de errores típicos para esa prenda en particular
  ("no inventar encaje atrás", "mantener la escala de la estampa") y esos NO
  viajan en todas las tomas. Y en el video hay un bloque de NO fijo —no cambies
  la cara, no camines en el lugar, nada de cámara lenta— escrito DENTRO del
  prompt y no sólo en el campo de prompt negativo, porque ese campo lo lee Veo
  pero los motores de fal ni lo reciben.
- **La modelo entiende qué está vendiendo.** Cada toma lleva su intención: la de
  espalda está para mostrar los breteles y el cierre, la de abajo para mostrar
  cómo calza en la cadera. La pose, la mirada y las manos tienen que servir a
  eso. Antes salían poses lindas pero mudas, que no señalaban nada.
- **La caminata deja de parecer una cinta de correr.** La cámara está fija en
  trípode y la modelo se ACERCA: arranca chiquita y termina mucho más cerca. Si
  su tamaño en el cuadro no cambia, la toma está mal — y así salía.
- **Transiciones.** Cortes secos (lo que hacen las marcas, y sigue siendo lo que
  viene puesto), fundido a blanco o fundido cruzado, los dos de 0,35s. Sirven
  cuando una toma entera va pegada a un macro: el salto de tamaño pega feo. El
  fundido a blanco, sobre fondo blanco, casi no se nota y es el que mejor tapa
  ese salto.
- **Los macros ya no terminan en una mancha.** Pedían "la tela llenando todo el
  cuadro" y terminaban en una pared de color sin nada que mirar. Ahora cierran
  en un plano corto pero LEGIBLE, donde el detalle todavía se reconoce.
- **Un trabajo nunca queda colgado.** Termina siempre en "listo" o en "error".
  Si algo falla antes de empezar —el KV que no contesta, el disco lleno— ahora
  se ve el error en vez de quedar en "En cola…" para siempre. Y si pasan más de
  4 minutos sin novedades, el panel lo dice y te sugiere frenar: si ya hay tomas
  hechas, te arma el video con esas.
- **Cada toma dura lo que vos querés.** En la lista "El video, toma por toma",
  al lado del motor, elegís los segundos de ESA toma: con IA 4, 6 u 8 (lo que
  aceptan los motores) y con cámara 2 a 6. Una caminata necesita tiempo para
  que la modelo cruce el cuadro; un macro sobre una foto quieta a los 3 segundos
  ya mostró todo. Con un único número para todo el video, o la caminata quedaba
  corta o los macros eternos. El precio y el largo total se actualizan solos.
- **La toma de cámara se iguala a la calidad del motor.** El cuadro llave sale
  en 2K y Seedance Lite entrega 720p: pegadas una al lado de la otra, la
  diferencia canta y el video parece armado con dos cosas distintas. Ahora la de
  cámara se baja a la misma resolución real que entrega el motor. Si querés las
  dos nítidas, el que sube es el motor (Seedance Pro sale a 1080p).
- **El macro del short se toma DESDE EL COSTADO**, a la altura de la cadera. De
  frente y centrado es la toma que más falla: la rechaza el filtro de contenido
  o sale rara. De costado se ve mejor el calce y el ruedo, y no se traba.
### Sacarle el fondo a tus fotos (en vez de generar nada)

El chip **"Sacarle el fondo a mis fotos"** hace lo que harías en Canva, pero
armado: le saca el fondo a cada foto tuya, la pega sobre blanco y le dibuja la
sombra de contacto. **Eso** es cada toma, en orden.

No se dibuja nada. La prenda y la cara son las de tu foto **pixel por pixel**,
así que no hay forma de que cambien el color, el diseño ni la cara — que es todo
lo que veníamos peleando. Y sale **US$0,004 por foto** contra los ~US$0,10 de
dibujar el cuadro de cero.

La contra es una sola, y es grande: **sólo tenés las poses que ya fotografiaste**.
Si no tenés una foto de espalda, no hay toma de espalda. Generar sirve para
inventar tomas que no existen; recortar sirve para que las que sí existen queden
perfectas.

Combinado con "Sólo cámara" en todas las tomas, un video sale por centavos y no
pasa por ningún modelo generativo.

- **Una toma nunca abre el plano.** El motor de video sólo tiene el PRIMER
  cuadro: todo lo que no está ahí lo tiene que inventar, y lo inventa. Si la
  toma arranca cerrada o de espaldas y el movimiento abre para mostrar más, la
  cara que aparece es una cara NUEVA — otra persona. Por eso ahora las tomas
  sólo se acercan, nunca se alejan, y en las que no se ve la cara (los macros y
  la espalda) está prohibido que aparezca. El giro del 3/4 también se achicó:
  girar hasta quedar de frente obligaba a inventar la mitad de la cara que no
  estaba en la foto.
- **La modelo MODELA.** Cada toma tiene una acción concreta —corre el pelo para
  despejar la espalda, sigue la costura con los dedos, cambia el peso de pierna,
  baja la mirada a la prenda y la vuelve a subir— y las manos siempre hacen algo
  con intención, nunca cruzadas adelante. A una modelo no le pagan por ser
  linda: le pagan por vender la prenda.
- **El inspector ahora se ve.** Cada toma muestra su nota (`prenda 9/10`) al
  costado, verde si aprobó y roja con el detalle de las diferencias si no. Antes
  sólo quedaba registro cuando corregía, así que un inspector que no corría y
  uno que aprobaba una prenda equivocada se veían igual: en blanco. Y podés
  subirle la exigencia desde el panel — flojo (7), normal (9) o exigente (10)—
  sin tocar Ajustes. Si te aprueba una prenda que está mal, ponelo en 10.
- **Botón de frenar.** Mientras el trabajo corre hay un ✋ Frenar. Corta entre
  toma y toma: la que está en curso ya se pidió y ya se paga, pero todo lo que
  venía después no se gasta. Si frenás durante los cuadros, no se toca un peso
  de video y los cuadros hechos quedan guardados. Si frenás durante el video, se
  arma igual con las tomas que ya estaban pagas — se entrega y se sube a Drive,
  en vez de tirar a la basura lo que ya se gastó.
- **Mirá los cuadros primero.** El botón "Ver los cuadros primero" genera sólo
  las fotos (centavos) y no toca el video. Si te gustan, generás el video.
- **Tope por video.** Si el video no entra en el tope que pusiste, saca tomas
  del final y te avisa cuáles. El tope MENSUAL de Presupuesto sigue mandando
  igual, y lo gastado se anota aunque el trabajo falle a la mitad.
- **Audio**: mudo (como los videos de las marcas), o con locución argentina y
  subtítulos. La música se sube una vez y queda para todos tus videos.
- **Precio**: se ve antes de generar. Las 5 tomas de 6s que vienen por defecto
  salen ~US$5 en Veo Fast; el mismo video con Wan (necesita `FAL_KEY`), ~US$2.
  Los motores, de más barato a más caro por segundo (a 1080p, que es lo que se
  pide porque el video se entrega en 1080x1920):

  | Motor | US$/s | 5 tomas de 6s |
  |---|---|---|
  | **Seedance Lite** (el que viene puesto) | **0,036** | **1,08** |
  | LTX 2.3 Fast (fal) | 0,04 | 1,20 |
  | Wan 2.6 (fal) | 0,05 | 1,50 |
  | Veo 3.1 Lite | 0,08 | 2,40 |
  | LTX 2.5 Fast (fal) | 0,13 | 3,90 |
  | Seedance Pro (fal) | 0,148 | 4,44 |
  | Veo 3.1 Fast | 0,15 | 4,50 |
  | LTX 2.5 Pro (fal) | 0,17 | 5,10 |
  | MiniMax H3 (fal) | 0,26 | 7,80 |
  | Veo 3.1 | 0,40 | 12,00 |

  **El que viene puesto es Seedance Lite**, porque en la prueba real salió mejor
  que Veo Fast y que Wan — y sale la cuarta parte que el Veo que estaba puesto
  antes. Manda lo que se vio, no lo que decía la ficha técnica. Se cambia desde
  el panel, o para todos los videos con `VIDEOS_MOTOR_DEFAULT`.

  **Los nuevos no son más baratos: son más caros.** LTX 2.5 Pro y MiniMax H3
  salen MÁS que Veo Fast. Si querés probar uno, probalo en UNA toma antes de
  mandarle el video entero: la diferencia se paga por segundo y por toma.

  **Seedance Pro es el mismo Seedance pero a 1080p** en vez de 720p. Si el Lite
  te gustó, ese es el candidato más obvio a mejorarlo: misma familia, cuatro
  veces el precio, el doble de resolución.
- **Si elegís un motor y no se usa, ahora te lo dice.** Antes, un motor que este
  archivo no conocía —el caso típico es el panel viejo que quedó en la caché del
  navegador— caía a Veo Fast en silencio, y el síntoma era "cambié el motor y me
  siguió usando Gemini". Y si elegís un motor de fal sin la key cargada, el
  trabajo se frena ANTES de dibujar los cuadros, que son los que se pagan.

Las tomas que vienen marcadas (caminata → giro → espalda → macro → hero, 30
segundos) salen de medir un video de catálogo real: 6 clips de 5 segundos,
cortes secos y sin audio. El zoom pasa ADENTRO de cada clip, no sólo al cortar:
la toma de espalda arranca con la modelo entera y termina en primer plano de
los breteles.

**Por qué antes se veía "de IA".** Los modelos embellecen solos: alisan la piel,
emparejan la cara, afinan el cuerpo y planchan la tela, y ahí la modelo deja de
parecer una persona. Ahora se les pide lo contrario con nombre y apellido —
poros, lunares, líneas de expresión, el mismo cuerpo de la foto, la tela con sus
arrugas—. En el movimiento pasaba lo mismo por otro lado: salía en cámara lenta,
con la modelo dura como maniquí y los pies patinando sobre el piso. Ahora el clip
va a velocidad real, la modelo respira y parpadea, los pies apoyan de verdad
(talón y punta) y la cámara va sobre slider, firme, en vez del temblequeo de
cámara en mano que le pedíamos antes.

Variables opcionales en Railway:
- `FAL_KEY` — habilita los motores de fal (Wan, Seedance, MiniMax H3).
- `FAL_MINIMAX_MODEL`, `FAL_LTX_PRO_MODEL`, `FAL_LTX_FAST_MODEL`,
  `FAL_LTX23_MODEL` — sólo si fal les cambia la ruta a esos modelos. Igual que
  `FAL_WAN_MODEL` y `FAL_SEEDANCE_MODEL`: se corrige sin tocar el código.
- `VIDEOS_PRECIO_MINIMAX`, `VIDEOS_PRECIO_LTX_PRO`, `VIDEOS_PRECIO_LTX_FAST`,
  `VIDEOS_PRECIO_LTX23` — si fal les cambia el precio. **Los precios salen de la
  documentación pública, no de una factura**: si ves que no coincide con lo que
  te cobran, corregilo acá y el estimador vuelve a decir la verdad.
- `VIDEOS_PREFIX` — si querés los videos en otra ruta que no sea `/videos`.

Dos cosas para tener en cuenta:
- **Veo necesita una key de Google con facturación habilitada.** Sin eso te
  responde 403 y hay que usar Wan o Seedance.
- **Los videos se guardan solos en tu Google Drive** apenas están listos, y el
  panel te dice si entraron de verdad (con el link) o si falló. Antes no había
  UNA línea de Drive en los videos: quedaban sólo en el disco del server, que
  sin un volumen montado en `/data` se borra en CADA deploy. Un video son varios
  dólares: perderlo es pagarlo dos veces.
- **Si Drive no está conectado, te avisa ANTES de generar**, arriba del botón.
  Enterarse después de que el video ya salió —y ya se pagó— no sirve de nada.
  Se conecta en Ajustes → Google Drive.
- **A Drive va el video Y los cuadros**, siempre. Cada cuadro es una foto de
  campaña en 2K o 4K con la modelo en fondo blanco: se paga aparte y sirve sola
  para la publicación. Un frame arrancado del video de 1080p no es lo mismo.

## Personajes (pestaña 👤 Personajes, en `/personajes`)

Tu **persona digital**: una modelo con cara y cuerpo fijos, personalidad propia,
memoria, humor que cambia con los días, y que genera contenido para la marca.
Le hablás como por WhatsApp, se saca fotos con tu ropa, te manda audios con su
voz, habla a cámara en video y cada día te propone qué publicar.

### Cómo se arma (en este orden)

1. **Crear el personaje.** Nombre, edad, ciudad, marca, personalidad, historia,
   cómo habla, qué le gusta y qué nunca hace. Y su apariencia (piel, pelo,
   ojos, contextura…) para generarle la cara. Todo se puede cambiar después
   desde la Ficha.
2. **Aprobar un retrato** (Ficha). Se genera con IA (una imagen 4K, rehacé
   hasta que te guste), o subís una foto (idealmente la original en 4K: se
   guarda a 3200 px casi sin comprimir), o usás uno de los avatares de la
   pestaña Avatares (ojo: los avatares se guardan a 1536 px aunque los hayas
   generado en 4K; si tenés el original en Drive, subilo como retrato). **Atajo:** al crear el personaje podés elegir uno de tus
   avatares directamente: su cara queda como retrato aprobado, y su ficha de
   cuerpo (contextura, altura, edad) completa la apariencia. Sólo falta la
   hoja del paso 3. Cuando aprobás, la app **estudia la cara** y guarda su
   descripción: eso, más el retrato, va en TODAS las fotos y videos que salen
   después. Por eso la cara no cambia.
3. **Generar la hoja de identidad** (Ficha). UNA imagen 4K de 3 paneles
   mirando el retrato: perfil 3/4, cuerpo entero de frente y de espalda. La
   app la corta en 3 y las guarda. Con esto queda fijo también el cuerpo.

### Qué hace

- **Charla.** Le escribís y contesta como ella, en rioplatense, corto. Si le
  pedís una foto, te contesta y aparece el botón **📸 Sacar la foto** con el
  precio: la foto se genera recién cuando tocás. Adjuntá con 📎 la foto real de
  una prenda y pedile que se la ponga: viaja como referencia de producto, con
  las mismas reglas de fidelidad de prenda que la pestaña Fotos.
- **Memoria.** De cada charla guarda hechos nuevos (hasta 40) que ve en la
  Ficha y podés editar. Los usa en las charlas siguientes.
- **Humor, energía y racha.** La energía baja si pasan días sin hablarle y
  sube con la racha de días seguidos. El humor sale de su diario y de la
  charla. Todo eso entra al cerebro: si hace 4 días que no le hablás, lo nota.
- **Hoy.** La primera vez que la abrís cada día escribe su diario (cómo
  amaneció, qué hizo) y **3 propuestas de contenido** concretas, cada una con
  escena, outfit, encuadre y caption listo, y su botón **Hacelo**.
- **🎙️ Escuchar.** Cada respuesta suya se puede oír con su voz (Gemini TTS,
  acento rioplatense; la voz se elige en la Ficha).
- **🗣️ Que hable a cámara.** Sobre una foto de la galería (o el retrato), un
  clip de 8 segundos donde dice la frase que escribas (hasta 22 palabras): Veo
  3.1 pone la voz y mueve los labios en el mismo clip. Si no sabés qué decir,
  "que lo escriba ella".
- **✨ Que se mueva.** De una foto de la galería sale un clip corto (5 o 10 s)
  con movimiento natural: respirar y mirar a cámara, caminar despacio, girar
  y volver, acomodarse el pelo, selfie en el espejo, la cámara que se acerca,
  o lo que escribas vos (en castellano, se traduce solo). Nada raro ni
  exagerado: el prompt lo prohíbe. Van por los motores de fal (Seedance, Wan,
  MiniMax) porque **no rechazan lencería ni bikinis**; Veo sí. La cara, el
  cuerpo, la prenda y el fondo son los de la foto, y el inspector revisa el
  clip al terminar. Es la forma de hacer esos videos de "modelo en ropa
  interior con movimiento natural" que se ven en Instagram, pero con TU
  personaje, no con la cara de una famosa.
- **🕺 Movete vos.** Tu video es la referencia: de él salen el movimiento,
  los gestos, la cámara y el encuadre. Es Wan 2.2 Animate por fal.ai (la misma
  key de fal que usa Videos). El modal va en 3 pasos: **1) tu video**
  (grabate en calza y remera, celular quieto, luz pareja, hasta 20 s);
  **2) cómo está vestida**: con una prenda real que adjuntás (fotos del
  producto) o con la ropa de una foto de ella; **3) el fondo**: lo describís
  y la IA lo crea, subís una foto de un lugar, el de una foto de ella, o el de
  tu video. Al tocar Generar, la app toma un cuadro de tu video y **arma la
  foto de la escena**: ella con esa ropa, en ese fondo, en tu misma postura y
  encuadre (si estás sentado, la sienta y le pone un asiento acorde). Esa
  foto queda en la galería y es la referencia del video, que sale con el
  fondo quieto. Con "el de mi video" es modo Reemplazo: ella entra en tu
  escena y queda tu audio, pero como el motor redibuja el cuadro entero el
  fondo puede "respirar" si el celular no estaba apoyado.
  **El formato también tiene que calzar.** Si tu video es horizontal y la
  escena sale vertical, el motor mete un video apaisado en un cuadro vertical:
  ella queda chiquita y lejos, aparece el borde de tu escritorio estirado y la
  escena se mezcla con la de tu video (pasó en la tercera prueba). Ahora la
  escena se genera en el formato de tu video, y si tu video es horizontal el
  modal ofrece recortarlo a vertical centrado (9:16) para reels; el cuadro
  guía se recorta igual. Lo más simple: grabate en vertical.
  **Por qué la escena tiene que calzar con tu video.** Si la referencia es de
  cuerpo entero parada y vos estás sentado en plano medio, el motor estira tu
  esqueleto para que entre en la foto y los brazos salen como tubos (pasó en
  la primera prueba). Por eso la escena se arma siempre desde un cuadro de tu
  video.
  **Cuánto tarda y la resolución.** La resolución casi no cambia el tiempo
  (ver "Tiempos reales" arriba): lo que manda son los segundos del video.
  Viene puesta 480p; 720p sale mejor y tarda casi lo mismo. El modal muestra un
  cronómetro con el estimado y el estado real de fal (en la cola, dibujando).
  **Si el server se reinicia** (un deploy) con un trabajo a medias, se retoma
  solo desde fal al volver a la galería. Y si un trabajo se perdió del todo,
  en el modal hay "Recuperar de fal": pegás el request id del panel de fal
  (fal.ai → Requests → Copy request id) y lo termina acá.
  **Motores** (se elige en el paso 1):
  *Wan 2.2 Animate* (~US$0,08/s): arma la foto de la escena primero y después
  el video; acepta lencería. *One-to-All Animation* (~US$0,10/s, a
  confirmar): pesos abiertos, transferencia "sin alineación" para cuando tu
  encuadre y el de la foto no calzan; sólo anima sobre el fondo de su foto.
  *Seedance 2.0* y *rápido*: quedan en la lista pero **rechazan videos con
  personas reales** (política de ByteDance, probado el 14/9: "may contain
  likenesses of real people"); con tu video no sirven. Kling quedó afuera:
  rechaza bikinis y lencería.
  **Tiempos reales.** Wan tardó ~75 s de proceso por cada segundo de video,
  casi igual a 480p (1234 s por 16 s) que a 720p. Un video de 16 s son 20
  minutos; uno de 6 s, unos 8. Grabá corto.
  **Modelos.** Reemplazo: `fal-ai/wan/v2.2-14b/animate/replace` (el último
  Animate que hay en fal). Animación: `fal-ai/wan/v2.2-14b/animate/move`.
  Existe una versión liviana (`fal-ai/wan-motion`, más rápida y barata) que se
  activa con `FAL_ANIMATE_MOVE_MODEL`, pero en la prueba real deformó los
  brazos. Seedance: `bytedance/seedance-2.0/reference-to-video` y
  `…/fast/reference-to-video` (`FAL_SEEDANCE_REF_MODEL`,
  `FAL_SEEDANCE_REF_FAST_MODEL`; precios en `PERSONAJES_PRECIO_SEEDANCE_REF`
  y `…_FAST`).
  **El inspector revisa el video.** Cuando el clip está listo, el mismo
  inspector de prenda de Fotos mira 3 cuadros (principio, medio, final) y te
  da una nota de 1 a 10 con lo que cambió. Adjuntá las fotos reales de la
  prenda en el modal para que compare contra el producto; sin fotos, compara
  contra la foto de referencia. La nota queda en la galería. Lo mismo pasa con
  los clips de "que hable a cámara". (Se apaga con `qc_prenda = no` en
  Ajustes, igual que en Fotos.)
  **Prenda en la mano:** todo lo que queda dentro de tu silueta se redibuja,
  la prenda incluida. Si la querés mostrar sin que la toque el motor, dejala
  colgada en una percha o sobre una mesa AL LADO tuyo, fuera de tu silueta.
- **🎬 Video.** Cualquier foto de la galería se manda a la pestaña Videos con
  un toque y entra como la foto principal del video de vidriera. Mismo flujo
  que con una foto de publicación: cuadros llave y movimiento toma por toma.
- **Galería.** Todo lo que sale (fotos y clips) queda ahí, con su caption
  editable, para rehacer (↻ con una corrección), bajar o borrar. Si Drive está
  conectado, cada foto y clip se sube solo.

### Entrenar un LoRA de ella (Ficha → Entrenamiento)

Le enseña su cara y su cuerpo al modelo de video Wan 2.2 (trainer de fal) con
la hoja, las fotos de la galería y sus videos, todo con su frase gatillo
(`NOMBRE_PJ`). Después los videos salen con ella sin foto de referencia por
pedido, y en foto a video la cara se corre menos.

- **Texto a video** aprende de fotos (y videos si hay). Sirve para el botón
  "Video 5 s" de la ficha: escribís qué hace y sale ella.
- **Foto a video** necesita VIDEOS de ella en la galería (hacé antes un par
  con "Que se mueva" o "Movete vos"). Sirve para "Que se mueva" eligiendo el
  motor "Wan 2.2 con su LoRA".
- Empezá con la **prueba corta de 100 pasos** (~US$0,40): tarda unos 10
  minutos y te dice si vale la pena el completo de 1000 (~US$4, 30 a 60 min).
  Lo ideal son 15 o más fotos; con la hoja y 10 fotos de la galería alcanza
  para probar. Se sigue en Galería → En curso y se retoma solo si el server
  se reinicia. Hasta 6 LoRAs por personaje.
- Variables: `FAL_WAN_TRAINER_T2V`, `FAL_WAN_TRAINER_I2V`, `FAL_WAN_LORA_T2V`,
  `FAL_WAN_LORA_I2V` (rutas en fal), `PERSONAJES_PRECIO_PASO_T2V/I2V` y
  `PERSONAJES_PRECIO_LORA_SEG` (precios).

### Qué cuesta

Los precios salen de los Ajustes (los mismos de Fotos) y todo pasa por el
mismo tope mensual del Presupuesto:

- Retrato: una imagen 4K. Hoja de identidad: una imagen 4K (se cambia con
  `PERSONAJES_CALIDAD_IDENTIDAD`). Los personajes nuevos sacan fotos a la
  calidad de Ajustes (4K por defecto); se baja desde la Ficha.
- Cada foto: una imagen a la calidad de la Ficha (1K, 2K o 4K).
- Charla y diario: centavos por mensaje (no se anotan en el ledger para no
  llenarlo de ruido).
- Audio: ~US$0,02. Clip hablando: 8 segundos del motor elegido (Veo Fast
  ~US$1,20; Veo estándar ~US$3,20). **Veo necesita una key de Google con
  facturación habilitada**, igual que en Videos.
- Que se mueva: los segundos del motor elegido (Seedance ~US$0,18 el clip de
  5 s; Wan ~US$0,25; MiniMax ~US$1,30).
- Movete vos: ~US$0,08 por segundo de tu video (un reel de 15 s, ~US$1,20).
  El precio es el de la documentación de fal: si no coincide con lo que te
  cobran, corregilo con `PERSONAJES_PRECIO_MOVETE`.

### Variables (opcionales)

- `PERSONAJES_PREFIX` — otra ruta que no sea `/personajes`.
- `PERSONAJES_TEXT_MODEL` — el modelo del cerebro (default `gemini-3.6-flash`;
  Google dio de baja `gemini-2.5-flash` para cuentas nuevas el 14/9/2026). Si
  Google jubila otro modelo, la app lee el que sugiere en el error y reintenta
  sola con ese (también en Videos, para el guion y las traducciones).
- `PERSONAJES_TTS_MODEL` — el modelo de voz (default `gemini-2.5-flash-preview-tts`).
- `PERSONAJES_PRECIO_MOVETE` — US$ por segundo de Movete vos (default 0.08).
- `PERSONAJES_MOVETE_MAX_SEG` — tope de segundos por video (default 20).
- `FAL_ANIMATE_REPLACE_MODEL` / `FAL_ANIMATE_MOVE_MODEL` — si fal le cambia
  la ruta a Wan Animate (default `fal-ai/wan/v2.2-14b/animate/replace` y `…/move`).

Dos cosas para tener en cuenta:
- **El personaje es inventado.** No uses la cara de una persona real que no
  sea vos: legalmente y para las plataformas tiene que ser sintético. Instagram
  y TikTok piden etiquetar el contenido generado con IA.
- **La cara en video todavía puede correrse un poco.** Por eso el clip arranca
  de una foto que ya es exactamente ella, y el prompt le prohíbe redibujarla.
  Si en un clip se corre, rehacelo: no cobran distinto por rehacer.

## Reels: la escena con ropa interior puesta sale por Seedream (v2.13.0)

"¿Cómo hacemos para solucionar el tema de la escena con el safety de Gemini si la mujer
lleva un conjunto de lencería?" Igual que en Fotos: con **Seedream** (fal), que no tiene
ese filtro. La foto de la escena de ella tiene ahora un selector, **Motor de la foto de
ella**:

- **Automático** (viene así): va a Gemini (Nano Banana, el que mejor mantiene la cara) y, si
  bloquea, rescata con Seedream en vez de gastar otra vuelta paga en modo catálogo que
  bloqueaba igual. Si ella lleva ropa interior o malla puesta (por lo que escribiste en
  "Cómo está vestida", o porque en "Mirá lo que llevo puesto hoy" el producto es de
  lencería), va **directo a Seedream** sin pasar por Gemini.
- **Sólo Gemini**: como antes (bloqueo → reintento en modo catálogo → aviso).
- **Sólo Seedream**: siempre fal.

Hace falta la API key de fal (la misma del motor FLUX de Fotos). Para Seedream el pedido
va en inglés y corto: la cara viaja como un recorte del retrato (Seedream copia la
composición de la primera imagen que recibe; con el retrato entero salía siempre el mismo
plano), después las fotos del producto y, al final, la primera escena del reel para la
continuidad del lugar. Lleva el marco de catálogo de e-commerce ("la vendedora de la marca
mostrando lo que vende"), el encuadre del tramo, el micrófono, tus detalles (traducidos) y
el look elegido. En cada tramo queda anotado con qué salió (`escena_motor`).

**El motor sin filtro de fal: Qwen Image 3 (v2.13.1 / fotos v2.65.0).** "Si hay en el
mercado un motor mejor sin filtros en fal, meteme ese." Seedream no tiene el filtro de
entrada de Gemini, pero sí un checker de SALIDA de ByteDance que a veces rechaza poses de
lencería, y el respaldo de Fotos era Seedream Lite, que tiene el mismo checker. Ahora el
respaldo es **Qwen Image 3 edit** (`alibaba/qwen-image-3/edit`): el más nuevo de pesos
abiertos en fal, sin checker propio (el de fal se apaga por API), identidad fuerte, hasta
3 referencias, US$0,075 la imagen. Vale para Fotos (cuando el checker de Seedream rechaza,
después del prompt saneado) y para Reels, donde además está como opción propia, **Sólo
Qwen Image 3**. Con 3 referencias, a Qwen le van la cara, la primera escena del reel (la
continuidad del lugar) y una foto de la prenda; por eso las imágenes van en ese orden
también para Seedream. FLUX.2 [pro] y Nano Banana quedan afuera: los dos moderan del lado
de su dueño y no se apagan.

**"Mandé a hacer una escena y fal está haciendo dos" (reels v2.13.2 / fotos v2.65.1).**
En el panel de fal se veían dos pedidos a Qwen del mismo tramo, con un minuto de
diferencia, y los dos terminaron bien (200, US$0,046, 161 y 190 s; la salida no se guarda
en fal porque viaja en línea en la respuesta). Dos cosas:
- La escena se generaba DENTRO del pedido del navegador. Con Qwen tardando 3 minutos, la
  conexión del celular se cortaba antes y el pedido se volvía a mandar: otra escena paga.
  Ahora la escena corre como **trabajo en segundo plano**, igual que el video: el botón
  vuelve enseguida, la pantalla muestra el paso y el reloj, si refrescás la sigue, y si el
  mismo pedido llega dos veces se devuelve el mismo trabajo en vez de arrancar otro.
- La app esperaba 150 s por pedido a fal: con 160-190 s el pedido seguía corriendo allá
  (pago) y acá daba "no respondió a tiempo". Ahora espera hasta 300 s por intento.

A Qwen se le apaga además `enable_prompt_expansion` (su LLM reescribía el prompt y la cara
y la prenda exacta llegaban cambiadas). El `image_size` ancho/alto lo acepta (1152x2048 en
el panel).

**"Qwen tarda una animalada" (reels v2.13.3 / fotos v2.65.2).** Qwen Image 3 tardó 160 y
190 s por escena en el panel de fal; es lento de por sí. Dos cosas para que duela menos:
- La escena se pide en **1K (1072x1920)**, que es lo que necesita el reel. A 2K (1152x2048)
  se pagaba y esperaba un 60% más de píxeles que después se tiraban. (Es el mismo cambio en
  Fotos: elegir "1K" ahora pide de verdad ~2 MP a fal en vez de 3,4 MP siempre.)
- Opción nueva **Sólo Qwen Image Edit 2511**: el Qwen anterior, de pesos abiertos y sin
  checker, bastante más rápido. Qwen Image 3 queda como "el más fiel, tarda 2 a 3 min". El
  reloj del trabajo estima según el motor.

**"No respetó la prenda, la calidad de imagen muy mala" (reels v2.13.4).** La escena de
Qwen salió con un conjunto gris genérico (la foto del producto era la hoja con el acanalado
negro, blanco y rojo) y blanda. Dos causas en el prompt en inglés:
- El look "celular" pedía a propósito "un poco sobreexpuesto, sin nitidez, con neblina"
  para parecer video de celular. Gemini lo dosifica; Seedream y Qwen lo toman al pie de la
  letra. Ahora los looks piden la LUZ de cada uno con la foto siempre nítida y bien
  expuesta; el aire de celular lo pone después el video.
- La prenda iba nombrada, no exigida. Ahora va con la misma exigencia que en Fotos
  (GARMENT FIDELITY: diseño, corte, color, textura, breteles, aro y terminaciones exactos,
  más el título y la descripción del producto), y si la foto es una hoja de catálogo con
  varios colores, se lleva puesto SOLO el que dice "Cómo está vestida" (ej: "el conjunto
  negro"). Con Qwen (3 referencias) y sin escena previa van la cara y DOS fotos de la
  prenda; con escena previa, cara, escena y una foto.

**"fal no respeta la primera escena" (reels v2.13.5).** En el tramo 3 cambiaban el peinado,
la luz y el fondo respecto del tramo 1. Seedream y Qwen son EDITORES: lo que más respetan es
la primera imagen que reciben, y la escena 1 iba como "imagen 2, mantené el lugar". Ahora,
con "Seguir la primera escena" tildado, la escena 1 va PRIMERA como la imagen a editar y el
pedido es otro: "esta es la primera escena del reel; hacé el SIGUIENTE PLANO del mismo
video: mismo lugar, muebles, luz, ropa, peinado y maquillaje; cambia sólo el encuadre, la
pose y el gesto". La cara va como imagen 2 (el recorte del retrato) para que no se
desvíe, y después la prenda.

**"Con Seedream la modelo se ve menos realista y menos ella" (reels v2.13.6).** A fal le
llegaba una sola imagen de identidad, el recorte de la cara, y nada que le dijera cómo es
una piel real. Ahora:
- La identidad viaja con DOS imágenes: el recorte de la cara (que Seedream no copia como
  composición) y el retrato entero (más rasgos, el pelo, el cuerpo), más la descripción de
  su cara de la ficha del personaje, traducida. Con Qwen (3 referencias) y sin escena
  previa van cara, retrato y una foto de la prenda; con escena previa, escena, cara y
  prenda.
- El prompt lleva el bloque de REALISMO de Fotos en inglés: piel con poros, pecas y
  lunares, sin retoque ni porcelana, cara levemente asimétrica y no de muñeca, el cuerpo
  tal cual sus referencias, tela con arrugas, anatomía correcta, nada de CGI ni aerógrafo.

**Además, en "Mirá lo que llevo puesto hoy" la prenda del producto la tiene PUESTA ella.**
Antes la escena la ponía aparte, sobre el mostrador, como en los demás reels; en un reel
donde ella cuenta lo que lleva puesto no tenía sentido. Lo que escribas en "Cómo está
vestida" se suma (el pelo, una bata encima, etc.).

## Reels: "Mirá lo que llevo puesto hoy" y la cámara recorriendo la foto (v2.12.0)

### Plantilla nueva: outfit del día

Se suma a las plantillas de guion **"Mirá lo que llevo puesto hoy"**. El guion
arranca literalmente con esa frase (o la misma idea con sus palabras), y después
va **pieza por pieza, de arriba hacia abajo**: una sola pieza por tramo, cómo se
siente puesta y qué le gusta de ella, con datos reales del producto. Un tramo
cuenta con qué la combinó o para qué la usa, y el último dice dónde conseguirla.

Habla **en primera persona y en presente**, como frente al espejo ("me puse",
"llevo", "esto que tengo acá"), y tiene prohibido el tono de catálogo. Si el
producto es de una sola pieza, en vez de ir pieza por pieza recorre sus partes
(el escote, la espalda, el detalle, el largo).

Viene con tono chetita, ambiente casa, 30 segundos, sin micrófono de mano, y con
precio y talles sobre el video.

### Los tramos que salen de una foto ahora recorren la prenda

En los tramos donde no hay video de ella ni video tuyo, el reel usa las fotos del
producto. Antes eso era un **zoom al centro**, para adelante o para atrás: la
foto se acercaba pero nunca mostraba nada nuevo.

Ahora la cámara **viaja de verdad por la prenda**. Hay quince recorridos que van
rotando, así dos trozos seguidos nunca muestran lo mismo:

- **De la prenda de arriba:** del escote a la cintura · entrando al escote · de la
  cintura al escote · del bretel al escote · del hombro al centro del pecho.
- **De la prenda de abajo:** de la cintura a la cadera · entrando al detalle de
  abajo · de la cadera de un lado al otro · del tiro a la pierna · de la cadera
  al ruedo.
- **De toda la prenda:** entrando al detalle del medio · bajando por el costado ·
  de un costado al otro · saliendo del detalle al conjunto · del bretel a la cadera.

**Están ordenados alternando arriba / abajo / todo**, así que si la prenda es de
dos piezas, la de abajo tiene su turno igual que la de arriba — no se lleva todo
el tiempo el top.

Y si la prenda es de **una sola mitad**, no pasea por la que no existe: un corpiño
o una remera usan sólo los de arriba (más los de toda la prenda), y una bombacha
o una calza sólo los de abajo. Eso sale del título y la descripción del producto;
ante la duda, recorre todo.

**Un límite geométrico que había que respetar:** con zoom *z* la ventana ocupa
1/z del cuadro, así que el centro no puede acercarse al borde más de 1/(2z).
Pedir mirar a la altura y=0,72 con zoom 1,55 era **imposible** y ffmpeg lo
recortaba en silencio a 0,677: el recorrido no llegaba adonde decía. Ahora el
zoom **sube solo** lo justo para que el punto pedido sea alcanzable (hasta un
máximo de 2, donde la foto empieza a verse blanda).

Hay un selector nuevo, **"Los tramos que salen de una foto"**, con las dos
opciones: *Recorriendo los detalles* (lo que viene puesto) o *Zoom simple al
centro* (como antes).

**Un detalle de nitidez:** la foto se agranda al doble del tamaño de salida antes
de recorrerla. Con el lienzo justo, un zoom de 1,7 estaba estirando 1080 px a
1836 y la tela salía blanda.

## Reels (pestaña 🎞️ Reels, en `/reels`) — etapa 1

Un reel vertical de Instagram donde el Personaje habla a cámara desde el
local y, entre medio, aparecen tomas de la prenda sola mientras su voz sigue.
Se entra desde Personajes (botón "🎞️ Reel" en la ficha, o el link del
encabezado). Cinco pasos, y no se gasta en video hasta el último:

1. **Producto.** Pegás el link (Tiendanube o Mercado Libre) y "Leer el link"
   trae título, descripción, precio y fotos; ML por su API pública cuando
   responde (con talles y colores), si no por la página. O cargás los datos a
   mano y subís las fotos. Elegís tono, dónde está ella (local, depósito,
   showroom, casa), duración (25/35/45 s) y cómo está vestida.
2. **Guion y voz.** Gemini escribe el guion en 5 o 7 tramos alternados: ella a
   cámara (gancho y cierre con llamado a la acción) y producto (tela, calce,
   colores, talles, precio con datos reales). Lo corregís, sumás o sacás tramos
   y "Generar voces" graba cada tramo con la voz del Personaje: ahí ves cuánto
   dura cada uno.
3. **Escenas.** Por cada tramo de ella, una foto 9:16 con Nano Banana: ella en
   el lugar elegido, la prenda de las fotos reales apoyada al lado en el
   mostrador, con distinto encuadre en cada una. Rehacés la que no te guste o
   subís la tuya.
4. **Reel.** Cada escena va a OmniHuman 1.5 (fal) con su tramo de audio: ella
   habla con labios, cara y manos sincronizados. Los tramos de producto son
   flashes de las fotos de la prenda con zoom lento (ffmpeg, sin costo). Se
   pegan los tramos, se ponen los subtítulos quemados y sale 1080x1920, con
   copia a Drive si está conectado. Si un tramo no te gusta, "Rehacer tramo"
   rehace sólo ese y vuelve a armar.

**Tus videos reales en los tramos de producto (v1.1.0).** En cada tramo de
producto hay "⬆️ Subir mis videos": hasta 3 videos tuyos (primeros planos de
la prenda, costuras, tela, filmados con el celular). Se recortan al vertical
9:16 centrado, a 1080x1920 y 30 fps, sin su audio; al armar el reel se cortan
al largo de la voz de ese tramo (repartido entre los videos si son varios; si
uno es más corto que su parte, se repite) y reemplazan a los flashes de fotos.
Quedan en el disco del servidor: si un deploy los borra, "▶" avisa y los
subís de nuevo.

**Si el server se reinicia a mitad de un reel (v1.2.0).** El trabajo va tramo
por tramo y guarda cada uno apenas sale. Si Railway reinicia (un deploy, un
corte), al volver a abrir el reel o consultar el trabajo, el vigilante lo
retoma donde quedó: los tramos ya hechos se conservan, y si un tramo de ella
estaba en fal se espera ese mismo resultado sin volver a pagarlo (hasta 3
reintentos; después avisa). Las voces, las escenas y las fotos viven en el KV
y sobreviven siempre; los videos (tramos, tus videos propios y el reel final)
viven en el disco del server, que sin un volumen montado en `/data` se borra
en cada deploy: si un tramo ya hecho desaparece, se rehace (y si es de ella,
se vuelve a pagar); el reel final queda además en tu Drive. Con un volumen en
`/data` no se pierde nada. Durante un armado largo el trabajo manda latidos,
así que nadie lo da por muerto mientras trabaja.

**Voz de influencer, mini mic y look de celular (v1.3.0).** Tres cosas que
salieron mal en el primer reel real y se corrigieron:
- *La voz.* Ya no lee "como un audio de WhatsApp": la consigna es una
  influencer argentina joven grabando a cámara, rioplatense marcado (la "y" y
  la "ll" como "sh"), voseo, sin tono de locutora. El **tono** del paso 1
  manda el estilo (canchera = rápida y con onda; cercana; divertida; seria) y
  hay un select de **voz** que arranca en "Leda · joven" (la del personaje
  suele ser más adulta). Si cambiás voz o tono, volvé a generar las voces.
  El guion también habla como influencer (mirá, posta, re, la verdad).
- *El micrófono.* "Micrófono chiquito en la mano" (sí por defecto): en la
  escena ella sostiene cerca de la boca un mini mic inalámbrico negro de
  solapa, y OmniHuman recibe la orden de no soltarlo.
- *El look.* "Look de la imagen de ella": **Celular** (por defecto) pide la
  escena como cuadro de video de celular (luces quemadas, poca nitidez,
  neblina de lente sucio, grano) y además pasa el video de ella por un filtro
  ffmpeg con ese look (bloom, negros levantados, blandura y grano);
  **Celular fuerte** exagera todo; **Limpia** deja la foto prolija sin filtro.
  Las fotos del producto y tus videos propios no se tocan.

**Cada escena con su encuadre, sus detalles y preguntas de aclaración (v1.4.0).**
En el paso 3, cada escena de ella tiene un select de **encuadre** (automático,
que va rotando entre los cuatro, o uno fijo), un campo de **detalles** (lo que
la foto no puede adivinar: qué hace con la prenda, expresión, pelo, qué hay
alrededor) y el botón **❓ Preguntame**: Gemini mira el texto del tramo, el
producto, el lugar y lo ya decidido, y hace 3 o 4 preguntas cortas con
opciones (la primera es la que recomienda). Elegís una opción o escribís la
tuya y la respuesta se suma a los detalles; después "Generar escena". Los
detalles y el encuadre quedan guardados aunque corrijas el texto del tramo.

### Etapa 2 (v2.0.0): clips IA del producto, música, precio y talles en pantalla, plantillas

- **Clips IA de la prenda.** En cada tramo de producto (paso 2) elegís "Flashes
  de las fotos · sin costo" o "Video IA de la prenda": la foto real del
  producto, recortada a 9:16, va a un motor image-to-video de fal (los mismos
  de Videos: Seedance Lite 720p, Wan 2.6 Flash, LTX 2.3 Fast, Seedance Pro;
  el motor se elige en el paso 4) con un paneo lento que muestra tela y
  detalles. Sale un clip de 5 o 10 s (si el tramo dura más, se repite) y el
  costo aparece en la tarjeta, en el resumen y en la tabla del paso 4
  (Seedance Lite ≈ US$0,18 por clip de 5 s; Wan ≈ US$0,25). Si subiste tus
  videos, mandan ellos. Si el server se reinicia a mitad de un clip, se
  retoma igual que con OmniHuman.
- **Música de fondo.** Biblioteca de pistas de tu cuenta (paso 4: "Subir una
  pista", mp3/m4a/wav de hasta 20 MB, se convierten a mp3 y quedan en el KV
  para todos los reels; hasta 8). Elegís la pista y el volumen; va en loop y
  con fade al final, siempre debajo de la voz. Además:
  - **Cómo suena** (v2.5.0): *Encima del video* es la música del reel, limpia
    (22% de volumen). *Como si sonara en el local* la filtra como un parlante
    chico del negocio (corta graves bajo 180 Hz y agudos sobre 3,8 kHz, y le
    suma una reverb cortita de ambiente) y arranca en 14%: se oye como la
    música que hay puesta en el lugar donde ella está grabando, no como una
    pista pegada encima.
  - **Arranca en el segundo** (v2.5.0): elegís desde qué parte del tema entra,
    así podés empezar en el estribillo en vez de en la intro. El botón "▶
    escuchar desde ahí" reproduce la pista desde ese punto para buscarlo.
    La pista se corta y se repite en archivos aparte antes de mezclar, porque
    combinar el salto con la repetición en un solo paso de ffmpeg deja el
    salto sólo en la primera vuelta.
  - **De dónde sacar una canción**: hay un desplegable en el paso 4 que lo
    explica. Resumen: para Instagram conviene generar el reel sin música y
    ponerla desde Instagram (licenciada, y los temas del momento ayudan al
    alcance); si la querés pegada al video, Pixabay Music y la Biblioteca de
    audio de YouTube dan mp3 gratis; y no conviene bajar un tema conocido de
    YouTube o Spotify, porque Instagram lo reconoce y puede silenciar el reel.
- **Precio, talles y llamado a la acción sobre el video.** El precio y los
  talles del producto (paso 1) aparecen en una caja arriba durante los tramos
  de producto ("$ 24.900", "Talles 85 al 100"; el precio se formatea solo:
  "ARS 24900" → "$ 24.900"), y el llamado a la acción (texto editable,
  "Escribinos por DM" por defecto) en una caja clara durante el último tramo.
  Se apagan por separado en el paso 4. Va todo en el mismo archivo de
  subtítulos (ASS), así que no depende de fuentes extra.
- **Plantillas** (arriba de "Cómo es el reel"): **Necesidad → Solución**,
  Lanzamiento, Oferta/promo, Detalle de producto y Un día con la prenda.
  La de Necesidad → Solución (v2.7.0) es la estructura que más vende y le
  impone al guion un orden fijo: el primer tramo abre con el problema de la
  clienta, como pregunta o queja y sin nombrar el producto; el segundo agranda
  la molestia; recién el tercero presenta el producto como la solución; los
  siguientes dan la prueba (tela, calce, costura, talles) con datos reales; y
  el último cierra con el alivio y el llamado a la acción. Ese orden pisa la
  regla general del gancho. Al elegir una se llenan tono,
  lugar, duración, look, mic, precio/talles y el llamado a la acción (después
  cambiás lo que quieras) y el guion sigue su enfoque (la de Detalle además
  pide clips IA en los tramos de producto).
- **Ropa interior puesta en la escena.** Si en "Cómo está vestida" ponés
  corpiño, conjunto, malla, etc., la escena lleva el mismo marco de catálogo
  de tienda que usa Fotos (el filtro de Gemini leía "selfie de celular en
  corpiño" como sugerente). Si igual bloquea, se reintenta una vez en modo
  catálogo con el look limpio, y si vuelve a bloquear el aviso dice qué
  probar (nombre de catálogo para la prenda, cambiar el modelo en Fotos →
  Ajustes, o subir tu propia escena).

**El lugar también se pregunta, y las escenas se siguen entre sí (v2.1.0).**
- *Cómo es el lugar* (paso 1, debajo de "Dónde está ella"): un campo de texto
  y el botón **❓ Preguntame sobre el lugar**. Gemini pregunta lo que la foto
  no puede adivinar del lugar: dónde va el producto (colgado en un perchero,
  apoyado en el mostrador, en una caja abierta), qué se ve detrás, cómo es el
  mueble, la luz, si hay cartel de la marca. Elegís una opción por pregunta o
  escribís la tuya y se suma al campo; eso va a todas las escenas del reel.
  No pregunta por la ropa ni por la pose: eso se decide en el paso 3.
- *Seguir la primera escena* (paso 3, tildado por defecto): la primera escena
  que generes queda de referencia, y las siguientes la reciben como imagen
  además de los retratos del personaje, con la orden de mantener idénticos el
  lugar, el fondo, la luz, la ropa y el peinado, cambiando sólo el encuadre y
  la pose. Con esto el reel deja de saltar de un local a otro entre tramos.
  Destildalo si querés que cada escena sea libre. Y cuando hay escena de
  referencia, las preguntas del paso 3 dejan de preguntar por el lugar y la
  ropa: sólo por la pose, la expresión y las manos de ese tramo.

**Que se note menos que es IA (v2.2.0).** Tres cosas del primer reel bueno:
- *El registro.* El tono **chetita** (nuevo y por defecto) es una influencer de
  Palermo: el guion se escribe con sus muletillas ("o sea", "tipo", "nada",
  "literal", "obvio"), sus adjetivos ("divino", "amo", "me muero",
  "obsesionada") y algún anglicismo de moda, y la voz lo lee con las vocales
  alargadas y la entonación que sube al final. El tono ahora manda las dos
  cosas: cómo **escribe** el guion y cómo lo **habla**.
- *La voz.* Además del registro, la consigna pide habla real: ritmo
  desparejo, pausas de verdad en las comas, una respiración entre frases,
  alguna sílaba alargada. Y el audio pasa por un **aire de micrófono real**
  (paso 1, se puede apagar): corte de graves, presencia en los 3,4 kHz,
  compresión de lavalier y una reflexión cortita del ambiente. La voz de
  Gemini sale de estudio, y esa limpieza también suena a IA.
- *La cámara.* OmniHuman devuelve el cuadro clavado: el fondo queda congelado
  píxel a píxel y eso es lo que más delata. Con **Cámara en mano** (por
  defecto) el video de ella se agranda un 5% y se recorta con un
  desplazamiento que cambia con el tiempo (dos ondas de períodos distintos por
  eje, así no se repite ni parece un vaivén): unos 10 píxeles de deriva, como
  un teléfono sostenido con la mano. Y el prompt de OmniHuman pide
  micro-movimientos todo el tiempo: inclinaciones de cabeza en las palabras
  fuertes, cejas, parpadeo, el peso cambiando de pierna, la mano libre
  gesticulando.

**Voz de piba de 19 o 20 que habla de corrido (v2.3.0).** La usuaria mandó
un reel de otra marca como referencia y se midieron las dos voces:

| | la referencia | la nuestra (antes) |
|---|---|---|
| tono de voz (F0 mediana) | 242 Hz | 190 Hz |
| huecos de 150 ms o más | 2 en 20 s | 19 en 20 s |
| el hueco más largo | 0,30 s | 0,65 s |

O sea: la voz de Gemini es de mujer adulta y para una frase por segundo. Con
eso se agregaron dos cosas.
- *Ritmo por tono.* Cada tono trae ahora su propio ritmo para la voz. El de
  **chetita** dice: rápido y de corrido, encadenando una frase con la otra sin
  pausa, arrancando la que sigue antes de que se apague la anterior, casi sin
  respirar. (Antes la consigna pedía lo contrario: una respiración entre
  frases. Servía para "cercana" y arruinaba "chetita".)
- *Energía de la voz* (paso 1): **Tal cual sale**, **De corrido** (la que
  viene puesta), **Un toque más joven** (+5% de tono) y **Bastante más joven**
  (+10%). Todas menos la primera le recortan los silencios largos con
  `silenceremove` (el hueco más largo baja de 0,65 a 0,25 s, igual que la
  referencia) y la aceleran un poco. Las de "+ tono" usan `rubberband` con
  `formant=preserved`: sin eso el tono sube pero el timbre se encoge y queda
  el efecto de cinta acelerada (fue exactamente lo que pasó en la v2.3.0, que
  subía 16% sin preservar formantes). El tratamiento va ANTES de OmniHuman,
  así los labios sincronizan con lo que se oye. Y como habla más rápido, el
  guion escribe más palabras por segundo (2,3 / 2,5 / 2,55 / 2,7) y el reel
  sale un poco más barato, porque OmniHuman cobra por segundo.
- *Probar la voz* (botón ▶ al lado del selector de voz): graba una frase de
  muestra con la voz, el tono y la energía elegidos, para escuchar antes de
  grabar el guion entero. Cuesta lo que un mensaje de voz.
- *El micrófono, corregido.* La primera versión del "aire de micrófono" sonaba
  a radio AM, y estaba medido por qué: sacaba cuerpo en 260 Hz, metía 2,5 dB
  en 3,4 kHz y sumaba un eco de 24 ms que peina el espectro y deja timbre
  metálico. Quedó: cuerpo en 1,3 kHz, una pizca en 3 kHz, menos filo en
  7,5 kHz (ahí teníamos 4 dB de más contra la referencia) y compresión suave,
  sin eco.

**Si el paso 4 no aparece (v2.4.1).** Antes el paso "Generar el reel" se
escondía solo cuando faltaba algo, sin decir qué, y no había forma de
destrabarlo. Ahora al final del paso 3 aparece un cartel que dice exactamente
qué falta y de qué tramo: la voz del tramo N, la escena del tramo N, o acortar
un tramo de ella que pasa los 28 segundos. El paso 4 vuelve a aparecer solo en
cuanto se completa, aunque estés parada en otro paso, y si tocás el "4" del
encabezado sin estar listo te avisa qué falta en vez de no hacer nada.

**Manos y gestos en los tramos de ella (v2.5.2).** Dos cosas que aparecieron
en los reels reales:
- *Se le desaparecía lo que tenía en la mano.* En un reel, la percha con el
  corpiño que ella sostenía en la foto se esfumó al segundo de empezar el
  video. OmniHuman anima a partir de una foto y pierde los objetos chicos. Se
  corrigió por los dos lados: el prompt ahora le prohíbe explícitamente que
  algo salga o entre en las manos y, con micrófono puesto, ningún encuadre le
  pide además sostener la prenda en alto (señala la que está en el mostrador).
- *Los gestos no acompañaban lo que decía.* La consigna anterior pedía
  movimiento constante (hombros, peso, mano suelta gesticulando) y eso sale
  descoordinado. Ahora pide lo contrario: que cada movimiento siga a lo que
  dice —asentir en las palabras que remarca, las cejas en esas palabras— y que
  se quede quieta entre frases. Nada de moverse porque sí.

Si igual sale mal, rehacé ese tramo: OmniHuman da un resultado distinto cada
vez y pagás sólo ese tramo.

**Nueve filtros y una tira para elegirlos mirando (v2.6.0).** El filtro dejó
de ser un select a ciegas con tres opciones. Ahora hay nueve y, en el paso 3,
una tira de miniaturas con **tu propia escena** pasada por cada uno: tocás la
que te gusta y queda elegida. No cuesta nada (es ffmpeg sobre la foto que ya
tenés, sin llamar a ningún motor).

Los filtros: Celular (el de antes), **Aro de luz** (cara pareja y brillante,
bordes apagados), Celular fuerte, Cámara frontal (más fría y con contraste),
Luz de tarde (dorada), Con flash (contraste duro y bordes oscuros), Con grano
(desaturada, tipo cámara vieja), Nítida de celular (color de celular sin
ablandar) y Limpia (sin filtro).

Cada filtro además le pide a la escena la luz que le corresponde, no sólo
colorea el video después: el aro de luz, por ejemplo, pide luz frontal pareja
y el reflejo circular del aro en los ojos, que es lo que lo hace creíble.

**Reescribir el guion ya no te cuesta las escenas (v2.7.1).** Volver a tocar
"Escribir el guion" reemplazaba los tramos enteros, y con eso se perdía la
marca de "esta escena ya está hecha": había que generarlas (y pagarlas) de
nuevo, y como el paso 3 necesita una escena para mostrar la tira de filtros,
tampoco aparecían los filtros. Las fotos nunca se borraron, estaban guardadas
en el KV bajo el índice de cada tramo; lo que se perdía era la marca. Ahora,
al reescribir, cada tramo de ella que ya tenía su foto la recupera con sus
detalles y su encuadre. Además cada escena tiene un "⬇️ Bajar" para guardarte
la foto, y cuando todavía no hay ninguna, el paso 3 avisa que ahí van a
aparecer los filtros en vez de no mostrar nada.

**La boca contra la voz (v2.8.0).** Medido sobre los reels reales: el armado
sumaba un desfase que CRECÍA tramo a tramo. OmniHuman devuelve el video unas
décimas más corto que el audio que recibió, y al pegar los archivos tal cual
esa diferencia se acumulaba (medido con destellos y pitidos sincronizados:
-7 ms en el primer tramo, -27 en el segundo, -37 en el tercero). Ahora, antes
de pegar, a cada tramo se le clona el último cuadro si falta y se le agrega
silencio al audio si falta, y los dos se cortan en el mismo instante; recién
ahí se concatenan por filtro (que además empareja tamaño, píxeles y formato
de audio de todos los tramos). Medido de nuevo: el desfase queda fijo y no
crece.

Lo que queda del desfase es de OmniHuman, no del armado. Comparando el
movimiento de la boca contra la energía de la voz: en un video de una persona
real la correlación en el instante cero es positiva (+0,14) y en los reels
generados es negativa, o sea que la boca se mueve un poco cuando no hay voz.
Tres cosas ayudan, en orden: poner **Energía de la voz** en "Tal cual sale"
(acelerar la voz y cortarle los silencios le complica seguir los labios),
pasar la calidad a **1080p**, y sacar el micrófono si le queda cerca de la
boca. El prompt de la escena ahora pide además que el micrófono NO le tape la
boca ni el mentón, justamente por esto.

**El motor de los tramos de ella se puede cambiar (v2.9.0).** En el paso 4 hay
un selector "Motor de los tramos de ella". Cada motor trae en la tabla su
nombre, su precio por segundo, el tope de voz por tramo, su ruta en fal y qué
campos opcionales acepta; el resto del programa no sabe cuál está puesto, así
que el costo que se muestra, el tope que se valida y el aviso de "acortá el
tramo" salen siempre del motor elegido. Sumar un motor nuevo es agregar una
fila. Como el motor se guarda por reel, se pueden comparar dos en el mismo
tramo con "Rehacer tramo" y quedarse con el que mejor sincronice los labios.

**MiniMax H3 Max Lip Sync como segundo motor (v2.10.0).** Está hecho sólo
para sincronizar labios y transcribe la voz para guiarse, que es justo lo que
le falta a OmniHuman. Se elige en el paso 4 y queda guardado en el reel, así
que se puede rehacer el MISMO tramo con los dos y comparar. Lo que hay que
saber antes de usarlo:

| | OmniHuman 1.5 | MiniMax H3 Max Lip Sync |
|---|---|---|
| voz por tramo | hasta 28 s | entre 5 y 14 s |
| precio por segundo | US$0,16 | US$0,26 (estimado, confirmalo en fal) |
| movimiento del cuerpo | bueno | menos |
| sincronía de labios | su punto flojo | su especialidad |

Los tres detalles que resuelve el programa solo: si el tramo dura menos de
5 s le agrega silencio para llegar al mínimo que MiniMax pide (y después el
tramo se corta igual al largo real de la voz), le manda la resolución con la
grafía que ese motor usa (768P y 1080P en vez de 720p y 1080p) y no le manda
prompt, porque no lo acepta. El tope de 14 s se valida antes de gastar: si un
tramo se pasa, el paso 3 avisa cuál hay que acortar.

Costo: la voz y las escenas centavos; OmniHuman US$0,16 por segundo de ella
hablando (unos US$3 para 18 s). El trabajo corre en segundo plano con reloj y
figura también en "En curso" de Personajes; cada tramo de ella tiene tope de
28 s de audio (OmniHuman en 1080p admite 30). Variables: `REELS_PREFIX`
(default `/reels`) y `REELS_OMNI_MODEL`.

## Actualizaciones (igual que ML×TN)
- Cambiás archivos → los subís al repo → Railway redeploya solo → hard refresh.

## Importante
- Esta versión **no tiene login**: cualquiera con el link entra. Ideal para
  probar con tus papás. Antes de promocionar a desconocidos hay que sumar
  login + datos por usuario + medición de consumo + cobro (Mercado Pago).
- Mantené las API keys SOLO en las Variables de Railway, nunca dentro de los
  archivos del repo.

## Reels hablando a cámara: la prenda PUESTA (por defecto)

- Antes la prenda del producto sólo iba puesta con la plantilla "Mirá lo que llevo puesto hoy";
  en todos los demás reels el director la dejaba sobre el mostrador. Ahora **va puesta por
  defecto** (opción "👙 La prenda del producto": *La tiene PUESTA ella* / *Al lado, sobre el mostrador*).
- Con la prenda puesta lo saben todos: el guion (habla como quien la tiene encima), las
  preguntas del director (no pregunta qué ropa lleva; pregunta cómo la muestra), los cuatro
  encuadres (plano medio, mano tocando la tela, plano americano entero, 3/4 mostrando el
  costado; nada de mostrador), el probador y la imagen (Gemini y Seedream), con el marco de catálogo.
- Look nuevo **"Cine"** para la imagen de ella: luz de comercial, lente de cine, bokeh, grano fino.
- Motor por defecto: **Kling 3.0 Pro por Higgsfield** en Storyboard y en Cine cuando está la
  clave de Higgsfield (sin clave, Kling O3 por fal). El Storyboard nuevo arranca con cámara "Cine".

## Nano Banana 2.1

- El modelo de imagen por defecto pasa a **Nano Banana 2.1** (`gemini-nano-banana-2.1`), la
  actualización de Nano Banana 2: mejor calidad, consistencia y 1K/2K/4K. Quien tenía Nano Banana 2
  pasa solo, una vez; si después elegís Nano Banana 2 en Ajustes técnicos, se respeta.
- Respaldo: si Google no acepta el 2.1 (404 / "not supported"), la imagen sale con Nano Banana 2.
- El precio por imagen sigue siendo editable en Ajustes (poné el que te muestre la facturación de Google).

## Set de varias modelos (lencería): primero las individuales

- Antes: la foto GRUPAL iba primero y cada individual se anclaba a su recorte. En la grupal la
  prenda sale chiquita y los detalles se simplifican (2 tiras en vez de 3, costuras perdidas), y
  ese error se copiaba a todo el set. La espalda además recibía ese recorte de frente.
- Ahora: primero las INDIVIDUALES (cada modelo sola, con las fotos reales del producto, ficha e
  inspector); después la GRUPAL, que recibe las individuales ya hechas como referencia de cara,
  cuerpo y prenda. Las tomas extra de una modelo se anclan a SU individual; las de espalda van
  sin referencia de frente. Si la grupal falla al final, las individuales ya quedaron.
- "Perfil" elegido a mano es un perfil real (de costado, 90°), no un 3/4.

## Set de colores: las fotos principales mandan, la de cada pieza es sólo el color

- Antes, si subías la foto de cada pieza, el set TIRABA las fotos principales (frente, espalda,
  perfil) y usaba sólo esa: se perdían las tiras, las costuras y la espalda.
- Ahora (opción "La foto de cada pieza es… 🎨 Solo el color", por defecto): las fotos
  principales son el diseño de TODAS las piezas y la de cada pieza entra rotulada "SOLO COLOR".
  "🧩 Otra prenda distinta" mantiene lo de antes (estampas distintas).
- El set ahora guarda y manda las ETIQUETAS de las fotos (frente/espalda/perfil): antes se
  perdían y la toma de espalda no sabía cuál foto era la espalda.

## Seedream: el color manda y sin espejos

- El pedido a Seedream decía "copiá EXACTO el color de la foto" y al final "Garment color: verde"
  (en castellano): ganaba la foto (rosa). Ahora, con color elegido, el pedido dice que el color de
  la tela es ESE (traducido al inglés: verde → green, verde agua → mint green, lila → lilac…) y
  que de las fotos se copia el diseño, no el color. Tiras, argollas y terminaciones conservan el suyo.
- Sin espejos ni reflejos en la escena, salvo que los pidas (eran la causa de los brazos fantasma).

## Seedream con Personajes: cara de frente + perfil HD

- Antes a Seedream le llegaba UNA sola foto de la cara (la Cara HD de frente): en tomas de
  costado o 3/4 inventaba los rasgos que no veía. Ahora, si el personaje tiene el PERFIL HD
  aprobado, viaja también (imagen 2), junto con la descripción de su cara en inglés y la
  aclaración de que cualquier cara de las fotos del producto NO es ella.

## Peinado en Fotos y en cada toma del set

- Peinado general (Fotos → apariencia): 20 opciones (lacio, ondas playeras, brushing, flequillo
  cortina, semirecogido, recogido despeinado, cola alta/baja, rodete bajo/alto, dos trenzas, mojado
  hacia atrás, con pañuelo…) + campo para escribirlo.
- En el set, cada modelo tiene "Peinado de esta toma" (+ texto). Vacío = el de arriba.
- Con peinado elegido, la foto del avatar/personaje aporta sólo cara y COLOR de pelo: el peinado
  no se copia de la referencia (Gemini y Seedream; en Seedream va como HAIRSTYLE en inglés).

## Seedream: una foto por toma, la espalda siempre, y el recorte por importancia

- Dos fotos por toma con el inspector apagado: era el reintento de "Claude revisa" (si la foto
  no cumplía el pedido escrito, pedía otra a fal). Ahora sólo reintenta con el inspector y su
  reintento prendidos.
- Con más de 5 fotos del producto, a Seedream iban las 5 primeras y la de ESPALDA (siempre
  última) se caía. Ahora entran siempre la primera de frente, la de color y —en la toma de
  espalda— las de espalda.
- Tope del pedido (4.500): los bloques opcionales tienen prioridad y se corta primero lo menos
  importante (marcas ajenas, sombras, coherencia, física, estilo…); la anatomía y el cuerpo son
  lo último. Tus aclaraciones van pegadas a la toma (antes iban al final y se cortaban). Las
  vistas de las fotos y la espalda se escriben más corto, sin perder reglas. Lo que agregan las
  caras también cuenta para el tope. El diagnóstico dice qué bloques se cortaron.

## Toma de espalda: encuadre fijo y Claude con el pedido completo

- La rotación de planos le daba a la toma de espalda "plano general, cámara lejos con
  teleobjetivo, en el punto más lejano del lugar": la espalda de la prenda quedaba chiquita y
  el motor la inventaba. Ahora la toma de espalda (Gemini y Seedream) va siempre en plano
  americano, cámara a la altura del pecho ~2 m detrás, sin rincón lejano y sin espejos.
- Claude (cuando reescribe el pedido de Seedream) recibe el pedido COMPLETO, sin recortar, y
  tiene reglas para conservar: color, peinado, aclaraciones, anatomía y la espalda; nunca
  agrega espejos ni muebles que no pediste. Si su versión pasa del tope, va la del programa.
- Tope 4.600; las líneas de la cara son más cortas; en la toma de espalda no se repite el
  bloque "frente y espalda distintos".

## Seedream, toma de espalda: la foto de espalda va primera

- Seedream le hace más caso a las primeras imágenes y la de espalda iba última (detrás del
  frente y de la parte de arriba): copiaba el frente. En la toma de espalda ahora van: la(s)
  foto(s) de espalda PRIMERO (rotuladas "BACK view", "referencia principal de esta toma"),
  una sola de frente (tela y color) y la de color. Las demás de frente quedan afuera.

## Poses donde se ve la espalda (acostada boca abajo, de perfil, de costado)

- Sólo "de espalda" se trataba como toma de espalda. Con "acostada boca abajo" o "de perfil"
  iban sólo las fotos de frente y Seedream inventaba la espalda copiando el frente (encaje en la
  cola donde la prenda real tiene sólo tiras). Ahora esas poses llevan también la foto de espalda
  y la regla "lo que se ve de la espalda sigue la foto de espalda".
- Tope de 6 fotos del producto: antes se cortaban las últimas (la de espalda); ahora se van
  primero las de frente repetidas y quedan siempre la primera, las de espalda y la de color.

## Copiar pose de una foto (Fotos → Mis poses)

- "📷 Copiar pose de una foto": subís una foto de referencia, el inspector (Claude; si no está,
  Gemini) describe SOLO la pose (orientación del cuerpo, peso y piernas, cada brazo y mano, cabeza
  y mirada, expresión, altura de cámara y plano) en una oración, y la deja en el cuadro de Mis poses
  para revisarla y guardarla con ➕ Agregar. La foto NO va al generador: así no copia a la persona,
  la ropa ni el fondo. Después se usa como cualquier pose escrita (también en el set).
- (actualizado) "📷 Copiar toma de una foto" copia la TOMA ENTERA, no sólo la pose: cámara (altura,
  ángulo, lado, distancia en metros, lente), encuadre (qué entra, dónde corta, dónde queda ella en
  el cuadro), cuerpo, cada brazo y mano, cabeza, mirada, boca y expresión, y el tipo de apoyo.
  Hasta 750 caracteres (Mis poses ahora guarda hasta 800). Como es una toma escrita, su cámara y su
  encuadre mandan sobre los automáticos.
- (actualizado) Al copiar una toma también se hace un MANIQUÍ GUÍA (Nano Banana, 1K, una sola vez
  por pose, ~US$0,07): un maniquí gris sin cara en la misma pose, cámara, distancia y encuadre. Se
  guarda con la pose (🧍 en Mis poses). Cada toma que use esa pose: sale en el FORMATO de la foto
  de referencia (cuadrada → 1:1) y el maniquí va como guía de pose y cámara (en Seedream justo
  después de las caras; en Gemini rotulado al final). No cambia el precio de cada foto.
- (actualizado) La FOTO de referencia queda guardada con la pose y se elige tocando su imagen:
  · ✍️ Mis poses muestra la foto de cada pose copiada (tildala para el set de una modelo).
  · Set de colores: en cada modelo, "📷 Pose de mis fotos" (poses de UNA persona): esa modelo copia
    esa toma (su texto + su maniquí guía + su formato).
  · Foto grupal: "📷 Pose de la foto grupal" (poses copiadas de fotos con 2 o más personas). El
    maniquí guía se hace con un maniquí por persona; en la grupal, de izquierda a derecha son la
    modelo A, B, C. Gemini y Seedream reciben la guía; sale en el formato de la referencia.
- (actualizado) Si Google bloquea el maniquí guía (pasa con fotos de personas reales o ropa
  transparente: PROHIBITED_CONTENT), se pide a Seedream con la misma foto; si también falla, se
  dibuja sólo desde la descripción de la toma. El aviso dice cuál se usó.

## Guardar la tarjeta de cada modelo del set

- "💾 Guardar tarjeta de esta modelo" (antes "Guardar ficha del avatar", que guardaba sólo el
  cuerpo) ahora guarda también la pose de la lista, el peinado (y el escrito), la pose de tus fotos
  y las indicaciones. Se carga sola cuando volvés a elegir esa modelo en una tarjeta. El color no se
  guarda (cambia en cada set).

## Seedream rechaza una imagen de referencia → la toma sale con Nano Banana

- Error "image_urls 0 … content_policy_violation": fal rechazó una de NUESTRAS referencias (una
  cara realista o un retrato en lencería), no la foto generada. Reintentar con la misma imagen no
  sirve, y en la grupal frenaba el set. Ahora esa toma se hace con Nano Banana (con todas sus
  referencias y rótulos) y la nota de la imagen lo dice.

## fal: el verificador de contenido no se vuelve a prender en los reintentos

- Ante un error genérico de fal ("Error validating the input") el reintento sacaba a ciegas
  "enable_safety_checker": false. Sacarlo no lo apaga: lo PRENDE (es lo que fal hace por defecto), y
  en el reintento el checker rechazaba nuestras propias fotos de referencia ("image_urls 0 … content
  checker"). Ahora ese campo sólo se saca si fal dice que no existe para ese modelo. Vale para Fotos
  (Seedream) y para los videos de Filmado, Reels, Storyboard, Cine y Personajes (`_fal_enviar`).

## Copiar toma CALCANDO la foto (gratis)

- "📷 Copiar toma de una foto" abre primero el CALCO: MediaPipe (en el navegador, gratis y sin
  filtros) encuentra a cada persona y su máscara exacta; dentro de la máscara, la misma foto pasa a
  gris "yeso" suavizado (se van rasgos, maquillaje, tatuajes y texturas; quedan luces, sombras,
  volumen, manos y dedos), la cara se difumina más, el contorno queda marcado y el fondo gris liso.
  Es la pose, la cámara y el encuadre EXACTOS de la foto. De izquierda a derecha: modelo A, B, C.
- La ventana tiene dos guías para elegir: **✏️ Calco** y **🧍 Maniquí 3D**. El maniquí 3D es una figura de mujer
  lisa (pecho, cintura, cadera, brazos y piernas que se afinan), con luz y sombras sobre una pared. Se arma con los
  puntos del cuerpo; lo que queda fuera de cuadro no se inventa.
- **🖍️ Dibujo** (por defecto): toda la foto, con las modelos, los muebles y el fondo, pasada a líneas negras finas
  sobre blanco, como un libro para colorear (bordes de Canny). Las caras quedan como un óvalo vacío; las busca el
  detector de caras de MediaPipe recorriendo la foto por partes, y sólo cuentan las de puntaje ≥0,8 que caen sobre una
  persona. Es la guía que mejor anda en fotos grupales encimadas, y anda aunque no encuentre cuerpos.
- Cada persona va de un color, igual en el calco y en el maniquí: de izquierda a derecha, A rosa, B celeste,
  C verde, D amarilla. Los rótulos de la guía le dicen a la IA qué color es cada modelo y que no copie esos colores.
- "✅ Usar esta guía (gratis)" guarda la que esté elegida (Claude escribe igual el texto de la toma).
- Si el detector junta a varias personas encimadas en esqueletos encogidos, la ventana avisa con ⚠️ y recomienda
  ✨ Maniquí con IA para esa foto.
  "✨ Maniquí con IA" hace el maniquí con Nano Banana (o Seedream si Google bloquea), como antes.
- Si la referencia tiene un vestido largo, el calco muestra ese volumen: el rótulo le dice a la IA
  que no es la prenda. Si el detector no carga o no encuentra a nadie, se usa la IA.
- Archivo: `pose3d_luma.py` (módulo JS servido en /pose3d.js).

## Fotos: función cámara (lente, cámara y movimiento)

Al lado del ángulo de cámara hay tres selectores. Vacío = como siempre. Lo elegido entra al prompt de
Nano Banana (en castellano) y al de Seedream (en inglés, entre los bloques esenciales), en fotos
sueltas, en el set y en la foto grupal.

- **📷 Lente / enfoque:** gran angular 24 mm, 35 mm documental, 50 mm normal, 85 mm retrato con fondo
  bien desenfocado, bokeh circular, teleobjetivo 200 mm, todo nítido f/8, algo desenfocado adelante,
  macro 100 mm, ojo de pez.
- **📸 Cámara:** Hasselblad X2D 100C, Phase One IQ4 150MP, Fujifilm GFX100 II, Leica M11, Sony A1 II,
  Canon EOS R5 II, Nikon Z9, Contax T2 con flash, película Kodak Portra 400, Polaroid, iPhone 16 Pro.
- **🏃 Movimiento:** congelado, barrido/paneo con fondo corrido, estela 1/15 s, flash con arrastre,
  caminando, saltando, girando, corriendo.

**✨ Automático** (viene elegido por defecto en los tres): `_auto_camara` elige para CADA toma según la
prenda (temporada), el lugar, la luz, el estilo y la pose. Por ejemplo: pose que camina, corre, salta o gira →
ese movimiento + Sony A1; calle o vereda → 35 mm documental; luces de noche o de navidad → bokeh circular;
detalle de tela → macro + Phase One; primer plano de cara → 85 mm; lencería → 85 mm + Hasselblad; playa →
Canon R5; vintage → película Portra; fiesta → Contax T2 con flash. Si la pose no se mueve, no agrega movimiento.

Para sumar opciones: `LENTES_FOTO`, `CAMARAS_FOTO` y `MOVIMIENTOS_FOTO` en `imagenes_ia.py`.

## Escena lista: short tiro alto sin bolsillos · pared de hormigón al sol

Biker short sin costuras y sin bolsillos, de tiro muy alto, con paneles laterales de panal. Fondo: una pared alta
de hormigón crudo, gastada y medio marcada, con piso de cemento y una columna. Luz: sol directo de la tarde en
diagonal, con recortes de luz, sombras geométricas y reflejos cálidos en el cemento. Va con buzo crop oversize;
el shaker, el bolso y el café aparecen en algunas poses. Doce colores (verde petróleo, verde claro, verde oscuro,
fucsia, bordó, gris, chocolate, rojo, azul, violeta, lila y celeste), cada uno con su buzo y sus accesorios, y diez
poses; vienen tildadas cuatro: de espaldas estirando los brazos, apoyada en la columna, de perfil con la mano en
la faja y de frente con el shaker.

**Outfit por modelo (Set de colores):** cada tarjeta tiene "Lleva además (outfit)": lo que esa modelo tiene puesto
además de la prenda del producto (buzo, zapatillas…). Va como sus Piezas en su toma individual y, en la foto grupal,
como "QUÉ MÁS LLEVA CADA UNA" (Nano Banana y Seedream), con la orden de no inventar un top ni un conjunto al tono.
Antes la grupal sólo decía "la misma prenda, cada una en su color" y la IA ponía tops deportivos haciendo juego.

**Como set de 3:** al elegir la escena aparece el panel "🎨 Esta escena como set de 3", con un color por modelo
(por defecto verde petróleo, fucsia y lila). "Armar set de 3" pasa a Set de colores con 3 tarjetas y carga en cada
una su color, su pose (espalda, perfil o frente) y, en las indicaciones, su outfit, sus accesorios y su gesto.
También carga las indicaciones de la foto grupal. La marca `no_lenceria` hace que ese set NO use el bloque de
catálogo de lencería: es ropa deportiva. Cualquier escena puede tener su set con una clave `"set"` en
`ESCENAS_LISTAS`.

## Escena lista: malla short de hombre · costa italiana y velero (película)

Malla short de baño de hombre con bolsillo a cada costado y uno atrás, cintura elástica con cordón blanco y
ojalillos. Lugar: costa rocosa tipo Amalfi o Capri, con mar turquesa transparente, acantilados con casitas pastel
y un velero de madera. Luz de media tarde y look de película de los 60; la cámara viene fija en Kodak Portra.
Diez poses: cuatro vienen tildadas (en la roca, saliendo del agua, sentado al borde mostrando el bolsillo lateral
y de espaldas mostrando el bolsillo de atrás) y el resto son en el velero, tirándose al mar y detalles.

**Ajustes de la escena:**
- Las tomas salían con el mismo fondo, rígidas y sin sol. Ahora cada pose dice su propio fondo: el mar abierto, el
  pueblo, el velero de cerca o el acantilado.
- Las poses son acciones (caminando, saliendo del agua, tirándose, secándose), no posturas, y la aclaración pide
  "foto sin pose, fotograma de película".
- La luz es sol fuerte y directo con sombras duras y flare.
- Viene fija la combinación 35 mm documental + Kodak Portra, con estilo vintage suave.
- Los textos del lugar se acortaron para que no se recorte el bloque de anatomía y realismo.

**Colores (las 4 estampas del artículo AMO-18649):** palmeras celestes sobre turquesa, palmeras azul francia sobre celeste,
palmeras negras sobre azul y palmeras azules sobre verde. Cada una lleva sus accesorios. La escena es para fotos de a una
(sin set).

El set puede traer su propio `genero`, y cada modelo su `outfit`, `piezas` y `accesorios`. Al cargar cualquier
escena se vuelve a mujer y a cámara ✨ automática, salvo que la escena diga otra cosa.

## Fotos: prompt en JSON para Nano Banana

Opción "🧩 Mandar el prompt en JSON (sólo Nano Banana)", debajo de la función cámara. `_prompt_a_json` arma, con el
mismo pedido de siempre:

- `tarea`: ningún campo es opcional.
- `lo_pedido_por_la_usuaria`: prenda, color, pose, lugar, luz, cámara y óptica, encuadre, qué lleva además y
  accesorios, cada uno en su campo.
- `instrucciones_completas`: el resto del prompt partido en bloques con título.
- `control_final`: revisar campo por campo antes de entregar.

No se saca nada. Los rótulos de las fotos ("IMAGEN 1 — …") siguen igual, el diagnóstico muestra el JSON enviado y
la nota de la foto dice "prompt JSON". Seedream sigue con texto corrido. Con prompt editado a mano no se convierte.


## Poses de mis fotos en el set (arreglos)

- Los selectores muestran TODAS las poses copiadas de foto. En la grupal van primero las de 2 o más personas y en
  las individuales las de una sola; las grupales llevan la marca 👥N. Antes se filtraban por cantidad de personas, y
  esa cuenta, tomada del detector del navegador, fallaba con gente encimada y escondía fotos grupales. Ahora se usa
  la cuenta de Claude, que mira la foto entera.
- En la tarjeta de una modelo, al elegir una pose de mis fotos se apaga el selector frente/perfil/espalda y manda la
  pose elegida, también en "▶ Generar SOLO esta toma", que antes mandaba siempre la del selector.

## Escena lista: malla enteriza con apliques dorados · desierto de Emiratos (lujo)

Artículo SMY-95869: malla enteriza con recortes, escote corazón con nudo, breteles con eslabones dorados, tres
apliques dorados de caracola, espalda abierta con lazo, tela texturada, taza con esponja y cavado alto.

- **Lugar:** médanos gigantes de arena cobriza y dorada, cielo beige, sin vegetación ni construcciones.
- **Luz:** sol lateral a 45° de la última hora de la tarde, con rebote dorado sobre la piel, contraste
  cinematográfico y nada de HDR ni look de IA.
- **Cámara:** Hasselblad X2D fija. Con el lente en ✨ automático usa la XCD 55 mm para cuerpo entero o planos
  generales, la XCD 90 mm para retrato y plano medio, y macro en el detalle de los apliques. Las dos XCD también se
  pueden elegir a mano.
- **Colores:** seis (bordó, blanco, azul francia, marrón avellana, negro y fucsia), cada uno con pareo y accesorios de
  lujo: joyas de oro, sombreros, carteras y anteojos.
- **Poses:** la escena no trae poses, las elige la usuaria.
- **Ajustes de cámara** (campo `ajustes` de la escena, oculto `g-ajustes`): obturación 1/500 s, ISO 100-200,
  balance de blancos 5.500-6.000 K (arena naranja sin piel rojiza), sombras con detalle y profundidad de campo
  moderada. Van dentro del bloque de cámara (en castellano a Nano Banana y traducidos para Seedream). Cualquier
  escena puede traer los suyos.
- **Pareo:** no va en todas las tomas, porque parecería que se vende en conjunto. Va sólo en las tomas cuya pose
  dice "pareo" (por ejemplo "caminando por el médano con pareo"); en las demás sale la malla sola. El pareo es una
  salida larga hasta los tobillos tipo camisa, abierta adelante. Lo maneja el campo `pareo` de cada color (oculto
  `g-pareo`). No hay sombreros: va vincha de raso.


## Pose copiada de foto: la cámara es la de la foto

Cuando la toma usa una pose de mis fotos con guía, la guía manda en el formato, la distancia, el encuadre, la altura
y el ángulo de cámara y la energía del gesto. Se apagan el ángulo, el rincón y el plano de la rotación del set, el
lente y el movimiento automáticos y la regla fija de las tomas de espaldas ("2 m detrás, plano americano"). Antes se
respetaba sólo el formato. La cámara o película elegida y los ajustes de la escena siguen. Los rótulos de la guía
(Nano Banana y Seedream) piden copiar qué tan grande o chica se ve ella, cuánto lugar hay alrededor y los brazos igual
de abiertos y en movimiento.

**Escala medida:** al copiar una toma con el detector del navegador (dibujo, calco o maniquí 3D) se mide cuánto ocupa la
persona en la foto: arriba, abajo, izquierda, derecha y alto, en %. Se guarda con la guía y va en números a los dos
motores ("ella ocupa sólo el 52% del alto, del 7% al 59%; se ve chica y lejos, no te acerques para mostrar la prenda").
Con "lejos" escrito en un texto largo el motor igual se acercaba. Las poses copiadas antes de este cambio no tienen la
medida: hay que volver a copiarlas. En la toma de espaldas, la foto de espalda del producto es referencia sólo del
diseño de la prenda, no de su encuadre ni de su distancia.

**Más vivo que el boceto:** con guía, los dos motores reciben "la guía es sólo un boceto quieto: la foto es el momento
real, más vivo; codos apenas flexionados, muñecas sueltas, peso en una pierna, pelo y tela al viento; nunca copies la
rigidez del boceto". Además, la descripción que escribe Claude al copiar una toma suma el punto 8, MOVIMIENTO Y
SOLTURA: qué se mueve, qué tan sueltos están los brazos y las manos, dónde carga el peso y la energía del instante.

**Nano Banana con pose copiada (`_prompt_con_guia`):** se sacan del pedido las órdenes que se peleaban con la guía:
- la cámara fija del modo verano (réflex con lente 85 mm);
- la toma de espalda "girada 3/4 mirando por encima del hombro";
- la cámara "a la altura de los ojos";
- el "tamaño de plano de esta toma".

Y AL TOPE del pedido va: "esta toma copia una foto: pose, cámara, distancia, encuadre y gesto salen de la guía", más
la escala en números y lo de "más vivo que el boceto". Antes la guía iba al final de un pedido de ~16.700 caracteres.

## Kids con modelo: cámara, lugar y estilo (v2.69.0)

El prompt de chicos (`build_prompt_kids_modelo` y `build_prompt_flux_kids`) no tenía la cámara que rota por toma, el
rincón del lugar, el bloque de cámara/lente/película (Polaroid, Portra…) ni pedido de soltura: todas las tomas salían
desde el mismo lugar y con look de IA. `_kids_toma` suma todo eso, más "las tomas previas sirven sólo para que sea el
mismo chico, esta va desde otro ángulo y otro rincón". En Seedream el ancla del chico ahora es un recorte de la cara de
la toma previa (antes iba la toma entera y se copiaba su composición), y Seedream recibe también el estilo elegido.
Con pose copiada de foto, kids en Nano Banana usa la guía igual que adultos.

## Escena lista: malla short de nene · patio con pileta vintage (Portra)

Escena de kids (nene, 6 a 8 años) en un patio vintage de los 70 con pileta, pérgola de bambú y solárium. Luz de tarde
filtrada, película Portra, estilo vintage suave y obturación 1/500 s.

- **Estampas (5), cada una con su ropa y sus accesorios:**
  - paltas sobre celeste;
  - frutas sobre negro;
  - paltas sobre negro, con bolsillo atrás;
  - limones sobre azul;
  - pepinitos sobre verde.
- **Poses:** son acciones sin lugar (corriendo, saltando, comiendo sandía, de espaldas con la toalla…), así la
  rotación de rincón lleva cada toma a otra parte del patio.

Además, el prompt de kids ahora lleva los accesorios ("sólo estos") y aclara que lo que lleva además no es parte del
producto.

## Copiar toma: perfil fotográfico en JSON (v2.71.0)

Al copiar una foto, el mismo análisis de Claude (una sola vez y sin costo extra) devuelve además un PERFIL FOTOGRÁFICO:
- `framing`: tipo de plano y corte;
- `camera`: altura, ángulo vertical y horizontal, distancia, focal y perspectiva;
- `pose`: dónde carga el peso, movimiento, brazos y mirada;
- `focus`, `lighting` y `background`;
- `people`: una entrada por persona, de izquierda a derecha.

Se le suman los números medidos por el detector (`subject_height_ratio`, `subject_center`, `headroom_ratio`) y queda
guardado con la pose.

Al generar:
1. El perfil elige el ángulo de la lista de cámaras (por ejemplo, altura `ground` o ángulo `very_low` da "Desde el piso",
   y `close_up` da "Muy cerca"). El renglón CÁMARA es lo que más respeta Nano Banana. Si el ángulo se eligió a mano,
   manda ese.
2. El JSON completo va al tope del pedido de Nano Banana y en el de Seedream.

Las poses copiadas antes de esta versión no tienen perfil: hay que volver a copiarlas.

## Copiar fotografía — fases 1 y 2 (v2.72.0)

Perfil fotográfico con el esquema 1.0 de la especificación, en `foto_perfil.py`. Reusa lo que ya había y no duplica
analizadores:

- **Esqueleto (navegador, `pose3d_luma.py`):** `medirSujetos` da UN sujeto por persona, de izquierda a derecha, nunca
  fusionados. Cada uno lleva su caja `[x_min, y_min, x_max, y_max]` normalizada, sus 33 puntos `[x, y, z, visibilidad]`
  de MediaPipe y su confianza. Se calcula además la huella SHA-256 del archivo original (sólo en https; si no, el
  servidor hashea la imagen recibida).
- **Análisis visual (Claude, `_POSE_FOTO_SYS`, la misma llamada que escribe la toma):** plano, cámara (altura, ángulos
  en grados, roll, distancia, focal), pose, foco, luz (temperatura y sombras), fondo, personas y confianza por módulo.
  Lo que no se ve va "unknown" o null.
- **`build_photo_profile`:**
  - `source` (hash, ancho, alto, aspecto);
  - `framing` medido (caja, centro, escala, headroom, bordes);
  - `camera` estimada (`estimated: true`);
  - `subjects[]`, cada uno con orientación de torso y de cabeza calculadas de los puntos (de espaldas la cabeza no se
    mide) e inclinación de hombros;
  - `focus`, `lighting`, `confidence` y `warnings`;
  - `user_overrides` (vacío, para la fase 5).
- **Avisos:**
  - puntos tapados o fuera de cuadro (no se inventan);
  - esqueletos superpuestos: si dos personas se encima, la escala medida baja de confianza y no se manda en números;
  - focal o distancia sin evidencia;
  - el análisis ve más personas que el esqueleto.
- **Caché:** clave `fotoperfil:{image_hash}:{schema}:{versiones de analizadores}`. La misma foto no se vuelve a
  analizar ni a pagar, y la guía de IA de esa foto también se reusa. Cambiar color, modelo o prompt no reanaliza.
  Dos pedidos simultáneos de la misma foto esperan al primero (lock por clave). Para invalidar, se sube la versión del
  analizador en `ANALYZER_VERSIONS`.
- **Endpoints:** `GET /api/foto_perfil/{hash}` devuelve el perfil guardado. El perfil también queda dentro de la guía
  de cada pose.
- **Adaptadores:**
  - `camara_de_perfil` elige el ángulo de la lista de cámaras;
  - `perfil_para_prompt` es la versión sin los 33 puntos (~850 caracteres) que va al pedido de Nano Banana y de
    Seedream.

## Copiar fotografía — fases 3, 4 y 5 (v2.73.0)

- **Mediciones reales de la imagen** (navegador, sin generar nada): nitidez dentro/fuera de la silueta → desenfoque de fondo (none/subtle/strong), balance de luz izq/der y arriba/abajo → dirección de luz, contraste y temperatura (R/B). Si lo medido contradice a la IA, gana lo medido y queda un aviso.
- **Pista de cámara por esqueleto**: proporción piernas/torso sugiere cámara baja o alta (confianza baja, solo pista).
- **Grupos de reproducción** en el JSON del prompt: BLOQUEADO (encuadre, cámara), ADAPTABLE (sujetos, pose), OBJETIVOS VISUALES (enfoque, luz), EDITABLE (modelo, prenda, fondo).
- **Módulos on/off** (framing, camera, pose, focus, lighting) y **correcciones manuales** con trazabilidad (`user_overrides`: valor, estimado anterior, fecha). Las correcciones se conservan si se vuelve a copiar la misma foto.
- **UI**: panel 📐 debajo de la guía (se abre solo al copiar) y botón 📐 en cada pose guardada; vista "📐 Esqueleto" para revisar cajas y puntos; etiquetas medido/estimado y avisos.
- **API**: `GET/POST /api/foto_perfil/{hash}`, `GET /api/foto_perfil_editables`.
- Las poses copiadas antes de esta versión hay que volver a copiarlas para tener mediciones.

## Análisis de prenda más fiel (v2.73.1)

- Campo nuevo `lenceria` en la ficha: tipo de copa, taza armada (moldeada) o blanda — ante la duda, armada —, aro, puente o vértice, banda bajo busto, breteles y herrajes; corte de la bombacha visto de frente, tiro, laterales y cavado. Entra al prompt como "Construcción".
- Reglas: ignorar maniquí, manchas y fondo; no afirmar fibra sin etiqueta; color con hex aproximado y subtono real; terminaciones por borde; "no visible" en vez de inventar.
- Espalda sin foto: siempre "(deducida, sin foto)"; en lencería, cierre simple sin contar ganchos y bombacha de cobertura media (nunca colaless o hilo inventado).

## "La prenda NO tiene" (v2.74.0)

- Los motores le agregan a la prenda lo típico de su categoría: costura en la copa, moño, encaje, aro…
- El análisis devuelve `no_tiene`, una lista de los detalles típicos de ese tipo de prenda que esta prenda NO tiene, y completa el campo **"La prenda NO tiene"** (en Generar y en Producto).
- El campo es editable: si una foto sale con algo inventado, se suma ahí separado por comas, sin tocar código.
- En la generación, `_con_no_tiene` lo agrega a las aclaraciones como "LA PRENDA NO TIENE (no agregar…)", que llegan a todos los motores. También aparece en la ficha.

## Revisión de contradicciones en los pedidos de fotos (v2.75.0)

Se capturó el pedido final real de 43 combinaciones de opciones (Nano Banana y Seedream: adultos, hombre, kids, grupal, producto, JSON, escenas listas, guía de pose) y se corrigió lo que se contradecía:

- **Encuadre**: lo escrito en "Encuadre" (o el plano que nombra la pose: "cuerpo entero", "plano medio"…) pasa a ser el encuadre fijo de la toma (`_zona_de_encuadre` → `encuadre_zona`) y la rotación automática ya no le pone otro plano encima. Nuevos encuadres: americano, general, corto.
- **Plano según la prenda**: con una prenda de abajo sola (short, bombacha, malla short) la rotación no usa plano medio ni corto (`_prenda_de_abajo`, `corta_arriba`).
- **Cámara**: "Muy cerca" y "Bien lejos" fijan su propio plano (sin la nota "no cambia el encuadre"); con un encuadre elegido pasan a ser sólo distancia/ángulo (`es_z`/`en_z`). Dron y bien lejos sin "parte del lugar".
- **Lente automático** según la cámara de la toma (`_cam_lbl`): nada de 85 mm cremoso desde un dron; XCD 55 en espalda/cuerpo entero.
- **Parte del lugar** filtrada: nada de "apoyada" si camina, ni árbol en "sin vegetación"/desierto, ni borde del agua sin agua. Poses sentadas "en lo que el lugar tenga".
- **Bloques fijos**: verano sin cámara/ISO/85 mm fijos ni "agua"; toma de espalda de verano sin plano ni pose propios; Instagram sin "interiores con celular"; estilo de categoría de Seedream sin lugar propio cuando ella escribió uno.
- **Guía de pose**: con cámara elegida a mano, el perfil y la escala ya no traen cámara/encuadre; en Seedream la pose dice "copiá la guía" (antes "ignorá las referencias"); kids en Seedream también lleva la guía.
- **Kids**: encuadre y plano, lugar por defecto según la prenda o la pose (no siempre pileta), poses sin playa obligada, física que permite saltos, cámara a la altura del chico, sin palabras de lencería, masculino para nene, edad por talle suelto, grupal con cámara/luz/encuadre.
- **Seedream**: grupal, grupal kids y producto traducidos y con tope; aclaraciones, piezas y accesorios traducidos; accesorios esenciales.
- **Varios**: pareo en una toma sí y una no cuando no hay pose escrita; "completar con bombacha" sólo si la prenda es sólo de arriba; masculino en los bloques para modelo hombre (`_masc_es`); expresión sin mirada si la pose ya la dice; producto sin "manos de la modelo" ni luz vacía; JSON con cámara/encuadre reales y títulos cortos; grupal sin "85mm f/4 vale más que todo" y con bloques en plural.

## Sets que recorren el lugar: tomas previas sólo como cara (v2.76.0)

- En un set, cada toma de Nano Banana recibía hasta 8 tomas anteriores ENTERAS (con fondo y encuadre) como referencia de la persona, y copiaba ese fondo y ese ángulo: todo el set salía en el mismo rincón y desde la misma cámara.
- Ahora viajan como mucho 2 **recortes de la cara** (con pelo y maquillaje), sin fondo, ubicados por Gemini y guardados en caché (`_recorte_cara_toma`). Las tomas sin cara (espalda, detalle) no se usan como ancla.
- El texto de consistencia pide la misma persona y, explícitamente, otro ángulo y otro rincón del lugar.
- Si no se encuentra ninguna cara, queda el comportamiento anterior. Se puede apagar con el ajuste `anclas_cara = no`.

## Cada toma del set con su cámara (v2.76.1)

- Varios armados de set (individuales de cada modelo, packs de kids, poses escritas) no le ponían a cada toma su posición (`camara_auto`): todas caían en la cámara 0 ("a la altura de los ojos, de frente") y en el mismo rincón.
- `_con_posicion` se la asigna a cada toma con modelo al correr el set (y al reintentar una toma), así el ángulo en "Variado" y la parte del lugar rotan: normal, desde más abajo, en diagonal…
- Gramática del lente con modelo varón ("él nítido", "fotografiado").

## Arreglo de bloqueos del filtro (v2.76.2)

- v2.75.0 había dejado de contar la casilla "completar" como señal de lencería en `_es_ropa_interior`. Esa señal es la que hace rotar sólo entre ángulos, planos y poses que el filtro acepta: sin ella, conjuntos y mallas sin la palabra "encaje/lencería" volvieron a la lista completa (desde el piso, desde abajo, teleobjetivo) y el filtro bloqueaba. Vuelve a contar; la bombacha extra se sigue decidiendo aparte (`_complemento_aplica`). Ahora también se lee la ficha.
- Kids: la cámara que rota sola ya no se trata como elegida a mano y rota sólo entre ángulos neutros (`_CAMS_KIDS`: normal, diagonal, paso al costado, agachado a su altura, de costado, desde más arriba, bien lejos, cerca con el lugar, dron). Planos sólo los que no cierran sobre el torso, nada de recortes sin cara, y sin rincones "a través de plantas".
- Gramática en mayúsculas ("PEGADO", "CHICO").

## Poses copiadas en lencería sin bloqueos (v2.76.3)

- El ángulo que viene de una FOTO COPIADA (no elegido a mano) en lencería, malla o kids pasa al seguro más parecido si es de los que el filtro bloquea: desde abajo / desde el piso → agachado a la altura del pecho; abajo y de costado → en diagonal (`_CAM_SEGURA_DE`).
- Si una toma de lencería o malla con pose escrita o copiada igual se bloquea, se reintenta UNA vez con la versión de catálogo de esa pose (`_pose_suave`: ojos abiertos, boca cerrada, cabeza erguida, piernas hacia un costado, cámara a la altura del pecho), sin guía ni tomas previas. Antes ese caso quedaba bloqueado.

## Cine: Set 3D Pro y el celular como cámara (v2.77.0 · Cine 1.4.0)

Un editor 3D completo dentro del programa (`cine_set3d.py` + `cine_set3d_paginas.py`), en `/cine/set3d?cid=…`. Se abre desde Cine con "🎬 Abrir el set 3D"; el set simple de antes sigue en el link "o el set simple de antes".

- **Agregar:** formas simples (las de siempre + piso, caja, esfera, cilindro, escalón), maniquíes del elenco con poses, **modelos 3D gratis de Poly Haven** (CC0, buscador con miniaturas) y **modelos propios** (.glb/.gltf/.fbx/.obj hasta 80 MB; los que vienen en centímetros se pasan solos a metros). La biblioteca pasa por el servidor (`/cine/api/ph/*`, con caché) para no depender de los permisos del navegador.
- **Luces reales con sombras:** sol, foco, lámpara y ventana, con temperatura de color en Kelvin, intensidad y apertura; alumbran hacia su flecha. **Cielos HDRI** reales de Poly Haven (iluminan la escena) o los colores simples de antes. Exposición general.
- **Cámara:** lente en mm (sensor full frame en 9:16), vista "por la cámara" o "desde afuera" con la cámara a la vista.
- **Edición:** mover / girar / tamaño (W/E/R), lista de la escena, propiedades con números, color, bloquear, duplicar, borrar, deshacer (Ctrl+Z), apoyar en el piso.
- **Línea de tiempo:** "◆ Guardar la cámara en este segundo" y "◆ Clave del objeto" (lo que se mueve con claves sigue animado; editar en otro segundo agrega una clave). Los puntos de Cine se ven numerados. Reproducir y bajar el animatic en video.
- **Guías:** "✓ Usar como guía de los puntos" renderiza cada punto en su segundo (con los objetos animados) y guarda su cámara (cam/mira/lente) como siempre.
- **📱 Celular como cámara:** el editor muestra un QR; el celular abre `/cine-cel/{código}` (sin login, sólo con el código) y por WebSocket manda su orientación (giroscopio) — y en Android con AR también su posición —. Ve en vivo lo que ve la cámara, tiene zoom, joysticks para caminar y subir, "Centrar" y ⏺ para grabar el recorrido, que queda como claves de cámara. El editor sólo se conecta con la sesión de quien pidió el código.
- La escena se guarda en la película (`escena3d`); al abrirla por primera vez se convierte el set de siempre (objetos, personajes, luz y cámaras de los puntos).
- Los modelos subidos se guardan en disco y, si pesan hasta 8 MB, también en Redis (el disco de Railway se borra al actualizar).

## Lumen: el programa 3D de Studio Luma (v2.78.0 · Lumen 1.0.0)

El set 3D de Cine sale de Cine y pasa a ser una herramienta propia: **🧊 Lumen** (pestaña en la barra principal, `/lumen`). Archivos: `lumen.py` + `lumen_paginas.py` (antes `cine_set3d*.py`).

- **Proyectos sueltos** con nombre, formato (9:16, 16:9, 1:1, 4:5) y duración. La cámara, el visor y los renders respetan el formato.
- **Tomas:** "🎞 Marcar toma acá" en cualquier segundo de la línea de tiempo; se renombran, se va a cada una, se bajan o se borran. "📸 Guardar las tomas" renderiza cada una (lado largo 1280 px) con su cámara y la guarda (`/lumen/api/proyectos/{id}/toma/{tid}.jpg`).
- **Mis tomas** (`/lumen/api/tomas`): todas las tomas con imagen de todos los proyectos, para elegirlas como guía desde los otros módulos (`lumen.toma_b64(pid, tid)` en Python).
- **Cine** sigue igual: su botón abre `/lumen/editor?cine=<película>` (y `/cine/set3d` redirige ahí); la escena se guarda en la película y "✓ Usar como guía de los puntos" hace lo de siempre. La pantalla de inicio de Lumen también lista las películas.
- El celular como cámara ahora vive en `/lumen-cel/{código}`.

## Lumen en todo el programa + cámara a escala (v2.79.0 · Lumen 1.1.0)

- **Escala:** en "Por la cámara" el pellizco de la tablet podía alejar la cámara hasta 6 km (el tope de los drones de Cine) y quedaba a cientos de metros, con la persona invisible. En los proyectos el tope ahora es 150 m, el zoom es más suave, el panel avisa "muy lejos" pasados los 40 m y **🎯 Encuadrar a la persona** vuelve a la altura de los ojos con lente 35 mm y lo elegido (o la primera persona) entero en cuadro. Un proyecto que quedó con la cámara perdida se encuadra solo al abrirlo.
- **Selector de tomas** (`/lumen/elegir.js` → `Lumen.elegir()`): la misma ventana en todas las pantallas. Cada toma trae su cámara en palabras (`describir_camara`: altura, distancia, inclinación y lente).
- **Fotos:** "🧊 Traer toma de Lumen" (al lado de copiar de una foto): la toma pasa a ser una pose propia con su guía (`/api/pose_desde_lumen`), igual que copiar de una foto.
- **Storyboard:** "🧊 Lumen" en cada cuadro, como la Pose 3D.
- **Reels:** "🧊 Guía de Lumen" en cada escena (`/reels/api/reel/{id}/escena/{i}/guia`). Va ÚLTIMA y con su número (Gemini y Seedream), y manda sobre el encuadre. Qwen no la lleva (tiene 3 lugares).
- **Filmado:** "🧊 Guía de Lumen" en la foto de arranque de cada toma (`/filmado/api/reel/{id}/toma/{tid}/guia`); la foto final no la usa.
- **Comerciales (Kling):** 🧊 en cada toma: el render viaja como `@ImageN` de pose y cámara (manda sobre "como mi foto N"), dentro de las 3 guías por tanda.

## Lumen: el asistente que arma el mundo (v2.80.0 · Lumen 1.2.0)

En el inicio de Lumen, **✨ Armar un mundo nuevo** pregunta todo antes de abrir el editor (el proyecto vacío sigue en "o un proyecto vacío"):

1. **La idea:** película, reel, comercial, fotos o storyboard (pone el formato y la duración, que se pueden cambiar), nombre e idea en dos líneas.
2. **El lugar y el cielo:** playa, isla, yate, estudio, dormitorio, living, calle, campo o vacío; amanecer, mediodía, atardecer, nublado, noche o estudio.
3. **Protagonistas:** cuántos (0 a 6), quién es cada uno (sus personajes de 👥 Personajes) y su pose; con varios, cómo se ubican (en fila, en ronda o uno detrás del otro).
4. **Objetos:** las formas, con las del lugar ya tildadas, y hasta 8 **modelos 3D reales** de la biblioteca (con foto).
5. **La cámara:** celular, trípode, gimbal, cine, dron, grúa o teleobjetivo; el plano (general, entero, medio, primer plano) y el movimiento (quieta, se acerca, se aleja, gira alrededor, travelling, baja desde el cielo, sube).
6. **Resumen** y "Crear el mundo y abrir".

El editor arma la escena la primera vez (`escenaDeMundo`): el lugar con sus piezas fijas, la gente en el centro, los objetos en abanico detrás y a los costados (lo grande más lejos), las luces según el lugar y la hora, y las claves de la cámara en la línea de tiempo calculadas con el lente y el formato para que el plano elegido entre justo. Los modelos de la biblioteca se traen al abrir. Las respuestas quedan en el proyecto (`mundo`). Los lugares, cámaras y movimientos están en `lumen.MUNDO`.

## Lumen: mover a las personas fácil + filmar con IA desde el recorrido (v2.81.0 · Lumen 1.3.0)

**Que se mueva** (en las propiedades de una persona): desde el segundo donde está la línea de tiempo, con "Dura" y "Distancia":
⬆ camina adelante · ⬇ para atrás · ⬅ ➡ de costado · 📷 viene a la cámara (primero se gira) · ↪ ↩ gira 90° · 🔄 se da vuelta · 🌀 vuelta entera · ⏸ se queda quieta.
Cada acción deja las claves y lleva el cabezal al final, así la siguiente sigue desde ahí (lo que había después se borra y se avisa). Mientras se traslada, el maniquí **camina solo** (piernas, brazos y el rebote del paso; para atrás, al revés); girando en el lugar, no. **Cambia de pose en este segundo** (`poseKeys`): por ejemplo, camina y se sienta. "↺ Borrar todo el movimiento" lo deja quieto.

**🎬 Filmar con IA** (proyectos): se elige el tramo (3 a 15 s), quién es cada maniquí (de izquierda a derecha en cámara: un personaje de 👥 Personajes o "otra persona" descripta), el lugar y la ropa, y el motor. El editor graba el recorrido al tamaño del formato (lado corto 720 px) y en tiempo real; el servidor lo pasa a mp4 (24 cuadros) y lo manda como `@Video1` con 2 fotos por personaje (cara + cuerpo), hasta 4 personas.
- **Seedance 2.0** (720p) y **Seedance rápido**: el mismo pedido de video de referencia que "Movete" (`video_urls` + `image_urls`).
- **Kling O3 video a video**: en prueba (`FAL_KLING_O3_V2V_MODEL`, elementos `@Element`); los campos que fal no acepte se sacan y se reintenta.
- El video queda en el proyecto (`videos`) y en el disco del servidor: **bajarlo cuando sale** (el disco de Railway se borra al actualizar).

## Lumen: armar el mundo desde tu video o una foto (v2.82.0 · Lumen 1.4.0)

En el inicio de Lumen, **📹 Armarlo desde mi video o una foto**: te filmás haciendo el reel (o subís una foto) y Lumen arma la escena copiándolo.

- El navegador saca hasta 16 cuadros del video (≈1 por segundo, hasta 60 s), cada uno con su segundo; el video no se sube entero. Si el navegador no lo puede abrir (un .mov HEVC del iPhone, por ejemplo), se sube y los cuadros se sacan en el servidor con ffmpeg (`/lumen/api/cuadros_video`).
- Claude los mira (`/lumen/api/desde_video`) y devuelve la escena con las piezas de Lumen: el lugar y el cielo, los objetos, cada persona con su recorrido (dónde está, para dónde mira y su pose, segundo a segundo) y la cámara (posición, a dónde mira y lente) en cada cuadro. Se acota todo a lo que el editor sabe armar (`limpiar_plan_video`); las poses que ya giran el cuerpo solas (de espaldas, surf) se compensan.
- El formato sale del video (9:16, 4:5, 1:1 o 16:9) y la duración también. Con una foto, un solo momento.
- En el editor, **📹 Tu video** muestra el cuadro de tu video más cercano al segundo de la línea de tiempo, para comparar y corregir. Después, como siempre: mover, marcar tomas y 🎬 Filmar con IA con tus personajes.

## Lumen: el book de la modelo, la prenda, tu lugar y tu video original al filmar (v2.83.0 · Lumen 1.5.0)

**🎬 Filmar con IA** ahora le manda al motor, además del recorrido:

- **El BOOK de cada modelo, en UNA imagen** (`armar_book`, sin costo): de frente, de perfil 3/4 y de espalda **con la prenda** (del probador de Mis prendas; si no hay, de la hoja del personaje), primer plano, muy cerca (ojos y piel, de la Cara HD) y la foto real de la prenda, cada vista rotulada. Va con el recorte de la cara aparte (cara + book = 2 fotos por persona). **👁 Ver el book** lo muestra antes de pagar (`/lumen/api/book`); **⬆ Usar mi book** manda el que ella ya armó.
- **La prenda** de cada persona, elegida de Mis prendas (con el estado de su probador).
- **📍 Mi lugar**: la foto del lugar real (vista abierta); el boceto 3D sólo marca dónde va cada cosa.
- **📹 Tu video original** (opcional): se recorta al mismo tramo y va como `@Video2` para copiar el gesto real (manos, cadera, cabeza); cámara y posiciones siguen saliendo del recorrido. Si el motor no acepta dos videos, se reintenta sólo con el recorrido y se avisa.
- Al mandar, la pantalla dice qué fue de cada persona (cara + book, book, descripta), si fue el lugar y si fue el video original. Tope de Seedance: 9 fotos (personas primero, después el lugar).

## Prompt en JSON por defecto + rescate en JSON + medición (v2.84.0)

Con el pedido en JSON (una ficha ordenada en campos: lo elegido arriba y las reglas en bloques con título), Nano Banana bloquea menos **por el pedido**. El filtro de la **imagen** ya generada (`IMAGE_SAFETY`) no mira cómo se pidió: ahí siguen los respaldos de siempre.

- **Prendido por defecto** en Fotos ("🧩 Mandar el prompt en JSON"). La elección se recuerda en el navegador (`luma_prompt_json`) y vale también para **Storyboard** (cuadros con Gemini) y **Reels** (escenas con Gemini).
- **Rescate:** si el pedido en texto se bloquea por el pedido (`es_bloqueo_del_pedido`: sin imagen por "Motivo del prompt", o SAFETY / PROHIBITED_CONTENT / BLOCKLIST), se pide UNA vez más en JSON antes de los otros respaldos (catálogo, Seedream). La llamada extra queda anotada en el presupuesto (`fotos_json`, `storyboard_json`, `reels_json`). **Con nenes no hay rescate.** Con el prompt editado a mano, tampoco.
- **Medición** (`/api/json_stats`, por módulo): cuántas salieron y cuántas se bloquearon en texto y en JSON, y cuántas se rescataron. Se ve debajo de la casilla en Fotos. La nota de cada toma dice "prompt JSON" o "bloqueado en texto: salió en JSON"; en Storyboard y Reels, el estado del cuadro o la escena también.
- Piezas compartidas en `imagenes_ia.py`: `bloques_de` (el armado en bloques, ahora también corta los pedidos en inglés de un solo párrafo), `a_json_generico`, `gemini_con_json`, `anotar_json`.

## Escena lista: toallón redondo con flecos (v2.85.0)

En Fotos → Escenas listas, **"Toallón redondo con flecos · playa estilo película"** (WTJ-53995), con el estilo de las referencias que eligió: playa con luz natural de la tarde a contraluz, look de película analógica (cámara Portra, lente documental 35 mm, estilo editorial), sensación ventosa con los flecos volando, gesto espontáneo.

- La ficha del producto va en Aclaraciones: toallón redondo de 150 cm, rizo estampado de un solo lado, reverso BLANCO liso, flecos blancos trenzados, diseño exacto de la foto (sin texto ni logos que no estén en la estampa; el "Stand Tall / flamingo" sí, porque es parte del dibujo).
- **6 diseños** en el selector ("— diseño del toallón —"): tortuga, delfín mandala, flamenco con cocos, flamenco "Stand Tall", cisnes y garzas sobre negro. Cada uno carga su estampa, su lugar (playa turquesa, rocas, pileta de resort, pileta con reposeras, muelle en la hora dorada, rocas al atardecer) y la malla lisa que le va.
- **Sin poses**: las agrega ella. Las escenas sin poses ahora esconden la lista de la escena y lo dicen en el aviso; cambiar el diseño con la escena cargada funciona aunque no tenga poses. El selector toma su nombre de la escena (`etiqueta_color`).
- (v2.85.1) Todos los diseños usan el mismo lugar, el de las garzas: **playa con rocas oscuras y el mar al atardecer, arena húmeda que refleja el cielo** (el que más le gustó). Cada diseño sigue cargando su estampa y su malla.

## Escena lista: conjunto de encaje guipur · dormitorio blanco (set de 3) (v2.86.0)

"Conjunto de encaje guipur · dormitorio blanco con molduras (set de 3)" (LP3519: corpiño push-up con aro y tanga de tiras regulables, en blanco, nude, negro y rojo).

- **Un solo lugar para todos los colores**: dormitorio parisino blanco y completo para que el set recorra rincones distintos (paredes con boiserie, araña de cristal, piso en espiga, cama con respaldo capitoné y sábanas de lino blancas, mesas de luz con peonías, ventanal francés con cortinas de lino, sillón bergère, tocador con espejo oval dorado, chimenea de mármol con velas, biombo con bata de satén). Luz natural de la mañana por el ventanal.
- La ficha del conjunto va en Aclaraciones (guipur en relieve, moñito, laterales festoneados, 3 ganchos, tanga colaless con tiras regulables, las dos piezas del mismo color).
- **Set de 3** (botón del set): modo "Ropa interior — set de colores", 3 modelos (blanco, negro, rojo de entrada; se cambian en el panel). **Sin poses**: las pone ella; ahora el armado del set no pisa la pose de cada modelo cuando la escena no la trae.

## El ángulo de la foto copiada se usa tal cual (v2.86.1)

Con una pose copiada de una foto (con perfil fotográfico), el ángulo MEDIDO se usa como está, también en lencería y mallas. Antes, en lencería/mallas, un ángulo desde abajo o desde el piso se pasaba de entrada al seguro ("agachada a la altura del pecho"), y además el pedido se contradecía: el perfil decía "desde abajo" y la línea CÁMARA "a la altura del pecho" (el modelo le hacía caso a la línea). Ahora, si Google lo bloquea, entra el reintento de siempre (la pose en versión catálogo, cámara a la altura del pecho). Con nenes se sigue pasando al seguro de entrada. Un ángulo elegido a mano (el selector general o el de la pose) sigue mandando sobre el de la foto: para copiar el de la foto, dejar "🎲 Variado".

## La cámara de la foto copiada, con sus medidas (v2.86.2)

Con una pose copiada de una foto, la foto seguía saliendo de frente. Causa: la cámara medida se pasaba a uno de los 15 ángulos fijos (`camara_de_perfil`) y en el camino se perdía casi todo —una foto de 3/4 con ella algo lejos quedaba en "de lejos, con zoom", sin decir nada del costado; si no encajaba, "normal, de frente"—. Y con el pedido en JSON (por defecto desde la v2.84.0) ese renglón CÁMARA es el campo de máxima prioridad, mientras la guía y el perfil medido quedaban abajo como "instrucciones".

- Ahora el renglón CÁMARA dice la cámara MEDIDA (`foto_perfil.camara_en_palabras`): altura, inclinación (contrapicado/picado en grados), cuánto está corrida al costado, hacia dónde está girada ella, distancia, lente y cuánto ocupa en el cuadro. Seedream recibe lo mismo en inglés.
- En JSON, "lo pedido" suma `copiar_de_la_guia`: la pose, la cámara, la distancia y el encuadre salen de su foto (o sólo la pose, si eligió el ángulo a mano).
- Con un ángulo elegido a mano, manda ese; con nenes, el ángulo seguro como antes.

## v2.86.3 — Fotos copiadas de espaldas: la cámara va detrás de ella

- El renglón CÁMARA medido tenía un hueco: de 65° a 150° decía "corrida a un costado: se la ve de perfil". Una foto de espaldas en 3/4 (`three_quarter_back`, 140°) se pedía de perfil y salía de costado o de frente.
- Ahora de 110° a 150° dice "DETRÁS de ella en diagonal: se ve su espalda y la cola, el frente del cuerpo NO se ve", y desde 150° "DETRÁS de ella".
- Si los hombros se midieron "de perfil" pero la cámara está atrás, ese dato contradictorio no se manda.
- Con la cámara atrás y la cabeza girada (o la mirada a cámara), se agrega "gira la cabeza y mira a cámara por encima del hombro".
- El diagnóstico del set ya no rotula "individual de frente" a una toma con pose copiada: dice "individual pose copiada".

## v2.86.4 — Fotos copiadas de espaldas: el maniquí guía ya no se lee de frente

- El maniquí guía no tiene cara ni pelo: de espaldas se ve igual que de frente, y el generador lo leía de frente. Ahora, si la foto medida es de espaldas, el rótulo de la guía lo dice: "OJO: el maniquí está DE ESPALDAS… NO lo leas de frente" (también en inglés para Seedream).
- La regla "PROHIBIDO poses o encuadres sugerentes" empujaba a dar vuelta una toma de espaldas de malla. En adultos, con foto de espaldas, se aclara que mostrar la parte de atrás de la prenda es una foto de catálogo normal. En kids no cambia nada.
- Los maniquíes nuevos marcan omóplatos, columna y cola cuando la persona está de espaldas. Los maniquíes ya guardados siguen sirviendo con el aviso de arriba.

## v2.86.5 — Pose copiada con 🖍️ Dibujo, de espaldas

- En el dibujo la cara se tapa con un óvalo vacío. Si ella mira a cámara por encima del hombro, ese óvalo queda de frente y la figura entera se leía de frente.
- El aviso de la guía ya no habla solo del maniquí: nombra dibujo, calco o maniquí y explica que el óvalo es solo la cara girada, mientras el cuerpo sigue de espaldas.
- El renglón CÁMARA medido, que en JSON es el campo de máxima prioridad, también lo dice.

## v2.87.0 — Pose copiada en MODO MANUAL: de la foto se copia sólo la pose

- Cada pose de "Mis poses" tiene abajo tres selectores, que se guardan en la pose:
  - **Cuerpo**: de frente, en 3/4, de perfil, de espaldas en 3/4, de espaldas.
  - **Ángulo**: los mismos de la lista de cámaras.
  - **Encuadre**: cuerpo entero, de la cintura para arriba, de la rodilla para arriba, etc.
- Con cualquiera de los tres puesto, la pose pasa a modo manual (dice "✋ manual"). Si están los tres en "como la foto", todo sigue automático como antes.
- En modo manual:
  - Lo elegido manda. El ángulo va como ángulo elegido a mano: no se usan la cámara ni la escala medidas de la foto.
  - El encuadre va al campo "encuadre" del pedido, y en JSON va arriba.
  - El cuerpo va adelante de la pose, por ejemplo "DE ESPALDA a la cámara, girada en 3/4…", y también en el renglón CÁMARA. De espaldas usa la foto de la espalda de la prenda.
  - De la pose escrita se sacan las frases de cámara y de encuadre de la foto ("Cámara a la altura de…", "Vertical, de la cabeza a…").
  - El rótulo de la guía dice que de ella se copia SÓLO la pose (brazos, manos, piernas, peso, cabeza).
- Sirve igual en una foto suelta y en el set: va atado al texto de la pose, como la guía.
- `POST /api/poses_propias/{id}/manual` con `{vista, camara, plano}`. Con los tres vacíos se borra lo fijado.

## v2.87.1 — Modo manual: también el lente por pose

- Cada pose de "Mis poses" tiene un cuarto selector, **Lente**. Las opciones son las de "Cámara y óptica": 24 mm, 35 mm, 50 mm, 85 mm, bokeh, etc.
- Se guarda en la pose y va como lente obligatorio de esa toma.
- La pose pasa a modo manual con el lente solo, aunque no se elija nada más.
- El lente medido en la foto ("lente de unos 40 mm") ya no se manda en esa pose.

## v2.87.2 — Lente 135 mm

- Nuevo lente "135 mm tele corto · fondo comprimido y borroso", entre el 85 y el 200. Aparece en "Cámara y óptica" y en el lente de cada pose.
- El 200 mm ya estaba.

## v2.88.0 — Ficha técnica de la toma, en términos profesionales

- Cada toma con pose copiada o con modo manual lleva arriba de todo una **FICHA TÉCNICA DE LA TOMA**. Va en los términos estándar de dirección de fotografía en inglés, que son con los que se entrenan los modelos:
  - "REAR THREE-QUARTER VIEW (back 3/4, ~135°)…, looks back OVER HER SHOULDER"
  - "LOW-ANGLE SHOT: camera at hip height, tilted UP"
  - "COWBOY SHOT / MEDIUM LONG SHOT: frame cuts at mid-thigh"
  - "85mm portrait lens at f/1.4"
- Lo fijado a mano en la pose manda. Lo que no se fijó sale de lo medido en la foto: costado, inclinación, altura, distancia, tipo de plano y lente.
- En JSON es el primer campo de lo pedido (`ficha_tecnica_de_la_toma`). En Seedream va primero.
- Kids: sin cambios.

## v2.88.1 — Pose manual "Sin guía"

- Quinto selector en cada pose: **Guía**. Con "Sin guía: sólo la ficha y la pose escrita" no se manda la imagen guía (dibujo, calco o maniquí). La foto se arma solo con la ficha técnica y la pose escrita, en su versión limpia (sin las frases de cámara de la foto).
- De la guía queda solo el formato (4:5, 1:1…).
- Sirve para ver si la imagen guía es lo que arrastra la foto al frente.

## v2.89.0 — La guía de la pose copiada va como LIENZO (primera imagen)

- La guía (dibujo, calco o maniquí) iba **última**, después de las fotos del producto y las caras, como una referencia más. Nano Banana armaba su propia toma (de frente, cuerpo entero, con aire arriba) y no copiaba ni el ángulo ni el recorte de la foto.
- Ahora, con pose copiada y la cámara de la foto (sin ángulo ni encuadre elegidos a mano), la guía es la **IMAGEN 1**. El pedido arranca con "COMPOSICIÓN FIJA = IMAGEN 1": la foto es esa misma imagen hecha fotografía, con el mismo punto de vista, la misma altura y el mismo ángulo, el mismo recorte (también si corta la cabeza) y ella en el mismo lugar, tamaño y pose. Solo cambian la persona con la prenda y el lugar.
- En JSON, `composicion_fija` es el primer campo de lo pedido. La ficha técnica dice que describe esa misma composición.
- Si en la pose se eligió a mano el ángulo o el encuadre, la guía vuelve a ser solo de pose, como antes.
- Kids: sin cambios.

## v2.90.0 — Medidor de copia + Laboratorio de copia

**Medidor** (gratis, en el navegador)
- Cada foto que copia una pose de foto se mide al aparecer, con el mismo detector de cuerpo con que se midió tu referencia (MediaPipe), y se compara con ella.
- Se ve abajo de la foto: "📏 Copia 82/100 · pose · encuadre · ángulo · silueta". Va en verde desde 85, en amarillo de 70 a 84 y en rojo por debajo de 70, con el aviso de regenerar.
- Si la vista no coincide, lo dice: "la referencia está de espaldas en 3/4 y salió de frente".
- Cómo se calcula:
  - **Pose (45%)**: ángulos de codos, hombros, cadera y rodillas. Se compara también espejada, con penalidad.
  - **Encuadre (25%)**: márgenes y alto de ella en el cuadro.
  - **Ángulo (20%)**: de frente, 3/4, perfil o de espaldas, según los hombros.
  - **Silueta (10%)**: cuánto se superpone la caja de ella en las dos fotos.
- El servidor manda en cada resultado `medidor_ref`, que son los 33 puntos de la referencia y su miniatura. Solo va con UNA persona medida.
- Es una medida orientativa, no "precisión real": el detector se puede equivocar, sobre todo de espaldas, que lo deduce por el orden de los hombros. No mide la fidelidad de la prenda.

**Laboratorio** (🧪 en cada pose con guía de "Mis poses")
- Hace 4 fotos a la vez de esa pose con tu prenda y tus ajustes actuales, cada una pedida de otra manera (`lab_variante`):
  1. el dibujo, como hoy;
  2. tu foto original;
  3. la foto original con sus medidas en números;
  4. la foto original con el esqueleto dibujado encima.
- Cada foto se mide y al final sale un ranking.
- Con la foto original, el rótulo dice que es de OTRA persona y que de ella sale solo la composición: no la cara, el cuerpo, la malla ni el fondo.
- Lo manual de la pose no se usa en el laboratorio. Nunca se usa con chicos.
- Desde ahora, al copiar una pose se guarda también la foto de referencia en 1024 px (`ref_full`). Las poses copiadas antes van con la de 360 px, y el laboratorio lo avisa.

## v2.91.0 — Filtro de foto (bruma, humo, película sucia, lente sucio)

- Nuevo módulo `filtros_foto.py`. Trabaja sobre la foto ya generada, como en el revelado: sin IA, sin costo y sin tocar la prenda. Usa solo PIL.
- Filtros:
  - **Bruma**: aire con luz abierta, más arriba que abajo, y las luces altas desparramadas.
  - **Humo**: volutas grandes y suaves sumadas como luz, nunca como manchas sobre la piel.
  - **Película sucia**: grano de luminancia, polvo y pelitos, halo rojizo en las luces, negros levantados y cálidos, y viñeta.
  - **Lente sucio**: manchas de luz difusa.
  - **Todo junto**: humo más película sucia.
- Intensidad: suave, media o fuerte.
- Dos maneras de usarlo:
  - En Fotos, el selector "🎞 Filtro de foto" (`params.filtro_foto` / `filtro_fuerza`) se aplica a cada toma que se genera, también en el set.
  - Debajo de cada resultado hay "🎞 Filtro… / Aplicar", que lo aplica a una foto ya hecha sin volver a generarla (`POST /api/filtro_foto`). "↩" la deja como estaba.
- Una foto 4K con "Todo junto" tarda unos 6 s, en un hilo aparte.

## v2.92.0 — Filtro de foto por capas: atmósfera, grano, suciedad y revelado, por separado

- El filtro de un solo selector mezclaba cosas distintas: el grano no es suciedad, y la neblina no es humo. Ahora son 4 capas que se combinan.
  - **Atmósfera**:
    - *Neblina de mañana*: pareja, fría, más densa hacia el horizonte; lava contraste y color.
    - *Bruma de ola (rocío de mar)*: despareja, sube de abajo y de los costados, toma el color de la luz de la foto (dorada al atardecer) y tiene gotitas que brillan.
    - *Humo*: volutas grises estiradas que se cortan.
  - **Grano**: fino, medio o grueso. Más visible en los medios tonos que en las luces.
  - **Suciedad**: polvo y pelitos, polvo y rayitas de película gastada, o lente sucio con manchas de dedo.
  - **Revelado**: halo rojizo en las luces, negros lavados y cálidos, y viñeta.
- La intensidad (suave, media o fuerte) vale para la atmósfera, la suciedad y el revelado. El grano tiene sus propios niveles.
- Orden de aplicación: el aire, la película (revelado y grano) y lo que está encima (suciedad).
- Params: `filtro_atm`, `filtro_grano`, `filtro_sucio`, `filtro_pelicula`, `filtro_fuerza`. El viejo `filtro_foto` se traduce solo a estas capas.
- En cada resultado, "🎞 Filtro de foto" abre las mismas 4 capas con su intensidad. "Aplicar" y "↩" funcionan igual que antes.

## v2.93.0 — 📍 Mis lugares: escenarios reales por coordenadas

- Gemini no busca en un mapa: con las coordenadas solas inventa "una playa". Por eso la app traduce el lugar antes de pedir la foto (`lugares_luma.py`):
  1. **Qué lugar es**: nombre y zona con OpenStreetMap (Nominatim), gratis.
  2. **Cómo se ve**: fotos de libre uso de Wikimedia Commons sacadas cerca (se eligen hasta 4) o las fotos que sube ella. Las mejores son las suyas.
  3. **Claude** mira esas fotos y escribe la descripción del lugar, 4 a 6 **rincones** distintos y para qué lado está el agua. Todo se puede corregir (✏️).
  4. **El sol real**: con las coordenadas, la fecha y el momento (amanecer, mañana, mediodía, tarde, golden hour, atardecer) se calcula la altura y la dirección del sol con el algoritmo de NOAA, sin API. La toma lleva esa luz y esas sombras.
- Acepta coordenadas decimales, en grados (34°54′32″ S 55°02′42″ O) o un link de Google Maps.
- Generación:
  - El lugar tildado reemplaza al "Fondo / escenario" con nombre, zona, coordenadas, descripción, agua y el rincón de esa toma.
  - El sol va al principio de "luz".
  - En Nano Banana viajan 2 fotos rotuladas "FOTO REAL DEL LUGAR", de las que sale solo el lugar: no personas, ropa ni la luz de esa foto.
- **Variedad**: con varios lugares tildados, cada toma del set va a otro lugar (`lugar_rot` = índice de la toma) y, al dar la vuelta, a otro rincón y a otras fotos del mismo lugar. Una foto suelta elige al azar.
- Se guarda por cuenta: `lugares` (lista) y `lugar_img:{id}` (fotos en 1024 px). Máximo 20 lugares.
- Endpoints:
  - `POST /api/lugares/buscar`
  - `POST/GET /api/lugares`
  - `PUT/DELETE /api/lugares/{id}`
- Solo se bajan fotos de `upload.wikimedia.org`, nunca de cualquier URL.

## v2.94.0 — Mis lugares: buscador por nombre, mapa con satélite y Street View

- **Buscar por nombre** ("Casapueblo", "Playa Mansa, Punta del Este") con OpenStreetMap, gratis y sin clave (`POST /api/lugares/nombre`).
- **Mapa interactivo** con Leaflet desde jsdelivr. Arranca en satélite (Esri) y se puede pasar a mapa (OpenStreetMap). Se toca o se arrastra el pin hasta el punto exacto y las coordenadas se cargan solas. "📍" lleva el pin a las coordenadas pegadas. El mapa se carga recién al abrir "Mis lugares". Si no carga, igual se pueden pegar coordenadas.
- **Street View**, con la clave `GOOGLE_MAPS_API_KEY` en Railway:
  - "🛣 Traer fotos de Street View de este punto" busca la panorámica más cercana (radio de 200 m, solo exteriores) y baja 4 fotos de 640×640. La primera mira hacia el punto elegido; las otras giran de a 90°.
  - Las fotos que se tilden se guardan con el lugar como las demás.
  - La clave no sale nunca del servidor: las fotos viajan ya bajadas.
  - Sin panorámica cerca (rocas, playa lejos de la calle) lo avisa y sugiere mover el pin hacia la rambla.
- Un lugar puede tener ahora hasta 6 fotos.

## v2.94.1 — Suciedad que parece de verdad + el medidor vuelve a llegar

- **Polvo:** antes eran muchos puntos blancos redondos y parejos por toda la foto, que parecían nieve. Ahora son pocas motas de forma irregular, de distinto tamaño y opacidad, algunas fuera de foco, más un par de pelitos curvos y finos. Las motas casi nunca caen en el centro, donde suelen estar ella y su cara, como en un retoque real.
- **Rayas:** pocas, finas, cortadas y poco marcadas.
- **Lente sucio:** la mancha solo abre las luces altas (cielo, reflejos). Sobre la piel en sombra ya no deja manchones.
- **Revelado:** la viñeta es mucho más suave y solo toca las esquinas. Antes manchaba de marrón las piernas cuando quedaban en el borde.
- **Medidor y laboratorio:** el resultado guardado del trabajo descartaba `medidor_ref` (y también `revision_claude` y `lab_variante`). Por eso el laboratorio decía "sin medidas de tu foto" y el medidor no aparecía nunca, tampoco en los sets. Ahora esos campos se guardan.

## v2.95.0 — Foto + esqueleto es la manera normal de copiar una pose

- En el laboratorio ganó la 4: tu foto original con las articulaciones dibujadas encima, como lienzo de la toma, con las medidas en números y la orden de no copiar la cara, el cuerpo, la malla ni el fondo. Ahora es lo que usa toda pose copiada de una foto, en una foto suelta y en el set.
- Se cambia en Fotos → Mis poses → "🧍 Cómo copia una pose de foto": Foto + esqueleto (recomendado), Foto original, Foto + medidas, o Dibujo / maniquí como antes. La elección se recuerda (`params.copia_modo`).
- Sigue con la guía de siempre cuando:
  - la pose tiene algo fijado a mano (✋);
  - se eligió el ángulo a mano;
  - es de chicos (nunca viaja una foto real);
  - la pose no tiene guardada la foto de referencia en alta (copiada antes de la v2.90): copiala de nuevo.
- El medidor sigue midiendo cada foto contra tu referencia.

## v2.96.0 — Sin filtros; exposición automática en el JSON; cada toma copiada se revisa contra tu foto

- **Fuera los filtros de foto** (atmósfera, grano, suciedad, revelado): se borraron `filtros_foto.py`, el selector, el panel de cada resultado y `/api/filtro_foto`. Mis lugares queda.
- **Exposición automática** en cada toma, como la pondría un fotógrafo:
  - Va ISO, diafragma f/ y velocidad, por ejemplo "ISO 100, f/1.4, 1/8000 s — grano mínimo, fondo bien desenfocado".
  - Se calcula con la luz de la escena (playa al sol, golden hour, interior, noche, estudio, o el sol real de Mis lugares) y el lente que quedó, elegido o automático.
  - Con movimiento, la velocidad nunca baja de 1/500.
  - Va en "CÁMARA Y ÓPTICA" y en el JSON como campo propio, `exposicion`, dentro de lo pedido.
- **Revisión de la toma copiada** (Nano Banana):
  - Con una pose copiada de una foto, Claude compara la foto que salió con tu referencia: altura y ángulo de cámara, de qué lado se la ve, encuadre (por dónde corta cada borde) y pose.
  - Si da menos de 8/10, se pide **una vez más** con la corrección concreta ("cámara mucho más baja, a la altura de las rodillas…") y queda la mejor de las dos.
  - Se ve en el resultado: "Claude comparó la toma con tu foto: 8/10 (la pidió de nuevo)".
  - Cuesta una revisión de Claude por toma y, solo si falla, una foto más.
  - No se usa con chicos. Se apaga con el ajuste `revisar_copia = no`.

## v2.97.0 — El lugar tiene que ser coherente con la pose (nada de toallas sobre el agua)

- Caso real: con "playa con rocas oscuras y el mar al atardecer, arena húmeda" y una toma acostada sobre una toalla, salió la toalla estirada encima del agua y de las rocas, con la bikini y los anteojos sobre el agua. Parecía un collage.
- Regla nueva en FÍSICA Y APOYO, **"UNA SOLA ESCENA, COHERENTE CON LA POSE"**:
  - La foto es un lugar real y continuo, con la misma luz y la misma perspectiva, nunca un collage.
  - El lugar se acomoda a lo que hace ella: la toalla va sobre arena seca o una roca plana, y el agua, las olas, la arena mojada y las rocas quedan atrás o al costado, nunca debajo de ella ni de un objeto.
  - Todo lo apoyado (toalla, ropa, anteojos, botellas) descansa sobre algo firme y seco, con su sombra. Nada flota ni queda mitad sobre la toalla y mitad sobre el agua.
- **La revisión de Claude ahora corre en TODA toma con modelo o de producto**, no solo en las copiadas, y revisa primero la **coherencia física del lugar**. Una toalla o un objeto sobre el agua vale 4/10 o menos. Si la toma copia una foto, revisa además el encuadre y el ángulo.
- Por debajo de 8 se pide una vez más con la corrección concreta ("la toalla estirada sobre arena seca; el agua y las rocas solo atrás") y queda la mejor de las dos.
- No se usa con chicos. Se apaga con `revisar_copia = no`.

## v2.97.1 — Sin la revisión automática de Claude en Nano Banana

- Se sacó la revisión de cada toma, porque costaba de más al generar muchas fotos. No hay costo extra por foto: vuelve a ser una imagen de Nano Banana.
- Lo que no cuesta nada sigue:
  - la regla "UNA SOLA ESCENA, COHERENTE CON LA POSE" (nada de toallas ni objetos sobre el agua, ni collages);
  - la exposición automática en el JSON;
  - la copia con foto + esqueleto;
  - el medidor gratis del navegador.
- La revisión de Seedream que ya existía no cambia: se maneja desde Ajustes.

## v2.98.0 — Motor de video común (fal · Higgsfield · Kling directo) + 🎞 Video por fotogramas

**`video_motor.py`: un solo motor de video con selector de proveedor y de modelo**
- Proveedores: **fal**, **Higgsfield** y **Kling directo**, la API oficial de Kling.
  - Kling directo usa `KLING_API_KEY` (Bearer) o `KLING_ACCESS_KEY` + `KLING_SECRET_KEY` (JWT). El servidor es `KLING_BASE`, por defecto api-singapore.klingai.com.
- Modelos: Kling 4.0, Kling 4.0 Flash, Kling 3.0, Seedance y Wan 3.0. Para cada uno se sabe por qué proveedores sale, su largo por tramo y su precio por segundo en 720p/1080p, con o sin sonido. Los precios de Kling directo están en units (1 unit = `KLING_UNIT_USD`, US$ 0,1413).
- **Las rutas y nombres de Kling 4.0 todavía no están confirmados** con la documentación oficial. Se prueban en orden hasta que el proveedor acepta una, y se pueden fijar sin tocar el código con `VM_<PROVEEDOR>_<MODELO>_<STD|PRO>` (por ejemplo `VM_HIGGSFIELD_KLING40_PRO`). Si el proveedor rechaza el pedido, el error llega tal cual a la pantalla.
- Si el pedido no se acepta, no se cobra. Si ya se aceptó y después falla, no se vuelve a pedir: se pagaría dos veces.

**🎞 Video por fotogramas (`/clips`, pestaña nueva)**
- Se arma una línea de tiempo con imágenes en el segundo que se elija: el **principio** en 0, **una o varias en el medio**, y el **final**. Entre una y otra se escribe **qué pasa en ese tramo**, o sea cómo llega de una a la otra. Hay además un texto opcional para todo el video (lugar, prenda, estilo).
- Se filma **tramo por tramo**, hasta 3 a la vez. Cada tramo arranca exactamente en una imagen y termina en la siguiente (cuadro inicial y cuadro final), y después se unen en un solo video. Funciona con cualquier modelo que acepte cuadro final. Wan no lo acepta, y la pantalla lo avisa.
- Las imágenes se recortan al formato elegido: 9:16, 4:5, 1:1 o 16:9. Los textos se traducen al inglés antes de mandarlos.
- Arriba va el selector: modelo, proveedor (los que no tienen clave dicen "sin clave"), 720p o 1080p, con sonido, y el **costo estimado antes de generar**. Si un tramo no entra en el largo que filma el modelo, lo avisa.
- El selector (`/clips/api/motor.js`, `window.MotorVideo`) está hecho para sumarlo a los demás módulos de video.

## Storyboard 2.1.0 — Motor del video con selector (fal · Higgsfield · Kling directo)

- En "Motor del video" hay una opción nueva: **🎛 Elegir modelo y proveedor**. Al elegirla aparece el selector común con modelo (Kling 4.0, Kling 4.0 Flash, Kling 3.0, Seedance, Wan 3.0), proveedor (fal, Higgsfield, Kling directo) y calidad (720p o 1080p). La elección se guarda en el storyboard (`motor_vm`).
- Cada momento se filma con `video_motor.tramo`. El cuadro aprobado es el primer cuadro y, si el momento tiene cuadro final, termina en él. Después se normaliza al largo del momento, igual que antes.
- El precio por momento y el total del video se calculan con el modelo y el proveedor elegidos.
- Los motores de antes (Kling 3.0 por Higgsfield y Kling O3 por fal, con ella y la prenda de referencia) siguen disponibles como estaban.

## Filmado 3.11.0 — Motor con selector (modelos con referencias)

- El motor común (`video_motor.py`) suma el modo **con referencias**: ella y la prenda van como elementos, igual que Kling O3, sin foto de arranque obligatoria. Modelos nuevos: **Kling 4.0 · con referencias** y **Kling 3.0 Omni (O3) · con referencias**, por fal, Higgsfield o Kling directo (en Kling directo, por su endpoint `omni-video`). Las rutas de Kling 4.0 todavía no están confirmadas.
- En Filmado → Motor hay una opción nueva: **🎛 Elegir modelo y proveedor**, con el selector, que acá muestra solo los modelos con referencias. Se guarda en el reel (`motor_vm`). Cambiar de modelo o de proveedor vuelve a filmar las tomas.
- Todos los caminos de filmado (toma por toma, bloques, toma única segundo a segundo) mandan el mismo pedido de siempre, y si el motor es el común, ese pedido sale por el proveedor y el modelo elegidos. El precio estimado y lo que se anota en Presupuesto usan el modelo y el proveedor del reel.
- El selector ahora filtra por tipo: foto → video en Fotogramas y Storyboard, con referencias en Filmado.

## Comerciales 2.1.0 — Motor con selector común

- **Modo Kling con referencias:** "Motor" tiene una opción nueva, **🎛 Elegir modelo y proveedor**. Muestra el selector con los modelos con referencias (Kling 4.0, Kling O3) por fal, Higgsfield o Kling directo, y cada tanda se manda con `video_motor.referencias`.
- **Modo foto por foto:** "Motor para las tomas con IA" tiene la misma opción, con los modelos foto → video (Kling 4.0, 4.0 Flash, 3.0, Seedance, Wan). Tu foto es el primer cuadro y se filma con `video_motor.tramo`.
- El estimado y lo que se anota en Presupuesto usan el modelo y el proveedor elegidos. Los motores de antes siguen igual.

## Reels 2.22.0 — Clips de producto con el motor común

- En "Motor de los clips IA de producto" hay una opción nueva, **🎛 Elegir modelo y proveedor**. Muestra el selector común con los modelos foto → video (Kling 4.0, 4.0 Flash, 3.0, Seedance, Wan) por fal, Higgsfield o Kling directo. Se guarda en el reel como `motor_vm_ia`.
- Cada clip de producto se filma con `video_motor.tramo`, con la foto de la prenda como primer cuadro. El precio estimado y lo que se anota en Presupuesto usan lo elegido.
- Lo que hace hablar a la modelo (OmniHuman y MiniMax lip-sync) sigue por fal: Kling directo no lo tiene confirmado en la API.

## Videos 2.12.0 — Motor con selector común

- "Motor de video" tiene una opción nueva: **🎛 Elegir modelo y proveedor**. Muestra el selector con los modelos foto → video (Kling 4.0, 4.0 Flash, 3.0, Seedance y Wan) por fal, Higgsfield o Kling directo.
- Cada toma con IA se filma con `video_motor.tramo`, con el cuadro llave como primer cuadro. El precio estimado y el que se anota usan el modelo y el proveedor elegidos.
- Veo y los motores de fal de antes siguen igual.

## Cine 1.5.0 — Motor del video con selector común

- "Motor del video" tiene dos opciones nuevas, las dos con el selector de los modelos con referencias (Kling 4.0, Kling O3) por fal, Higgsfield o Kling directo, y con las caras y las prendas del elenco como referencia:
  - **🎬 UNA SOLA PELÍCULA · elegir modelo y proveedor**: el mismo pedido de siempre, con la línea de tiempo y el primer cuadro.
  - **Punto a punto · elegir modelo y proveedor**: cada tramo va del punto aprobado al siguiente.
- Se guarda en la película como `motor_vm`. El precio y lo que se anota en Presupuesto usan lo elegido.
- **Lumen se queda como está.** Su "filmar con IA" copia el movimiento de un video grabado (video a video), y el motor común todavía no manda videos como referencia: la API de Kling para eso no está confirmada.

## Storyboard 2.1.1 — Con el motor común ya no sube su cara y la prenda aparte

- Con "🎛 Elegir modelo y proveedor", el cuadro aprobado ya trae su cara y la prenda, así que no se suben referencias aparte. Antes el paso decía "Subiendo su cara y la prenda a fal…" aunque el video lo filmara Higgsfield o Kling. Ahora dice "Filmando con Kling 4.0 por Higgsfield…".
- Para Higgsfield, el primer cuadro se sigue subiendo al almacenamiento de fal, porque Higgsfield recibe las imágenes por link. Eso no genera nada ni se cobra como video.

## Storyboard 2.2.0 — Un video ya pagado no se pierde si un deploy corta el trabajo

- Cada vez que se publica una versión, Railway reinicia el servidor, y los trabajos que estaban corriendo se cortan. Si el proveedor ya había aceptado y cobrado el video, se perdía: nadie lo bajaba.
- `video_motor` ahora avisa apenas el proveedor acepta un pedido (`AL_ACEPTAR`), en los tres proveedores y en los dos modos (foto → video y con referencias). Storyboard guarda ese pedido por momento (`sb:{id}:pendiente:{cuadro}`, por 3 días).
- Al volver a tocar **Filmar**, los momentos con un pedido pendiente **se recuperan** con `video_motor.recuperar`: se espera y se baja el video que ya está hecho y pagado, sin volver a pedirlo ni a pagarlo. El cuadro lo avisa: "Recuperado el video ya pagado…".
- Los videos que se cortaron antes de esta versión no tienen el pedido guardado, así que no se pueden recuperar desde la app. Si se llegaron a hacer, están en el historial de Higgsfield.

## Recuperación de videos pagados en todos los módulos de video

- `video_motor.con_recuperacion(clave, destino, costo, pedir)`: pide el video y anota el pedido apenas el proveedor lo acepta. Si para **esa misma toma** ya había un pedido aceptado (y pagado) que un reinicio del servidor cortó, baja ese video en vez de pedirlo otra vez.
- `video_motor.clave_pendiente(modulo, …)` arma la clave con lo que define la toma (modelo, proveedor, calidad, texto, segundos), no con el trabajo. Así, al volver a pedir lo mismo, se encuentra lo que ya estaba pagado. El pedido queda guardado 3 días.
- Se usa en Filmado, Comerciales (con referencias y foto por foto), Reels (clips de producto), Videos, Cine y Fotogramas. Storyboard ya lo tenía.
- **Fotogramas además se retoma solo:** si un reinicio cortó el trabajo, al abrir la pantalla sigue donde estaba. Los tramos ya filmados no se vuelven a pagar y los que estaban pedidos se recuperan.
- En los demás módulos, después de un reinicio se vuelve a tocar Generar o Filmar: lo ya hecho no se repite y lo ya pagado se recupera.
- Solo cubre el motor común ("🎛 Elegir modelo y proveedor"). Los motores viejos de fal en Filmado y Reels ya tenían su propio "retomar".

## Fotogramas — 🛟 Recuperar un video de Higgsfield por su número de pedido

- En Fotogramas hay una caja nueva: "Recuperar un video ya pagado de Higgsfield". Se pega el número de pedido (request id) que figura en el panel de la API de Higgsfield, o el link entero, y la app baja ese video sin volver a pagarlo (`POST /clips/api/recuperar`).
- Sirve para los videos que un reinicio cortó antes de que existiera la recuperación automática.

## Storyboard 2.3.0 — 🧩 Kling con referencias, sin cuadros

- Nuevo motor en el Paso 4: **"Kling con referencias, sin cuadros"**. No se dibuja ni se aprueba ningún cuadro: Kling recibe sus referencias y CREA cada momento.
- Lo que recibe cada momento: **@Element1** = ella (cara 4K de frente, ojos o perfil, retrato y su cuerpo con la prenda del probador), **@Element2** = la prenda (foto real y probador), **@Image1** = el lugar. El texto dice qué es cada cosa, el plano, el ángulo, el movimiento de cámara y la línea de tiempo del momento. En "Sólo la prenda", @Element1 es la prenda.
- El modelo y el proveedor se eligen con el mismo selector, pero solo aparecen los que aceptan referencias (Kling 3.0 Omni O3 y Kling 4.0). Tiene recuperación de pedidos pagados igual que el resto.
- Kling directo: `video_motor.referencias` traduce @ElementN / @ImageN a `<<<image_N>>>`, que es como Kling nombra las fotos. La foto de arranque ahora va al final de la lista, así no corre esos números.

## Fotos 2.99.0 — OpenAI GPT Image 2.5

- En Ajustes técnicos → **Modelo de imagen** se suman: **OpenAI GPT Image 2.5 Sunburst** (el más fiel, más lento), **GPT Image 2.5 Flare** (rápido) y **GPT Image 2**.
- Recibe el mismo pedido que Nano Banana: el texto y las referencias rotuladas, en el mismo orden (hasta 16). Cada foto queda marcada en el texto como "attached image #N" (`openai_generate`, `/v1/images/edits`). Sin referencias va por `/v1/images/generations`.
- La medida sale del formato y la resolución: el lado largo es 1536 en 1K, 2560 en 2K y 3840 en 4K. Si OpenAI la rechaza, se repite con su medida fija. Si rechaza un parámetro (`input_fidelity`, `moderation`…), se repite sin ese parámetro.
- La clave va en Railway: `OPENAI_API_KEY`. Opcionales: `OPENAI_IMG_CALIDAD` (high), `OPENAI_IMG_LADO_4K`, `OPENAI_BASE`.
- Para que se use, el Motor de imágenes tiene que estar en "Solo Nano Banana". En "Automático", la lencería sigue yendo a Seedream.
- Los precios 1K/2K/4K de abajo se cargan a mano con lo que cobra OpenAI.

## Storyboard 2.3.1 — el motivo del error a la vista

- Cuando no sale ningún momento, el aviso de abajo ahora dice **el motivo** (el error que más se repite: ruta, clave, saldo, filtro), y cada error queda en los logs de Railway (`[storyboard] … no salió: …`).

## Kling 4.0 con referencias por Higgsfield — formato correcto

- Según la documentación de Higgsfield, `kling-video/v4.0/reference-to-video` recibe `prompt`, `image_urls` (hasta 10), `duration` (3–30, entero), `resolution` (720p/1080p) y `aspect_ratio`. No usa "elements" y las fotos se nombran `@image_1`, `@image_2`… en orden.
- `video_motor._payload_hf_ref` pone en fila las fotos de cada elemento (ella, la prenda) y después el lugar, cambia @Element1/@Element2/@Image1 por su `@image_N` y suma una línea que dice qué fotos son del mismo elemento. Quita lo que Higgsfield no usa (negative_prompt, sound, generate_audio).
- Una sola ruta: la calidad va en `resolution`. Precio: US$0,094/s en 720p según el panel de Higgsfield; 1080p queda estimado en 0,141.
- Sirve igual para Storyboard, Filmado y Comerciales cuando eligen un modelo con referencias por Higgsfield.

## Storyboard 2.4.0 — 🎞 De corrido (un solo video)

- Con "Kling con referencias, sin cuadros", si el modelo llega a la duración total (Kling 4.0: hasta 30 s), el storyboard entero se filma en **UN solo pedido**: cada momento es un "SHOT n (desde–hasta s)" con su encuadre, ángulo, cámara, qué se ve y su línea de tiempo, y Kling hace los cortes. Está prendido por defecto y se apaga con el tilde "🎞 De corrido" del Paso 4.
- Después se corta en un clip por momento (`_filmar_corrido`). Si Kling devolvió otra duración, los cortes se reparten en proporción. Así la voz, el lip-sync, los carteles y el montaje siguen igual.
- Recuperación de lo ya pagado con la clave `sb:{sid}:pendiente:corrido`. "Filmar solo este" y el refilmado de algunos momentos siguen yendo por tramos.
- Higgsfield: el texto ahora puede tener hasta 4000 caracteres (antes 2500), para que entren todas las tomas.

## Storyboard 2.5.0 — Un solo video de corrido, crudo, y al final pregunta

- **Paso 1 → "Cómo se filma"**: "🎞 Un solo video de corrido (Kling 4.0 con sus referencias, hasta 30 s)", que es el modo por defecto, o "🖼 Por cuadros". El de corrido deja elegido Kling 4.0 con referencias (por Higgsfield si hay clave; si no, por fal) y no hace que hable a cámara.
- **El director sabe que es UN video** (`_CORRIDO_INTRO` + `_CORRIDO_REGLAS`): un solo lugar, una luz, un look y una prenda de punta a punta. Cada momento arranca donde terminó el anterior, y los cambios de encuadre se hacen moviendo la cámara o con un corte sobre su acción. Además escribe **`prompt_en`: el video entero segundo a segundo** (0–N s sin huecos), nombrándola @Element1, a la prenda @Element2 y al lugar @Image1. Se guarda en `prompt_corrido_en` y se puede corregir en el Paso 4.
- **El resultado queda CRUDO**: el video tal cual sale de Kling, sin cortar ni tocar (`_crudo(sid)` = `corrido.mp4`), y se guarda en Drive.
- **Al final pregunta**: "¿Le sumo algo?". Si dice que sí (✨), `/terminar` lo separa por momento, sincroniza la boca en los momentos que marcó para hablar a cámara y monta con su voz, carteles, precio y cartel final. El crudo se puede seguir bajando.

## Storyboard 2.6.0 — 10 fotos y un video de referencia de movimiento

- Por cada momento (o por el video de corrido) Kling recibe **10 fotos**, el tope de Higgsfield:
  - **Ella, 5:** cara 4K de frente, ojos, **perfil 3/4**, retrato y cuerpo con la prenda.
  - **La prenda, 4:** **2 fotos reales** y el probador de frente y de espalda.
  - **El lugar, 1.**
- Por fal (Kling O3) van la foto principal + hasta 3 de referencia por elemento.
- **🎥 Video de referencia de movimiento** (Paso 4, modo sin cuadros): se sube un reel o un recorrido de Lumen. Se pasa a mp4 y se recorta a 30 s (`/storyboard/api/{sid}/video_ref`). Va a Higgsfield como `video_urls` / `@video_1`, con la frase "copiá el movimiento de cámara y el ritmo, no la gente, la ropa, el lugar ni la luz" (`video_motor.FRASE_VIDEO`). Por fal y Kling directo se saca solo (`_sin_video`).

## Storyboard 2.7.0 — que Kling no "estilice" a la modelo

- Problema: en el video de corrido le alargaba el cuello y le afinaba la cara (se notaba más al girar).
- **Fotos de ella:** ahora solo van las que la identifican: cara 4K de frente, perfil 3/4 HD, retrato, perfil 3/4 de la hoja y cuerpo entero de la hoja (con cara y proporciones reales). Salen el macro de ojos y el cuerpo sin cabeza del probador; el probador queda en las fotos de la prenda.
- **Sus rasgos reales en palabras** (`_rasgos_en`): Claude mira su cara, su perfil y su cuerpo entero una vez por modelo y describe la forma de la cara, los cachetes, la mandíbula, el largo y grosor del cuello, los hombros y la contextura, sin elogios. Queda guardado; si no hay Claude, usa `desc_cara`.
- **El pedido del video de corrido va en JSON:** `references` (quién es quién), `identity_lock` (sus rasgos y su cuerpo, qué mantener y "no idealizar": cuello, cara, cintura, abdomen, piernas), `the_set`, `look`, `light`, `camera`, `timeline`, `consistency` y `forbidden`. Higgsfield recibe la guía de fotos adentro del JSON (`reference_photos`).
- **El director planea la cámara para no deformarla:** a la altura de los ojos o del pecho, nunca contrapicado (estira cuello y piernas); look de 50–85 mm, nunca gran angular cerca; sobre todo planos medios, americanos y primeros planos; como mucho UN cuerpo entero y nunca al final; los giros lentos y terminando en plano medio con la cara a cámara. La línea de tiempo la devuelve como lista JSON (`t`, `shot`, `camera`, `action`), editable en el Paso 4.

## Storyboard 2.8.0 — Ficha de dirección de fotografía para Kling

- El pedido JSON del video de corrido suma **`cinematography`**: cámara y sensor, lente (40–85 mm en ella, para no deformarla), cuadros por segundo, obturador, diafragma, ISO, foco, luz (principal, relleno, contraluz, luces del lugar y temperatura de color), color (grade y emulación de película), textura (grano, halación, piel) y cómo se mueve la cámara.
- La base depende de la cámara del reel (`CINE_BASE`): **cine** = ARRI Alexa 35 + Cooke 50/75 mm, 24 fps a 180°, luz suave a 45° con relleno y contraluz, look de copia Kodak 2383; **celular** = iPhone 16 Pro a 2x (48 mm), luz real de ventana, sin filtros, en mano.
- El director la ajusta a la idea y al lugar (campo `cinematografia` → `cine_en`, combinado con la base en `_cine_de`). En el Paso 4 se ve y se puede corregir ("🎥 Ficha de fotografía"); si el JSON está mal escrito, avisa.
- Higgsfield: el pedido en JSON viaja compacto y ya no se recorta (un JSON cortado por la mitad no se entiende).

## Storyboard 2.9.0 — Motion sobre el crudo (sin trabarlo) y planos que no parecen IA

- **Lo que fallaba:** al sumar motion, el crudo se cortaba en pedazos y pasaba de 24 a 30 cuadros por segundo (saltaba). Además, si la voz duraba más que el video, se congelaba el último cuadro (parecía trabado). Y si el director no había puesto el precio en ningún momento, no aparecía.
- **`_montar_crudo`:** el motion va ARRIBA del crudo, sin cortarlo ni cambiarle la velocidad. Queda en 1080×1920, con los mismos cuadros por segundo y el mismo largo.
  - **La voz nunca estira el video:** si no entra, se apura hasta 1,12× y en el último medio segundo se apaga.
  - **Precio asegurado** (`_asegurar_precio`): si hay precio y ningún cartel lo muestra, va en el momento donde ella presenta con la mano (o en el anteúltimo) con formato $19.800, y se ubica sobre su mano buscándola en el crudo.
  - **Que hable a cámara:** solo esos momentos pasan por el lip-sync y vuelven al mismo ritmo de cuadros.
- **La pregunta del final ahora tiene opciones:** 🏷 carteles y precio, 🎬 cartel final, 🎙️ voz en off con subtítulos (apagada por defecto, ahora sin el filtro de "aire de micrófono") y 🗣 que hable a cámara. "✨ Cambiar lo que le sumé" lo vuelve a armar desde el crudo.
- **Realismo:** el director ya no cierra con un primer plano frontal, centrado y simétrico tipo foto carnet. Las caras van algo corridas del centro, de 3/4 o girando, del pecho para arriba. Gestos espontáneos en vez de posados, sonrisa con los labios apenas abiertos (sin mostrar todos los dientes) y luz con dirección. El pedido JSON suma `realism` (piel con poros, sin filtro, asimetría natural, sin aspecto de cera) y prohíbe "ID-photo framing" y "CGI look".

## Storyboard 2.9.1 — La luz que hace real al video

- La luz pareja (sin sombras, ring light, softbox de frente) es lo que más delata a la IA. Ahora la ficha de fotografía por defecto pide UNA fuente motivada de costado (la ventana o una lámpara del lugar) a 60–90°, **sin relleno de frente** (bandera negra del lado de la sombra, relación 4:1), sombras reales bajo la nariz, el mentón y los pómulos, caída de luz en el cuarto (fondo un punto más oscuro), temperaturas mezcladas (ventana fría y lámparas cálidas), y una lista "never": ring light, softbox frontal, luz sin sombras, piel brillante, iluminación de catálogo. La versión celular pide la ventana de costado y solo el rebote natural del cuarto.
- El director recibe las mismas reglas para su ficha (`falloff` y `never` sumados a la luz) y el bloque `realism` las repite.

## Storyboard 2.9.2 — El crudo sobrevive a los reinicios

- El servicio de Railway **no tiene volumen**: cada deploy borra los archivos (crudos, videos finales, clips). Lo que está en Redis y en Drive queda.
- El pedido del video de corrido ahora se guarda en el storyboard (`corrido_pedido`). En los videos hechos antes, se lee el número de pedido de la nota (`_pedido_corrido`).
- `_asegurar_crudo`: si el crudo no está en disco, se vuelve a bajar del proveedor (Higgsfield o Kling) **sin volver a pagarlo**. Lo usan "✨ Cambiar lo que le sumé", el botón de terminar y `/crudo.mp4`.
- Si no se puede bajar, la pantalla ofrece **"⬆ Subir el crudo"** (`POST /storyboard/api/{sid}/crudo`) para usar el que quedó en Drive.
- Arreglo de fondo pendiente: sumarle un volumen a Railway (por ejemplo en `/app/data`) para que los archivos no se borren en cada deploy.

## Storyboard 2.10.0 — Lumen en el video de corrido

- En el Paso 4 (sin cuadros), junto a "🎥 Video de referencia de movimiento", está **"🧊 Armarlo en Lumen"**: se elige un proyecto de Lumen (o se crea uno) y su editor se abre en otra pestaña conectado a ese storyboard (`/lumen/editor?id=…&sb=…`).
- En el editor aparece una barra abajo: **"➡ Mandar este recorrido al Storyboard"**. Graba el recorrido de la cámara (desde 0 hasta lo que dure la escena, como mucho 30 s) y lo sube como referencia de movimiento (`/storyboard/api/{sid}/video_ref`). Kling copia ese movimiento de cámara y su ritmo, no los maniquíes.
- Al volver a la pestaña del Storyboard, se actualiza solo y se ve el recorrido que llegó. Solo por Higgsfield, como cualquier video de referencia.

## Storyboard 2.10.1 — Los carteles se ven en el servidor, y la voz se elige

- **Por qué no aparecían los carteles ni los subtítulos:** el servidor de Railway no tiene tipografías instaladas. Al montaje sobre el crudo le faltaba `fontsdir` (las fuentes de la marca en `fuentes/`) y los estilos de cartel y cierre usaban "DejaVu Sans", que no está. Ahora va `subtitles=sb.ass:fontsdir=…` y todo usa LumaModerna. Probado con fontconfig vacío (como el servidor): se ven talles, precio, cartel final y subtítulos.
- **La voz se elige al terminar:** la de su ficha, Gemini (Kore, Aoede, Leda, Zephyr) o MiniMax (la más natural; usa su clon si tiene), y cómo habla (con pausas, de corrido, un toque más joven). **▶ Escuchar** dice una frase con esa voz antes de ponerla (`POST /storyboard/api/{sid}/voz_prueba`, ~US$0,02). La voz de cada momento también respeta la elección.
- Ojo: Filmado y Reels siguen usando "DejaVu Sans" en sus carteles (`filmado.py` `_ASS_CAB`, `reels.py`); si en el servidor no se ven, es lo mismo.

## Storyboard 2.10.2 — El precio aparece siempre

- Si el director ponía el precio en el último momento, el cartel final lo tapaba y `_eventos_carteles` lo descartaba (no le quedaban 0,6 s). Y `_asegurar_precio` no lo reponía, porque "ya estaba".
- Ahora, después de armar los carteles, se revisa que el precio esté en alguno que de verdad se dibuje. Si no, va en el momento más largo del medio (ni el gancho ni el último), entrando de costado, con el formato $19.800 (`_fmt_precio`). Probado con el precio en un último momento de 3 s: aparece en el anteúltimo y también en el cartel final.

## Lumen 1.7.0 — 🪄 Pedile al mundo (editar la escena hablando, en vivo)

- En el editor de un proyecto de Lumen hay un chat abajo a la izquierda: se le pide lo que sea, escrito o **hablado** (🎙, dictado en español de Argentina que se manda solo al terminar la frase), y la escena cambia en vivo.
- `POST /lumen/api/proyectos/{pid}/editar_ia`: recibe el pedido, la escena resumida (cada cosa con su id, posición, giro, escala y recorrido; la cámara; el cielo; la duración), lo elegido y las últimas 6 vueltas del chat. Claude (esfuerzo bajo, `LUMEN_ESFUERZO_EDITAR`) devuelve `{respuesta, ops}`.
- **Operaciones:** agregar una forma (de la lista del editor), persona (con pose), modelo de la biblioteca (busca la palabra en Poly Haven y, si no está, usa la forma de respaldo), mover, borrar, color, **animar** (recorrido en el tiempo: autos que pasan, gente que camina; el giro sigue la dirección), pose (también desde un segundo), cielo, cámara (recorrido nuevo) y duración. Las operaciones desconocidas se ignoran.
- El editor las aplica todas juntas: es un solo paso para **↶ Deshacer**.
- Probado en Chromium con Claude simulado: "agregá autos que pasen y que sea de noche" sumó dos autos con recorrido, una persona y el cielo de noche; Deshacer volvió la escena a como estaba.

## Lumen 1.8.0 — 🎬 Un corto con historia (todo adentro de Lumen)

- **Crear:** en la página de Lumen, "🎬 Un corto con historia": nombre, formato, duración, la historia contada como a un director y quiénes actúan (de Personajes). `POST /lumen/api/corto/nuevo`.
- **El director** (Claude, `_SYS_DIRECTOR` en `lumen_corto.py`) la parte en ESCENAS (un lugar y un momento: la cabaña, la pick-up, la playa) y TOMAS de 3 a 10 s (prefiere 5 a 7), con continuidad: el vestuario de cada actriz por escena, la luz que avanza con la historia y cada toma arrancando donde terminó la anterior. Para cada escena arma el SET 3D (formas, modelos de la biblioteca, cada actriz como maniquí con su nombre) y para cada toma la cámara (y lo que se mueve, como la pick-up o una chica caminando).
- **Cada escena es un proyecto de Lumen** (`plan_corto`): la primera vez que se abre, el editor arma solo el set y las cámaras de todas sus tomas, con un corte entre toma y toma. Se corrige a mano o con 🪄 Pedile al mundo.
- **Filmar** (panel "🎬" abajo a la derecha del editor, `?corto=`): cada toma graba su previs 3D y la manda (`POST /lumen/api/corto/{cid}/toma/{tid}/filmar`). Kling 4.0 con referencias, por Higgsfield, recibe: la previs como `@video_1` (copiar la cámara, el encuadre y los movimientos), 2 o 3 fotos de cada actriz que aparece, y un JSON con el vestuario de esa escena, el lugar, la luz, la acción, "solo N personas" y realismo. "🎬 Filmar todas las que faltan" las hace en fila. Recuperación de lo ya pagado (`con_recuperacion` y el pedido guardado en la toma: si un reinicio borra el archivo, se vuelve a bajar sin pagar).
- **La pantalla del corto** (`/lumen/corto?id=`): escenas, tomas (con el texto que recibe Kling, editable), el estado de cada una, el motor (modelo, proveedor y calidad, solo los que aceptan referencias) y **✂️ Montar**: une las tomas en orden a 24 fps al tamaño del formato, con la música si se sube (fundido al entrar y al salir).
- Arreglo de paso: grabar un recorrido fuera de "Filmar con IA" (el botón del Storyboard y ahora el corto) se quedaba esperando: buscaba un texto de estado que no existe ahí.
- Probado en Chromium con el director y Kling simulados: se creó el corto (2 escenas, 3 tomas), se armó el set con Cami y Sol y sus movimientos, se filmaron las 3 tomas (con previs, cara y vestuario) y se montó la película.

## Fotos 2.99.1 — una línea de diagnóstico por foto en los logs

- Cada foto pedida deja en los logs de Railway `[foto] pedido: …` (motor pedido, modo, categoría, cómo copia la pose y el modelo de los ajustes) y `[foto] motor=… modelo=… refs=N rotulos=[…]` (qué modelo la hizo, cuántas referencias llevó y el rótulo de cada una). No guarda imágenes ni claves. Sirve para ver desde afuera por qué una foto no respetó la prenda.

## Fotos 2.99.2 — El inspector de la prenda (la ficha) mira mejor

- Caso real: un corpiño sin costuras con espalda deportiva. La ficha decía "herrajes del color de la prenda" (son de metal brillante y están atrás), "sin costuras laterales" (tiene una costura y un panel lateral de otra tela), "puente central alto" (es escote redondo) y mezclaba los tres colores en uno. Con esa ficha, la foto salía con otra prenda.
- **La ficha ahora la escribe Claude** cuando hay clave (`FICHA_CON_CLAUDE=0` lo apaga; `FICHA_ESFUERZO`). Se hace una vez por prenda. Si no hay clave o falla, va el analizador de Gemini como antes. La ficha queda marcada con `_inspector: "claude"`.
- **Reglas nuevas del pedido** (valen para los dos): las fotos pueden ser de cualquier lado y un detalle visto en una sola foto vale; con varios colores, el color base es el de la foto 1; herrajes con su color real (metal plateado o dorado) y dónde están; costuras y paneles de los costados; breteles de otro material; bordes al ras; un escote redondo no tiene puente; "no tiene" solo lo comprobable; y repasar cada afirmación contra las fotos antes de responder.
- Se sacó "ante la duda, elegí taza ARMADA": inventaba tazas armadas en tops blandos.
- Las fotos van al inspector a 1600 px (antes 1024, donde se perdían las argollas y las costuras) y ya no se rotulan todas como "FRENTE".
- Las fichas ya guardadas no cambian solas: hay que volver a analizar la prenda.

## Fotos 2.99.3 — La textura según la distancia

- El inspector decía "textura acanalada" en una microfibra que a simple vista es lisa (el micro-tramado solo se nota en el primer plano), y la foto salía con canales marcados. Regla nueva: la tela se describe como se ve de cuerpo entero o medio; lo que solo aparece de muy cerca se anota aparte como "micro-tramado apenas visible; a distancia normal es lisa". "Acanalado/rib/morley" queda para canales que se ven en la prenda entera.

## Fotos 2.99.4 — Nunca etiquetas

- El inspector ya no nombra etiquetas colgantes, cartones de precio, códigos de barras, precintos ni etiquetas de talle o lavado en ningún campo (ni para aclarar que no van): nombrarlas alcanza para que el modelo las dibuje. Lo de adentro (almohadilla, forro) lo describe como construcción, no como algo que se transparenta.
- Red de seguridad en el código: `_sin_etiquetas` saca cualquier frase que hable de etiquetas, tanto al armar el texto de la ficha (`ficha_to_text`) como al generar, también en fichas ya guardadas o ya cargadas en la pantalla. Se agrega siempre la línea "SIN ETIQUETAS: …" al pedido.

## Fotos 2.99.5 — 📒 Escena lista "CATÁLOGO · fondo infinito beige rosa viejo"

- Primera de la lista de Escenas listas. El mismo set para todas las prendas: estudio de fondo infinito (ciclorama sin horizonte, sin paredes, sin ventana, sin objetos) en beige tirando a rosa viejo (aprox. #E3CFC6), con sombra de contacto corta bajo los pies.
- Luz de estudio, sin ventana: fuente grande y suave a 45° + rebote blanco, fondo parejo, 5200 K, ISO 100, f/5.6, 1/200.
- Cámara Canon EOS R5 II, lente 85 mm, estilo catálogo, todo nítido, cámara a la altura del pecho y nada tapa la prenda.
- Sin poses: las elige ella. Armada para el **set de 3** (una modelo por color; arranca en negro, blanco y beige, y cada color se cambia en el panel entre 11 opciones).

## Fotos 2.99.6 — El catálogo con volúmenes geométricos

- La escena CATÁLOGO suma cuerpos geométricos lisos del mismo color del fondo (cubos, bloque bajo, escalera de 2 o 3 escalones, cilindro). En poses paradas no hay ninguno, o alguno lejos y a un costado. En poses sentadas, apoyadas o con un pie arriba de algo, ella usa siempre uno de esos volúmenes o el piso. Prohibido agregar sillas, banquetas o cualquier mueble real.

## Fotos 2.99.7 — Agregar poses sin salir del set de colores

- En el set de colores (y el set de 3 de las escenas) el bloque de poses se escondía entero, y con él "✍️ Mis poses" y "📷 Copiar toma de una foto". Para sumar una pose había que salir del set y se perdía lo cargado (fotos, análisis, modelos).
- Ahora ese bloque queda a la vista dentro del set, mostrando solo Mis poses (el listado de poses que el set no usa se esconde con `#wrap-poses.solo-mias`). La pose nueva aparece al instante en "Pose de sus fotos" de cada modelo, sin recargar.
- Probado en Chromium: en el set se ve Mis poses y no el listado; se agregó una pose sin salir del set; al volver al modo normal reaparece el listado.

## Fotos 2.99.8 — El formato elegido manda (4:5), no el de la foto copiada

- Al copiar una pose de una foto, la salida tomaba el formato de esa foto (9:16, 2:3, 3:4). Ahora sale SIEMPRE en el formato elegido en la pantalla, en la foto individual, en la grupal y en "sin guía" (`_formato_de_la_foto`). El laboratorio de copia es la excepción: sigue usando el formato de la foto, porque mide contra ella.
- El rótulo de la foto de referencia aclara que el formato lo fija el pedido y que el encuadre se adapta (misma pose, ángulo y distancia; más o menos aire), sin franjas ni bordes.

## 📖 Catálogo 1.0.0 — el catálogo digital que se hojea como un libro (menú nuevo)

- Menú aparte en `/catalogo` (pestaña "📖 Catálogo" en Fotos). Archivo: `catalogo_luma.py`.
- **Armado:** nombre, contacto, portada (foto + título + leyenda) y los productos. Cada producto tiene artículo, nombre, talles, colores y precio (los dos últimos opcionales), 3 fotos "figurita" y la foto grupal. Se guarda solo mientras se escribe; los productos se reordenan con ↑ ↓.
- **El visor** (`/catalogo/ver?id=`): formato celular 9:16, pasa las hojas con giro de libro (deslizar, tocar el borde, flechas). Con el celular parado va una página por vez: portada → figuritas → grupal → … → contratapa con el contacto. Acostado o en la compu se ve el libro abierto: figuritas a la izquierda y la grupal a la derecha.
- **La página de figuritas:** las 3 fotos pegadas con cinta y apenas giradas (con 1 o 2 fotos se acomodan solas), "Art. …", el nombre, los talles en pastillas, los colores y el precio.
- **Publicar:** crea un link `/c/{token}` que se abre sin iniciar sesión (solo lectura, solo ese catálogo; el prefijo `/c/` está abierto en `main._OPEN_PREFIXES`). "Despublicar" mata el link.
- Las fotos se suben desde el dispositivo, se achican a 1600 px y se guardan en Redis junto con el catálogo, porque el servidor no tiene disco fijo. Las que dejan de usarse se borran al guardar.
- Probado en Chromium, en celular y en pantalla ancha: armado, las tres páginas, el giro, el link público sin sesión (200), despublicado (404) y el armado sin sesión (401).

## Fotos 2.99.9 — El archivo original del motor va a Drive sin tocar

- La foto 4K no perdía calidad: la app la abría y la volvía a guardar como PNG **sin pérdida** (`optimize=True`), que comprime mejor; por eso pesaba ~9 MB en vez de ~21 MB con los mismos píxeles.
- Igual, ahora **a Drive va el archivo exacto que devolvió el motor** (mismos bytes y mismo peso) cuando la foto no se partió en paneles ni se recortó. Si se partió o se recortó, va el PNG sin pérdida de siempre.
- El "PNG master" que se baja desde la pantalla sigue siendo la copia sin pérdida y más liviana: guardar el original de 21 MB por foto en Redis (y mandarlo a la página) lo llenaría con un set de varias fotos.
- En los logs queda `[foto] salida: ANCHOxALTO px · el motor entregó N MB (formato, modo)` para comprobar el tamaño real de cada foto.

## Fotos 2.99.10 — El catálogo menos "suave"

- Las fotos del catálogo salían realistas pero lisas (piel retocada, luz pareja, fondo plano). La luz de la escena CATÁLOGO pasa de "fuente enorme + rebote" a una fuente con grilla a 45° y relación 3:1, que modela el volumen. El fondo tiene caída de luz y la sombra de ella. Diafragma f/8.
- Se pide foto SIN RETOCAR: poros, vello, lunares, pliegues de la piel, tono desparejo, cabellos sueltos, micro-contraste y grano fino, y la tela con su trama, costuras y arrugas. Sin suavizado, aerógrafo ni filtro de belleza.

## Fotos 2.99.11 — 📒 CATÁLOGO PREMIUM (estuco, luz de ventana y película)

- Escena lista nueva, primera de la lista, armada con las fotos de referencia de la usuaria: ambiente minimalista de estuco color hueso con textura, piso de cemento alisado o travertino, una vasija de cerámica envejecida (con ramas o flores secas) y bloques del mismo estuco. Cada toma en un rincón distinto del mismo ambiente.
- Luz natural de ventana de costado, con sombras reales y algún rectángulo de sol. Fotografía de película: formato medio, Kodak Portra 400, grano fino, colores cálidos apagados. Foto sin retocar (piel y tela con textura).
- Poses sentadas o apoyadas: en la pared, un bloque, el antepecho de la ventana o el piso. Sin sillas ni muebles.
- Armada para el set de 3, sin poses fijas. La del fondo infinito rosa viejo queda como segunda opción.

## Fotos 2.99.12 — 📐 Plano fijo para todo el set (manda sobre la pose)

- En el panel del set de colores hay un selector "📐 Plano de TODAS las fotos del set": como venga la pose, cintura para arriba (corpiño), hombros a cintura, corto, medio, americano, cuerpo entero, cintura para abajo, cintura a rodillas. Se recuerda entre sesiones.
- Viaja como `plano_fijo` en los params (solo en set de colores / kids). En `_do_generate`: fija `encuadre_zona`, borra el encuadre libre y pone el lente del plano (`LENTE_DE_PLANO`: 85 mm medio/arriba/corto/abajo, 135 mm los de cerca, 50 mm americano y entero).
- Con pose COPIADA de una foto: se trata como el modo manual (`_man["_zona"]`). De la referencia queda solo la postura: se apaga el encuadre medido de la foto, no va como "lienzo", y se agrega "PLANO FIJO (manda sobre la referencia)…". El laboratorio no lo usa.
- Probado con el motor simulado y pose escrita "cuerpo entero": sin plano fijo pide 50 mm; con "arriba" pide cintura para arriba y 85 mm. El camino de la pose copiada de foto no se pudo probar acá (necesita una pose guardada con su guía).

## Fotos v2.99.13 — 🎞 Acabado de película

Los motores entregan la piel lisa y un color "digital" por más que se les pida textura. El acabado se hace
DESPUÉS, sobre el archivo, así que no depende de que el motor obedezca:

- **Color grading premium**: curva en S de película, negros apenas levantados, sombras un pelo frías, medios
  dorados (la piel) y luces cremosas.
- **Micro-contraste** (dos pasadas de enfoque) y **grano fino** de luminancia, que vive en los medios.
- Tres niveles en Fotos → "🎞 Acabado de película": suave, marcado, fuerte. Queda guardado en el navegador.
- La escena **Catálogo Premium (estuco)** lo pone en "marcado" sola.
- Se aplica a lo que se descarga **y** a lo que va a Drive (PNG). No toca la prenda ni la cara.
- Suma `numpy` a `requirements.txt`. Trabaja por franjas para no comerse la memoria con una foto 4K (~5 s).

## Fotos v2.99.14 — Mis poses en el set: miniaturas y ángulo de cámara

- **Las miniaturas desaparecían** al agregar una pose (también al borrar una o al fijarle la cámara): esas
  respuestas devolvían la lista de poses sin las fotos, y el panel la pisaba. Ahora toda respuesta pasa por
  `_poses_con_guia()` y trae miniatura, maniquí y perfil.
- **El ángulo de cámara elegido al lado de la pose no se usaba en el set**: el set no lo mandaba. Ahora cada
  modelo viaja con el ángulo de la pose que tiene elegida (`camara` en la asignación → `_mk_ind_step`).
- Lo tildado y el ángulo elegido ya no se borran cuando la lista se vuelve a pintar.

## Fotos v2.99.15 — Fuera el acabado de película; el detalle se pide en el JSON

- Se sacó el "🎞 Acabado de película" (selector, grano y color grading sobre la foto, y `numpy`): no gustó.
- El pedido en JSON lleva un bloque nuevo, `nivel_de_detalle` (`DETALLE_WOW`), arriba de las instrucciones.
  No son adjetivos ("8K, hiperrealista", que el motor ignora) sino la lista de cosas físicas que tienen que
  verse al 100%: captura (formato medio 100 MP, f/5.6–f/8), piel, ojos, pelo, prenda, luz y materia, lo
  prohibido y un control final al 100%.
- La prenda no cambia: su textura la sigue mandando la ficha ("si a esta distancia se ve lisa, es lisa").
- Sólo viaja con "Prompt en JSON" tildado (viene tildado). El tope real del motor sigue siendo 4K.

## Fotos v2.99.16 — El equipo de catálogo: Phase One 150 MP y lentes cerrados a f/8

La escena Catálogo Premium pedía **película Kodak Portra 400** ("piel cálida y suave", grano, contraste moderado)
con un **85 mm a f/1.4** y fondo desenfocado: estaba pidiendo, literalmente, una foto blanda.

- Cámara nueva `phase_catalogo`: Phase One XF IQ4 150MP en trípode, RAW sin reducción de ruido.
- Lentes nuevos (Schneider Kreuznach Blue Ring, cerrados): `cat_80` (cuerpo entero), `cat_110` (medio /
  americano), `cat_150` (torso), `cat_macro_120` a f/11 (detalle). Exposición fija: ISO 50, trípode.
- Las dos escenas de catálogo usan ese equipo; la Premium ya no pide película ni grano y el fondo va nítido.
- El **plano fijo del set** (`LENTE_DE_PLANO`) usa estos lentes en vez del 85 f/1.4 y el 135 f/2.
- `DETALLE_WOW` quedó alineado (150 MP, f/8).

## Fotos v2.99.17 — Escena nueva: Catálogo · estudio tonal con luz dura

`catalogo_estudio_tonal`, primera de la lista. La de estuco no ayudaba al detalle: todo del mismo tono y luz blanda.

- Fondo de papel sin fin TOPO / gris cálido medio (~#9A8F86): más oscuro que la piel y las prendas claras, más
  claro que las negras. Sirve igual para todos los colores del set.
- UNA luz dura de costado (flash con reflector, sin relleno, 4:1): rasante, saca el poro y el hilo; su sombra
  cae nítida sobre el fondo.
- Mismo armado que la del fondo infinito: set de 3, poses a elección, apoyos = cubos/escalones del color del fondo.
- Equipo de catálogo: Phase One 150 MP, 110 mm a f/8 (el plano fijo del set cambia el lente solo).

## Catálogo v1.1.0 — Hojas 4:5, cuatro estilos de página y tipografía nueva

- **Todas las hojas en 4:5**, igual que las fotos: la portada y la grupal entran enteras, sin recorte.
- **Estilo por producto** (página izquierda): figuritas pegadas, editorial (1 grande + 2 chicas), trío (3 en
  fila) o foto a página entera con los datos en una banda. Un producto nuevo hereda el estilo del anterior.
- **Tipografía**: Cormorant Garamond para nombres y precio, Montserrat fina y espaciada para rótulos (en línea
  con el logo). Papel marfil y tinta negra; talles en cajitas rectas; se fue la letra manuscrita del precio.
- **Portada**: si la foto ya trae el logo, título y leyenda vacíos = nada escrito encima. Letras blancas o negras.

## Catálogo v1.1.1 — Figuritas más grandes, grupal sin leyenda

- Las figuritas ocupan casi toda la página (se pisan más entre sí, como un collage).
- La foto grupal va limpia: sin el rótulo de artículo y nombre, que ya está en la página de al lado.

## Catálogo v1.2.0 — El papel de cada página es el fondo de sus fotos

- La página de cada producto toma sola el color del fondo de su primera foto (se mide en los bordes, con la
  mediana), así las figuritas quedan sobre el mismo fondo que las imágenes. Si el fondo es oscuro, las letras
  pasan a blanco.
- En el armado: "Fondo de las páginas" → automático (por defecto), papel marfil, o un color elegido a mano.

## Catálogo v1.2.1 — Título más chico, figuritas más grandes

- El nombre del producto va más chico y en dos renglones como mucho. Si tiene comas, lo de adelante de la
  primera coma es el título y el resto pasa a un renglón chico de detalle.
- Con el título ocupando menos, las figuritas ganan ese lugar.

## Catálogo v1.2.2 — Grano fuerte de película en el papel

- El fondo de las páginas de producto y de la hoja final lleva grano de película marcado (ruido generado en el
  navegador, sin imágenes). Las fotos van arriba, limpias: el grano es sólo del papel.
- No aplica al estilo de foto a página entera ni a la portada ni a la grupal, que son foto pura.

## Catálogo v1.3.0 — ✏️ Acomodar la página a mano

En "👁 Ver y acomodar el catálogo", parada en la página de un producto: **✏️ Acomodar esta página**.

- Se arrastra el título, el bloque de talles y cada foto; el punto dorado cambia el tamaño; botones para
  letra/foto −/+, girar, traer al frente, deshacer el acomodo y ✓ Listo (guarda).
- Arranca desde lo que se ve (mide dónde quedó cada cosa), así sólo hay que corregir lo que tapa.
- Se guarda por producto (`lay`, en fracciones de la página: se ve igual en celular, tablet y en el link
  público). `POST /catalogo/api/{cid}/lay`. No aplica al estilo de foto a página entera.
- El grano del papel ahora se dibuja punto por punto: mismo tamaño en cualquier pantalla (antes salía grueso
  como granito en algunas).

## Catálogo v1.4.0 — El fondo de cada página también se edita

En ✏️ Acomodar esta página → **🎨 Fondo**: color (selector libre o seis muestras), "Como las fotos" (vuelve al
automático) y una barra de **grano** de 0 a 100. Se ve en vivo y se guarda con el acomodo de esa página
(`lay.bg = {c, g}`). Con un color oscuro las letras pasan solas a blanco.

## Catálogo v1.5.0 — Fondo propio por página

En ✏️ Acomodar esta página → 🎨 Fondo → **📷 Subir mi fondo**: una imagen propia cubre toda la página (el grano
se sigue regulando con la barra). Se mide si es clara u oscura para el color de las letras. Elegir un color o
"Como las fotos" la saca. Se guarda en `lay.bg.img` y cuenta como foto usada del catálogo (no se borra).

## Catálogo v1.5.1 — Filete blanco en las hojas

Cada hoja (portada, producto, grupal y final) lleva un borde blanco fino. En pantallas de baja resolución el
grano del papel va más suave para que no tape las letras chicas.

## Catálogo v1.5.2 — El filete blanco, más ancho en el centro

Con el libro abierto, el borde blanco del lado del lomo (entre las dos hojas) va un poco más ancho que el de afuera.

## Catálogo v1.5.3 — El borde del centro, igual que el de afuera

Con el libro abierto se juntan los bordes de las dos hojas y el centro quedaba doble. Ahora cada hoja lleva la
mitad del lado del lomo, así el centro mide lo mismo que el borde de afuera.

## Fotos v2.99.18 — Bloqueos IMAGE_SAFETY: el pedido de detalle ya no nombra zonas del cuerpo

Después de sumar `DETALLE_WOW` y la escena de estudio tonal empezaron a bloquearse tomas de ropa interior por
el filtro de la imagen. Esos textos nombraban pecho, abdomen, muslos, axila, "bajo el busto", "entre la prenda
y la piel" y "elásticos que aprietan la piel". Se pide el mismo detalle (poros, vello fino, hilo, costuras) sin
esas zonas: cara, manos, antebrazos y la tela.

## Catálogo v1.6.0 — ⬇ PDF

Botón **⬇ PDF** en el visor (también en el link público). Abre el catálogo con todas las hojas una debajo de la
otra, cada una en su página de 200 × 250 mm (4:5), espera a que carguen las fotos y la letra y abre "Imprimir"
del navegador, donde se elige **Guardar como PDF**. Sale tal cual se ve: acomodo a mano, fondos, grano y borde.
No hay nada en el servidor: lo arma el navegador (`?pdf=1`).

## Fotos v2.99.19 — "No vino imagen (MAX_TOKENS)": se reintenta solo

`MAX_TOKENS` es el motor escribiendo texto hasta agotar su cupo de salida, sin llegar a hacer la foto. No es
un bloqueo. Ahora se repite una vez pidiéndole sólo la imagen (`responseModalities: ["IMAGE"]`); si vuelve a
pasar, el mensaje lo dice claro en vez del código crudo.

## Fotos v2.99.20 — Al motor se le pide sólo la imagen

Se pedía texto + imagen porque los primeros modelos de imagen de Google lo exigían. Ahora va sólo imagen: el
motor no puede quedarse escribiendo (MAX_TOKENS). Si un modelo responde 400 a eso, se repite con texto + imagen
como antes, y queda anotado en el log (`[gemini] … respondió 400 pidiendo sólo imagen`).

## Catálogo v1.7.0 — Fondo para todo, grupal intercalada y acomodo con IA

- **Imagen de fondo de todas las páginas** (armado, arriba): una imagen subida va de fondo en todas las páginas
  de producto y en la hoja final. Gana sobre el color; el fondo propio de una página (✏️ Acomodar → 🎨 Fondo)
  gana sobre este. `fondo_img` / `fondo_osc`.
- **Grupal intercalada** (tilde, viene prendido): en un producto la grupal va a la derecha y en el siguiente a la
  izquierda. `intercalar`.
- **🤖 Acomodar todo el catálogo con IA**: pasa todas las páginas a figuritas. Por cada producto, la IA mira sus
  fotos y elige una plantilla de collage (`PLANTILLAS`: escalera, protagonista izquierda/derecha, fila, par,
  sola) y qué foto va en cada lugar, sin tapar caras ni la prenda y sin repetir la plantilla de la página
  anterior. Si la IA no está o falla en una página, esa página rota de plantilla. Conserva los fondos por página
  y pisa el acomodo a mano. `POST /catalogo/api/{cid}/acomodar_ia`. Después se puede retocar a mano.

## Catálogo v1.8.0 — Hojas 9:16 y sin borde blanco

- Se sacó el filete blanco de las hojas.
- **Formato de las hojas** (armado, arriba): 9:16 (pantalla completa del celular; es el nuevo de siempre) o 4:5.
- En 9:16 las fotos siguen siendo 4:5, así que no se recortan: la grupal va entera a lo ancho sobre el papel de
  ese producto, y la portada entera sobre su propia versión desenfocada.
- Plantillas de figuritas propias de 9:16 para el acomodo con IA (zigzag, protagonista arriba/abajo, par, sola).
- Un acomodo hecho en 4:5 se convierte solo (título arriba, talles abajo, fotos centradas); conviene volver a
  pasar "🤖 Acomodar todo con IA" para que use las plantillas de 9:16, con las fotos más grandes.
- El PDF sale en 180 × 320 mm. El botón "◀ Editar" pasó a la barra de abajo.

## Catálogo v1.8.1 — Vuelve a 4:5 y se arregla el fondo para todas las páginas

- **El armado no guardaba** el fondo, la imagen de fondo, el intercalado ni el formato: `guardar()` no los mandaba.
  Peor: al guardar, el servidor veía la imagen de fondo como "no usada" y la borraba. Ahora viajan los cinco.
- **4:5 vuelve a ser el formato de las hojas** (9:16 queda en el selector). Un acomodo hecho para 9:16 no entra en
  4:5: esa página vuelve al armado automático, conservando su fondo, hasta acomodarla de nuevo.
- Probado de punta a punta en el armado real: subir el fondo con el botón, cambiar papel/intercalado/formato,
  editar un texto sin perder el fondo, acomodar todo y ver el fondo en el visor.

## Catálogo v1.9.0 — 💲 Lista de precios

Sale sola de los productos del catálogo: artículo, nombre (con su detalle), talles, colores y un precio.

- Armado → **💲 Lista de precios** (`/catalogo/precios?id=`). Con sesión, los cuadros dorados se editan ahí
  mismo y se guardan solos: cada precio (Enter pasa al siguiente), el nombre de la marca, la vigencia y la nota
  de condiciones. `POST /catalogo/api/{cid}/precio` cambia un solo precio; la cabecera va en `lista`.
- Link público de sólo lectura: `/c/{token}/precios` (el mismo token del catálogo publicado), con botón al catálogo.
- **⬇ PDF** en A4. En el celular los talles y colores bajan debajo del nombre.

## Catálogo v1.10.0 — Lista de precios: logo y líneas con título

- **Logo** en la cabecera: botón "🖼 Subir el logo" en la lista. Se le recorta solo el margen vacío y el blanco
  se funde con el papel. Reemplaza al nombre escrito. `lista.logo`.
- **Líneas**: los artículos se agrupan por la centena de su número (610 → Línea 600) y, aparte, todo lo que se
  llame "Conjunto…". Títulos de fábrica: Línea 600 · Seamless, 700 · Morley, 800 · Modeladora, 900 · Segunda
  piel y Conjuntos; cualquiera se cambia escribiendo encima (`lista.titulos`). Lo que no tiene número va a
  "Otros artículos".

## Catálogo v1.10.1 — Lista de precios: el PDF sale limpio

Al guardar como PDF salía la barra negra de botones (un estilo puesto por código le ganaba a la regla de
impresión) y los textos de ejemplo de los campos vacíos. Ahora no se imprimen la barra, ni los campos sin
completar, ni el cuadro de la nota (va su texto). El título de una línea no queda solo al pie de la hoja.

## Catálogo v1.10.2 — Lista de precios: fuera los textos de ejemplo

Los campos vacíos de vigencia y condiciones mostraban un ejemplo ("ej: Temporada 2027…") que parecía un texto
ya escrito y no se podía borrar. Ahora dicen "+ tocá acá para escribir…", y si quedan vacíos no salen en el
link público ni en el PDF.

## Catálogo v1.10.3 — Lista de precios: cada línea entera en su hoja

En el PDF una línea ya no se parte entre dos hojas: si no entra en lo que queda, pasa completa a la siguiente
(salvo que sola ocupe más de una hoja). Cada línea es su propio bloque de la tabla (`tbody.grupo`).

## Catálogo v1.10.4 — Lista de precios: margen arriba y abajo en todas las hojas

En el PDF, de la segunda hoja en adelante el contenido arrancaba pegado al borde. Ahora todas las hojas tienen
aire arriba y abajo: lo llevan el encabezado y el pie de la tabla, que se repiten en cada hoja.

## Catálogo v1.10.5 — Lista de precios: los recuadros de color se quedan

- Los recuadros dorados de los precios y de los títulos de línea ya no se borran al imprimir: salen en el PDF y
  en el link público (sin la línea punteada, que sólo marca "editable" en el armado).
- Más aire debajo del renglón "Art. · Producto · …" y entre el número de artículo y el nombre.

## Fotos v2.99.21 — Nenas/nenes: grupal a la vista, ficha completa y pose por chico

El pack de nenas/nenes arrancaba en "Las prendas solas", y ahí no hay grupal de chicos ni ficha por chico: parecía
que no se podía. Ahora:

- Arranca en **"Con nenes/nenas (foto grupal + una de cada uno)"**. "Prendas solas" queda como segunda opción.
- **Foto grupal**: campo para decir qué hacen juntos (`grupal_indicacion`).
- **Ficha de cada nene/nena**: se suman contextura, tono de piel y peinado a lo que ya había (nena/nene, edad,
  etnia, pelo, ojos, altura, detalle). `kids_contextura`, `kids_piel`, `cuerpo_peinado`.
- **Pose individual por chico**: una del listado de poses de chicos, o escrita a mano (gana la escrita).
  Con chicos no se copia la pose de una foto: nunca viaja una foto real de referencia.

## Fotos v2.99.22 — Nenas/nenes: copiar la pose de una foto, también en el set

En la foto suelta ya se podía copiar una pose con chicos; en el pack no había dónde elegirla. Ahora cada ficha de
nene/nena y la foto grupal tienen el selector de "Mis poses" (las copiadas de una foto). Orden: pose de mis fotos
> pose escrita > pose del listado. Con chicos al motor le viaja sólo la descripción y el maniquí dibujado de la
pose; la foto original nunca (eso no cambió).

## Catálogo v1.11.0 — Lista de precios: ajuste en % de toda la lista

Campo "Ajuste de toda la lista" (por ejemplo 5 = +5%, −10 = descuento). Los precios cargados no se tocan: la
lista muestra cada uno con el ajuste, escrito con el mismo formato ($26,520.00 → $27,846.00). Se ve en la
flecha al lado de cada precio (armado), en el link público y en el PDF. `lista.ajuste`. Las páginas del
catálogo siguen mostrando el precio cargado.

## Catálogo v1.12.0 — Aumentar o bajar todos los precios por porcentaje

En la lista de precios: "Cambiar todos los precios: [ % ] [redondeo] ⬆ Aumentar · ⬇ Bajar · ↩ Deshacer".
Cambia los precios CARGADOS (lista y catálogo), conservando el formato de cada uno; redondeo opcional a $10,
$100 o $1.000. Guarda cómo estaban para deshacer el último cambio. `POST /catalogo/api/{cid}/precios_pct`.
Reemplaza al "ajuste" que sólo se veía (si una lista lo tenía, se sigue aplicando y ofrece quitarlo).

## Fotos v2.99.23 — Los bloqueos quedan anotados con su motivo

Cada bloqueo del motor deja una línea en el log: `[foto] BLOQUEADA · motivo=… · pedido en JSON|texto · N imágenes`.
Antes sólo se veía que la toma no salía; no se podía saber si era el pedido o la imagen, ni en qué formato iba.

## Fotos v2.99.24 — El reintento de una pose bloqueada respeta el JSON, y el error dice que fueron dos intentos

Cuando el motor bloquea una pose escrita o copiada, la app reintenta sola la versión "de catálogo" sin la foto de
referencia. Ese reintento iba siempre en texto: con "Prompt en JSON" tildado, el diagnóstico mostraba un pedido en
texto y parecía que el JSON no se usaba. Ahora el reintento va en el formato elegido, y si se bloquean los dos el
mensaje lo dice y trae el motivo de cada uno.

## Fotos v2.99.25 — El JSON vuelve a ser el de antes; el bloque de detalle queda opcional

El bloque `nivel_de_detalle` (poros, vello, hilo…) se había sumado al JSON el 18/11. Ella reporta que antes, con
JSON, no se le bloqueaba. Se saca del JSON por defecto y queda como tilde aparte, apagado: "🔬 Detalle máximo".

## Fotos v2.99.26 — IMAGE_OTHER no es el filtro de contenido: se reintenta

`IMAGE_OTHER` / `OTHER` se trataba igual que `IMAGE_SAFETY`. No es lo mismo: es el motor que no entrega la imagen
sin dar motivo. Ahora se repite una vez pidiendo texto + imagen (como antes del 19/11) y el mensaje ya no dice
"bloqueó por su filtro". Queda anotado en el log.

## Fotos v2.99.27 — IMAGE_OTHER: reintento sin las fotos extra del personaje

Se sacó el reintento "texto + imagen" de la v2.99.26 (era una suposición equivocada). Lo que muestran los
registros: del 24/11 al 4/12, las 7 tomas que fallaron con este patrón llevaban las 4 fotos extra del personaje
(Cara HD, ojos macro, perfil, cuerpo entero); las tomas con el avatar solo o sin avatar salieron. Ante
IMAGE_OTHER, la toma se repite una vez sin esas fotos extra (queda la foto principal del avatar), mismo pedido.

## Fotos v2.99.28 — Fuera el reintento sin fotos extra del personaje

La prueba real lo descartó: 4 tomas se repitieron sin las fotos extra (avatar + producto solamente) y volvieron a
dar IMAGE_OTHER. Se quita ese reintento (eran llamadas pagas de más). Queda el registro de cada bloqueo.

## Fotos v2.99.29 — Varias estampas juntas (`estampas_luma.py`)

En Generar, abajo de la foto de la prenda: **📦 Cargar varias estampas juntas**. Se sube UN archivo (un .zip con
todas las fotos, o varias fotos elegidas a la vez) y aparecen en una grilla con miniatura y nombre.

- Tocar una la pone en la zona de la prenda por el mismo camino que elegirla a mano (reemplaza lo que había y
  arranca con etiquetas y ficha en cero). Los prompts y la generación no cambian.
- Quedan guardadas 30 días en la cuenta: siguen ahí al recargar la página y desde otro dispositivo.
- Cada foto es una estampa y lleva el nombre del archivo. Se guarda tal cual, sin recomprimir. Si se sube dos
  veces la misma, no se duplica. Lo que no entra se avisa con el motivo.
- Topes: 60 estampas, 120 MB por archivo, 25 MB por foto; JPG, PNG o WebP.
- No llama a ningún modelo: cargar y elegir no cuesta nada.

## Prospectos v1.0.0 — a quién ofrecerle el catálogo (`/prospectos`)

Módulo nuevo `prospectos_luma.py`, pestaña "📇 Prospectos". Lista de locales, revendedoras y distribuidores
(nombre, ciudad, provincia, WhatsApp, Instagram, tipo, estado, nota), guardada en Redis por cuenta.

- Se cargan de a uno o pegando una lista entera; no repite teléfono ni Instagram. Los teléfonos argentinos se
  normalizan al formato de WhatsApp (0351 15 555-1234 → 5493515551234).
- Cada contacto tiene un botón que abre WhatsApp con el mensaje ya escrito (`{nombre}`, `{ciudad}`, `{catalogo}`,
  `{precios}`) y, al tocarlo, queda como "ya le escribí". **La app no envía nada sola**: sale del teléfono de ella.
- Toma solo el link del catálogo publicado más reciente. Filtros por estado, provincia y búsqueda.

## Prospectos v1.1.0 — Buscar locales en el mapa

Botón "Buscar en toda la Argentina": el servidor consulta el mapa abierto (OpenStreetMap, Overpass) provincia por
provincia y trae los locales de lencería y corsetería con lo que tengan cargado (teléfono, Instagram, dirección).
Muestra cuántos encontró y cuántos tienen contacto; no suma nada hasta que ella toca "Sumar". No repite los que
ya están. Lo encontrado queda en memoria (se pierde con un reinicio; la lista ya sumada no). Un teléfono que en el
mapa figura como fijo se anota en la nota, porque puede no tener WhatsApp.

## Catálogo v1.13.0 — Nota de pedido / remito con precios

Pantalla nueva `/catalogo/pedido?id=` (botón "🧾 Nota de pedido" en el editor y en la lista de precios) y su link
público `/c/{token}/pedido`. Trae los artículos del catálogo con su precio, agrupados por línea; se cargan
cantidades (y talles/colores por renglón) y calcula subtotales, unidades, descuento % y total.

- Arriba se elige el tipo: Nota de pedido, Remito (suma las firmas "Entregó / Recibí conforme") o Presupuesto.
- Datos del cliente, N°, fecha, envío, forma de pago y observaciones. Con sesión, el precio unitario se puede
  cambiar para ese pedido sin tocar el catálogo.
- "PDF" imprime sólo los renglones con cantidad; "WhatsApp" arma el pedido en texto.
- No guarda nada en el servidor: el borrador queda en el navegador de quien lo llena. Con el link público, el
  cliente arma su pedido y lo manda.

## Catálogo v1.13.1 — Logo en la nota de pedido

La nota de pedido muestra el logo (el mismo de la lista de precios) y, con sesión, tiene su botón para subirlo,
cambiarlo o quitarlo ahí mismo. Vale también para el link público y el PDF.

## Catálogo v1.14.0 — Stock y pedidos confirmados

Pantalla nueva `/catalogo/stock?id=` (botón "📦 Stock y pedidos" en el editor y en la nota de pedido).

- **Entró**: la cantidad total que llegó de cada artículo (el pedido a fábrica), por artículo. Se guarda sola.
- **Confirmar pedido** (en la nota de pedido, sólo con sesión): guarda el pedido en el servidor y descuenta sus
  cantidades. Si no alcanza el stock avisa antes y deja confirmar igual. Volver a confirmar el mismo pedido lo
  actualiza, no descuenta dos veces. Numera solo (0001, 0002…) si el N° está vacío.
- **Queda** = entró − pedidos confirmados, por artículo y en total, con color (verde, naranja cuando queda poco,
  rojo en cero o negativo). La nota de pedido muestra "Quedan N" en cada artículo mientras se carga.
- Lista de pedidos confirmados (cliente, fecha, unidades, total, detalle) con "Anular", que devuelve el stock.
- Se guarda en Redis en una clave aparte (`catalogo:{id}:stock`), por id de producto: editar o reordenar el
  catálogo no lo pisa. El link público no ve stock ni puede confirmar.

## Catálogo v1.15.0 — Stock en docenas y en bultos

En "Stock y pedidos", al lado de "Queda" van dos columnas: **en docenas** ("5 doc + 10 u") y **en bultos**
("2 bultos + 15 doc"). El bulto es de 50, y de 100 en los artículos cuyo nombre dice colaless, vedetina o short;
se cambia por artículo en la casilla "Bulto de" y queda guardado. Abajo se elige si el bulto se cuenta en docenas
(por defecto) o en unidades. El total suma docenas y bultos.

## Catálogo v1.15.1 — Todo en docenas

Corrección: el stock y los pedidos van en DOCENAS, no en unidades. "Entró", "En pedidos" y "Queda" son docenas;
"En bultos" divide por el bulto (50 docenas; 100 en colaless, vedetinas y short). En la nota de pedido la cantidad
es en docenas y el precio es por docena (subtotal = docenas × precio). Se quitó la columna "en docenas" y el
selector docenas/unidades. Los números ya cargados no cambian: sólo cambia cómo se leen.

## Cabeza 3D v1.0.0 — La cabeza de un personaje en 3D (`cabeza3d_luma.py`)

Página `/cabeza3d?pj=<id>` (botón en Personajes → Ficha, abajo de Cara HD). Tres pasos:

1. **Fotos de referencia**: frente, 3/4, los dos perfiles y la nuca, con el pelo tirante, sin aros, cara neutra y
   luz pareja. Se suben o se hacen con IA desde el retrato aprobado (la de frente primero; las otras la miran).
2. **Hacer la cabeza**: Rodin 2.5 por fal (`FAL_CABEZA3D_MODEL`), US$0,40, o US$1,20 con texturas 4K. El pedido
   queda anotado: si el servidor se reinicia, retoma el mismo, no paga otro. Se puede importar un .glb de otro lado.
3. **Verla**: cinco cámaras iguales a las fotos, comparar al lado de la foto, tres luces, sin textura, bajar .glb.

El .glb va al disco y a Redis en trozos (hasta 60 MB), y a Drive si está conectado. Máximo 4 cabezas por personaje.
Si fal rechaza el formato del pedido (422) prueba con el otro nombre del campo; un pedido aceptado nunca se repite.

## Cabeza 3D v1.0.1 — Que diga la verdad mientras espera

Si fal contesta con error al consultar el pedido, se ve en la pantalla y queda en el log (antes seguía diciendo
"Esculpiendo"). Un minuto seguido así lo corta con el motivo, y "Volver a buscarla" retoma el mismo pedido sin pagar.

## Cabeza 3D v1.1.0 — Piel de verdad y "Convertirla en foto real"

- **Visor**: la luz ahora es una ventana grande (siete luces, sombras blandas), la piel deja pasar luz (el rojo se
  corre y mira la forma suave) y el relieve del mapa baja al 25 % (control "Relieve de la piel"): las pecas dejan de
  parecer pozos. Sin metal, con brillo mínimo acotado y revelado AgX en vez de ACES.
- **Foto real**: el botón manda la vista del visor (ángulo, encuadre, luz) como guía y las fotos de referencia como
  identidad; se genera a 4K. En la página quedan las últimas 12 (a 3072 px) y a Drive, si está conectado, va la original. Se le puede pedir pelo, ropa o fondo.

## Cabeza 3D v1.1.1 — "Copiar link"

- Al lado de "Bajar .glb": copia el link del original en fal, para trabajar la cabeza afuera sin subir 80 MB. Quien
  tenga ese link puede bajar el modelo. Las importadas no tienen.

## Cabeza 3D v1.2.0 — Cabezas terminadas en Blender

- El visor reconoce por el nombre del material las partes que no son piel (`ojo`, `lagrimal`, `pelo`, `pestana`,
  `ceja`) y las deja como vienen: el ojo refleja la ventana y el pelo no se ilumina como piel. El material `piel` trae
  el relieve ya corregido: con el control en 25 se ve tal cual.
