# Doble Llave

Juegos de rol para dos, para encender una noche (o una tarde) poco a poco. Tres ambientaciones (*La última noche de Carnaval*, *El Bosque del Velo* y *La puerta de enfrente*), cada una con cinco modos: **Con prohibiciones**, **Encender poco a poco**, **Sin rodeos**, **Con guion** y **A flor de piel**, el más suave: caricias por todo el cuerpo menos los genitales, sin penetración y sin buscar el orgasmo. Cada escena trae su música, dentro de la app.

Y tres juegos aparte:

- **Una escapada de verdad**, para un viaje real: sin personajes, con propuestas que llegan solas desde que salís de casa hasta la alcoba. Está pensado para la app de Android, que avisa aunque el móvil esté bloqueado, y se puede jugar con un móvil o con dos.
- **La primera cita**, para una primera cita de verdad o para jugar a que lo es: preguntas que suben, una lista secreta de lo que os gusta a la vez y un final que solo propone eso. Pensada para dos móviles, se juega igual con uno.
- **La tercera llave**, para tres personas: una versión para ir calentando, otra sin rodeos y otra a flor de piel, y cada cual decide en secreto hasta dónde quiere llegar con cada una de las otras dos.

La escapada y la cita también se pueden jugar a flor de piel: se elige en su preparación.

El mismo juego existe de cuatro formas, todas sacadas de los mismos datos:

| Forma | Dónde está | Para qué |
|---|---|---|
| Un solo archivo HTML | `doble-llave.html` | Abrirlo en cualquier navegador, sin instalar nada. |
| Web instalable (PWA) | `web/` | Publicarla en una URL; en Android se instala como una app y funciona sin conexión. |
| App de Android (APK) | `app-android/` | La misma web dentro de una app: botón Atrás, pantalla encendida mientras hay cartas, compartir nativo y los avisos de la escapada. |
| Cuadernos para imprimir | `salida/*.pdf` | Jugar sin pantallas: reglas, cartas recortables, sobres, fichas. Uno por ambientación con sus cinco modos (unas 100 páginas: se imprime solo el que se vaya a jugar). La escapada, la cita y el trío no tienen versión impresa: dependen de la app (los avisos, la lista que se cruza, los límites de cada par). |

## Los cinco modos

| Modo | Cómo se juega |
|---|---|
| **Con prohibiciones** | Por turnos. Cada escena prohíbe algo; romperlo está permitido, pero cuesta una ficha, que se cobra al final como un favor. |
| **Encender poco a poco** | En cada turno una persona recibe y elige la temperatura, Seda o Brasa; la otra lee la carta en silencio. Pensado para el deseo que llega cuando ya se está disfrutando. |
| **Sin rodeos** | Por turnos, y el más explícito: las cartas llaman a las cosas por su nombre y sugieren más (también la penetración, siempre «si queréis» y al ritmo de quien recibe), sin palabras soeces, sin anatomía con género y sin instrucciones de dónde ni cómo. Cada escena pone una condición en vez de una prohibición (la ropa que cae no vuelve) y las fichas sirven para pedir más. |
| **Con guion** | Más rol que cartas. Cada escena trae una situación, un papel secreto para cada persona (qué quiere su personaje, qué sabe y qué esconde) y un mazo de giros que empujan la historia y la temperatura. Los papeles se reparten al azar al empezar y se mantienen toda la noche; la historia es la misma de la ambientación, contada desde dentro: en Carnaval, una noche que quedó a medias hace un año; en el Bosque, un trato con las hadas que vence esta noche; en la tarde de lluvia, unas llaves que nunca se perdieron. |
| **A flor de piel** | Como Encender (quien recibe elige Seda o Brasa), pero al revés que Sin rodeos: todo el cuerpo menos los genitales, de principio a fin. Sin penetración y sin buscar el orgasmo, para disfrutar de la piel sin meta y dejar que el deseo crezca. |

En los cuatro modos con cartas, cada escena con mazo trae además dos **giros de la historia** («Un giro de la historia»): algo que pasa y un gesto para jugarlo en personaje. Son opcionales: quien quiera ir solo a las cartas, los deja pasar.

Los NO tienen tres etiquetas nuevas, **Juguetes**, **Tocarse** y **Al borde**, que solo aparecen si alguna carta de la partida las usa. Si lo marcado deja una escena con menos de tres cartas (la Venda en la tercera escena, o Desnudez y Zonas íntimas en Sin rodeos), la app lo avisa antes de empezar.

### A flor de piel

La regla de la noche no cambia en ningún momento: los genitales se quedan fuera del juego. Lo demás se va abriendo escena a escena, y cada sala dice qué se toca: primero las manos, la cara, el cuello y el pelo, con lo demás por encima de la ropa; después los hombros, los brazos, la espalda y los pies, y la ropa que estorbe puede caer; en la tercera sala y en el final, todo el cuerpo menos los genitales, con aceite si queréis. Brasa no quiere decir acercarse: quiere decir más piel, más presión, más besos.

- Las cartas son propias de este modo (`cartas/<ambientación>-piel.json`): Carnaval para los relojes en la Sala de Terciopelo, la Logia de la Luna y el Gabinete de los Aceites; el Bosque, la noche del rocío, en el Claro de las Luciérnagas, el Arroyo Tibio y el Lecho de Musgo; la tarde de lluvia, en el sofá, el baño y el apagón. Las fichas paran el reloj (que lo que pasa dure una canción más): Perlas, Vilanos y Ratitos.
- Los NO no ofrecen Zonas íntimas, Juguetes, Tocarse ni Al borde: el modo ya los deja fuera. El oráculo trae sus propios deseos y quita los que no caben; lo que enciende a cada cual sale en su versión a flor de piel.
- La última escena mantiene la regla hasta el amanecer. El deseo que se queda encendido no es una deuda: es parte del juego.

## La puerta de enfrente

La ambientación cotidiana: una tarde, no una noche, y en vuestra casa tal como es. Un sábado de lluvia, alguien del rellano se queda sin llaves y llama a la puerta de enfrente; la cerrajería no llega hasta las siete. Se juega con papeles (no jugáis como sois, sino como gente del edificio: «la bici del portal», «el turno de noche»…), sin disfraces ni nada raro: una toalla, café, una manta, una vela para el apagón. Escribe las cartas «el edificio».

| | Con prohibiciones | Encender poco a poco | Sin rodeos | Con guion | A flor de piel |
|---|---|---|---|---|---|
| El rellano | No os toquéis | La mirada y la palabra | Solo se habla, y claro | No os toquéis | Solo las manos y la palabra |
| I | La cocina | La cocina | La entrada | La cocina | El sofá |
| II | El salón | El baño | El sofá | El salón | El baño |
| III | El apagón | El apagón | La ducha | El apagón | El apagón |
| IV | El dormitorio | El dormitorio | El dormitorio | El dormitorio | El dormitorio |

Las fichas son Favores (con prohibiciones y con guion), Antojos (encender), Vales (sin rodeos) y Ratitos (a flor de piel); el oráculo, «las notas de la nevera». Tiene su cuaderno para imprimir, como las otras dos.

## La música

Cada escena suena con una o dos listas elegidas para ella (barroco y clavecín en Venecia, arpa y folk en el Bosque, radio de cocina, soul lento y jazz de madrugada en la tarde de lluvia…): 55 pistas de **Kevin MacLeod** ([incompetech.com](https://incompetech.com)), con licencia [Creative Commons Atribución 4.0](https://creativecommons.org/licenses/by/4.0/). Los créditos de cada pista están en la app: Ayuda → Créditos de la música.

- Antes de empezar se elige con música o sin ella, y se puede pausar o saltar en cualquier momento. «Rojo» la para.
- Las escenas con cartas duran lo que su música: cuando se cumple el tiempo de la escena, la música termina al acabar la canción que suena. Las cartas que dicen «durante una canción» tienen un botón para empezar una desde el principio.
- La lista está en `musica/catalogo.json`. Los archivos no van en el repositorio: `node herramientas/musica.mjs` los descarga de incompetech.com una sola vez, iguala el volumen y los comprime a Opus (unos 65 MB en total) en `musica/salida/`. Necesita ffmpeg. Los flujos de GitHub Actions lo hacen solos y lo guardan en caché.
- La APK lleva la música dentro y funciona sin conexión. La web instalable la carga de la red (sin conexión, sin música). El HTML suelto no la lleva: cada escena sigue diciendo qué tipo de música poner, igual que el PDF.

## La escapada

Se elige la estación (primavera, verano, otoño o invierno) y dónde se duerme (hotel u hostal en un pueblo, furgoneta camperizada o acampada): 12 combinaciones, cada una con sus propuestas, sus cartas para perderse (12 o 13) y su alcoba (16 o 17). Las propuestas se componen por capas: comunes, de la estación, del alojamiento y de la combinación.

El juego va por fases, y en cuál estáis lo marcáis en la app:

| Fase | Qué pasa |
|---|---|
| El viaje | Propuestas tranquilas, cada 20 a 35 minutos. Las lee en voz alta quien no conduce; si nadie conduce (tren, autobús), por turnos. |
| La llegada | Más a menudo y un poco más subidas. Son personales: llegan casi a la vez una «Para Alex» y otra «Para Sam», o una para compartir, y cada cual mira solo la suya. |
| Explorar (opcional) | Cada persona tiene un reto secreto con cuenta atrás. Si se cumple, si caduca, o si la pareja pide algo más suave o dice que no, llega otro. Lo rechazado no vuelve y el tono baja; lo cumplido lo sube. |
| Perdidos (opcional) | Desde Explorar: el mazo al aire libre (Seda o Brasa), con el tono al máximo y solo a solas de verdad. Tiene botón «Viene alguien». Al terminar, la tarde sigue en modo cena. |
| La cena (opcional) | Un respiro, con el ambiente encendido y propuestas más espaciadas. |
| La alcoba | La carta del sitio, las cartas que escribisteis antes de salir, el oráculo si queréis y el mazo de la alcoba. |

Con «Fases» se puede saltar a cualquiera, también hacia atrás: para el día siguiente o para el viaje de vuelta. «Pausa» detiene las propuestas media hora, una hora o hasta quitarla, y «Rojo» las pausa siempre. Si vetáis «Al aire libre», desaparecen Perdidos y los retos de fuera.

**A flor de piel.** En la preparación se elige «Como siempre» o «A flor de piel». A flor de piel, no salen las propuestas, los retos ni las cartas que tocan los genitales o van hacia ellos (las que llevan Zonas íntimas, Juguetes, Tocarse o Al borde, y las marcadas `"nopiel"` en `escapada/`), Perdidos se queda para otra escapada y la alcoba suma ocho cartas propias (`"solopiel"` en `escapada/base.json`). Con dos móviles, la llave lleva la elección.

### Los avisos

- En la APK, cada propuesta y cada reto llegan como un aviso del sistema, también con el móvil bloqueado. El aviso nunca dice qué es: solo «Doble Llave» y «Algo para Sam», «Algo para compartir» o «Un reto nuevo para Alex». El canal va en modo privado en la pantalla de bloqueo.
- Los avisos son inexactos a propósito: Android puede retrasarlos unos minutos para ahorrar batería, y así la app no necesita el permiso de alarmas exactas. Si en vuestro móvil no llegan, quitad la app de la optimización de batería: en los ajustes del móvil, en la batería de Doble Llave, elegid «Sin restricciones». Algunas marcas son muy agresivas con esto.
- Entre la una y las siete de la mañana no se programa nada.
- En el navegador (el HTML o la web instalable) no hay avisos: lo que haya llegado aparece al abrir la página.
- La pantalla solo se mantiene encendida con las cartas (Perdidos y la alcoba). El resto del viaje, el móvil duerme y avisa.

## Dos móviles

La escapada y la cita se pueden jugar con un móvil por persona. No hace falta conexión, ni estar en la misma wifi, ni ningún servidor:

- **Emparejar.** Quien crea la partida enseña un QR, «la llave», que lleva todo lo que necesita el otro móvil: los nombres, los NO y lo que frena a cada cual (en la escapada, también la estación, el alojamiento y quién conduce), más una clave nueva. El otro móvil toca «Unirme con una llave» en el inicio y lo escanea.
- **Cruzar las llaves.** Lo que hay que juntar después, la cuenta de lo hecho en la escapada y la lista secreta de la cita, viaja en otro QR que cada móvil escanea al otro, cifrado con AES-GCM con la clave del emparejamiento. Nada sale de los dos móviles.
- **Si la cámara no va**, la llave se puede enviar como texto y pegar en el otro móvil. Por Quick Share o Bluetooth no sale de ahí; por una app de mensajes, pasa por internet.
- La app pide permiso para la cámara la primera vez que escanea. Para leer los QR usa [jsQR](https://github.com/cozmo/jsQR) (Apache-2.0) y para dibujarlos [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT), incluidas en `build/vendor/`.

En la **escapada**, cada móvil programa los avisos de su persona y los mazos se reparten por mitades, así que nada llega repetido a los dos. Cada cual marca la fase en su móvil, y el de quien conduce no avisa en el viaje. Perdidos y la alcoba se juegan en el móvil de quien creó la escapada, que es el que guarda las cartas secretas.

**La balanza.** En la cena y en la alcoba, la escapada enseña hacia dónde se inclina la cuenta de lo que ha hecho cada cual: retos cumplidos y propuestas personales hechas. Lo rechazado o caducado no cuenta, porque decir que no nunca resta. Si se inclina, quien va por detrás recibe una propuesta para equilibrarla y quien va por delante elige un privilegio pequeño (la música, el sitio de la cena, quién empieza en la alcoba…). Las dos cosas se pueden rechazar. Con un móvil se ve directamente; con dos, después de cruzar las llaves.

## La primera cita

Para una primera cita de verdad o para jugar a que lo es: se elige al empezar. Jugando, cada cual elige quién es esta noche y un nombre inventado; de verdad, sin personajes. En los dos casos, cada persona lleva una misión secreta. Escribe las cartas Celestina, que lleva siglos sentando a dos personas en la misma mesa.

| Escena | Regla |
|---|---|
| El encuentro | Solo las manos: se puede rozar, no se puede besar |
| Las preguntas | Manos, brazos y rodillas; los besos esperan |
| Lo que os gusta | Un beso por carta, como mucho, y la lista secreta antes de la puerta |
| El camino | En la calle, nada que no pueda ver cualquiera; dentro, una prenda menos por turno |
| La última carta | Lo más explícito solo sale si las dos personas lo marcasteis en la lista |

La lista secreta tiene trece deseos, de «besarnos sin mirar el reloj» a la penetración con protección. Cada cual marca a solas y solo aparece lo que habéis marcado las dos personas. Las cartas del final que dependen de un deseo (`"d"` en `cartas/cita-cita.json`) solo salen si ese deseo ha coincidido; sin lista, el final se queda en lo que vale para cualquiera. Con dos móviles, cada cual roba de su mitad del mazo y la lista se cruza con un QR; con uno, el móvil pasa de mano en mano con cortina. Hay una carta para hablar de preservativos antes de la cama, y si es una cita de verdad, la app recuerda llevar cada cual su forma de volver.

**A flor de piel.** En la preparación se elige hasta dónde llega la cita. A flor de piel es la misma cita, con la regla de todo el cuerpo menos los genitales: la lista se queda en diez deseos (sin los que tocan los genitales, y con uno propio, los besos por la espalda), la carta de los preservativos se convierte en decir la regla en voz alta y la última carta solo propone caricias, besos y piel. Las cartas que lo necesitan traen su versión en `"piel"`, y las que solo existen a flor de piel van marcadas `"solopiel"`. Con dos móviles, la llave lleva la elección.

## La tercera llave

Para tres personas y un solo móvil que va de mano en mano. Al empezar:

1. **Quiénes sois:** dos chicas y un chico, dos chicos y una chica, tres chicas, tres chicos u otra combinación (o preferís no decirlo). Las cartas nombran a cada cual por su nombre; la configuración decide cómo se nombra al grupo y qué cartas pueden salir: las que juegan con las dos personas del mismo sexo y la otra solo salen en los tríos mixtos.
2. **Los NO**, como siempre, a la vista de las tres personas.
3. **Hasta dónde con cada cual**, en secreto y con cortina: cada persona marca, con cada una de las otras dos, «todo, dentro de los NO», «besos y caricias, nada más» o «sin contacto: mirar, sí». Entre cada par vale lo más prudente de lo que marcaron las dos personas. La app enseña el resultado por pares, que vale también fuera de las cartas, pero no guarda quién marcó qué.

Cada carta dice qué parejas toca y con qué intensidad (`"con"` en `cartas/trio-*.json`), y la app la reparte entre quienes lo han permitido, o no la saca. Se lee en voz alta: en un trío, todo el mundo tiene que saber qué viene. Las puertas se abren con tres llaves, y la regla de la casa es que nadie se queda fuera.

| Calentando | Sin rodeos | A flor de piel |
|---|---|---|
| La terraza: nada de besos todavía | La terraza: nada de manos, una prenda menos cada cual | La terraza: nada de besos todavía |
| La cocina: manos por encima de la ropa, besos en la cara y el cuello | El salón: lo que se quita, no vuelve | El porche: manos, cara, cuello y pelo |
| La ducha de fuera: lo que se queda puesto lo decide quien lo lleva | La ducha: aquí no hay ropa | El patio de la parra: también hombros, brazos, espalda y pies |
| La hamaca: una persona en el centro, las otras dos le cuidan | La alfombra: alguien en el centro, que solo recibe | Los cojines: todo el cuerpo menos los genitales |
| La cama grande | La cama grande: también penetración, entre quienes marcaron «todo» y si a quien la recibe le gusta | La cama grande: la regla sigue hasta el amanecer |

A flor de piel, ninguna carta pasa de besos y caricias, así que entre cada par solo cuenta si se quiere contacto o solo mirar.

## Guardado

Todo se queda en el dispositivo, nunca en internet:

- **La noche preparada** (modo, ambientación, lista, invitación) se guarda hasta que la borréis.
- **La partida en curso** se guarda mientras dura, para seguir si se cierra la app, se apaga la pantalla o se recarga la página. En el inicio aparece «Partida a medias → Seguir la partida». Al terminar o salir de la partida, se borra.
- **La escapada en curso** se guarda hasta cinco días y, al abrir la app (o tocar un aviso), aparece directamente en su fase.
- Lo que cada persona marca en secreto en el Oráculo o el Pozo **no se guarda nunca**, ni siquiera durante la partida.

Si abrís el HTML directamente como archivo en el móvil, algunos navegadores no guardan nada. Desde una web (la PWA) o desde la APK, sí.

## La APK de Android

### Opción A: en la nube, sin instalar nada (recomendada)

1. Subid esta carpeta a un repositorio de GitHub. Si es privado, el enlace de Releases solo funciona con vuestra sesión iniciada.
2. Pestaña **Actions → APK de Android → Run workflow**.
3. Al terminar (unos 5 minutos; la primera vez algo más, porque descarga la música), la APK queda publicada en **Releases** con un enlace fijo que se puede abrir directamente en el móvil, sin cuenta de GitHub y sin zip: `https://github.com/<usuario>/<repositorio>/releases/download/apk/doble-llave.apk` (unos 80 MB con la música). También está como artefacto `doble-llave-apk` en la ejecución de Actions, dentro de un zip.
4. En el móvil, abrid el archivo y permitid «instalar aplicaciones de origen desconocido» para esa app.

Cada vez que cambie `doble-llave.html`, `app-android/` o la música, la APK se vuelve a compilar sola, con un número de versión mayor (1.0.N, con N el número de la compilación), que se ve al pie del inicio de la app y en el título de la Release. Para actualizar, basta con bajar la nueva e instalarla encima: no hace falta desinstalar la vieja y no se pierde lo guardado, porque todas salen firmadas con la misma clave del proyecto (`app-android/android/app/debug.keystore`, contraseña pública `android`). No la cambiéis: con otra firma, Android obliga a desinstalar. La que se publica es la compilación release, que no es depurable.

Si al instalar Android dice que la app «entra en conflicto con un paquete existente», la copia instalada lleva otra firma o un número de versión mayor (por ejemplo, una compilada en vuestro ordenador con otra clave): hay que desinstalarla una vez, y desde ahí las siguientes se instalan encima.

### Opción B: en vuestro ordenador

Hace falta Node 22, JDK 21 y Android Studio.

```bash
cd app-android
npm install
node ../herramientas/musica.mjs   # opcional: descarga y prepara la música (necesita ffmpeg)
npm run sync        # copia doble-llave.html (y la música, si está) dentro de la app
npm run abrir       # abre Android Studio; desde ahí, Run o Build → Build APK
```

### Antes de publicarla en una tienda

- Cambiad el identificador `com.doblellave.app` (en `capacitor.config.json` y `android/app/build.gradle`) por uno de un dominio vuestro.
- Cread una clave de release propia y no la subáis al repositorio.
- Ojo: Google Play no admite apps con contenido sexual, y un juego erótico para parejas tiene muchas papeletas de ser rechazado. Para uso propio, instalar la APK directamente no tiene ese problema.
- La app pide permiso para mostrar avisos (Android 13 o posterior) la primera vez que empieza una escapada, o antes, desde «Antes de salir».

## La web instalable

`web/` está lista para publicar en cualquier alojamiento estático (GitHub Pages, Netlify, Cloudflare Pages…). Con GitHub: **Settings → Pages → Source: GitHub Actions** y el flujo «Web instalable» la publica en cada cambio (la primera vez, lanzadlo a mano desde Actions). Mientras Pages no esté activado, el flujo termina sin publicar nada. Ojo: si el repositorio es público, la web también lo es; GitHub Pages en repositorios privados necesita un plan de pago.

En Android, abrid la URL en Chrome → menú → **Instalar aplicación**. En iPhone, Safari → Compartir → **Añadir a pantalla de inicio**. Desde la web, la preparación de cada noche ofrece también su PDF para imprimir.

## Cambiar o añadir cartas

Las cartas están en `cartas/<ambientación>-<modo>.json`, una por línea, y los giros de la historia en `cartas/<ambientación>-giros.json`. Las de la cita, en `cartas/cita-cita.json`, y las del trío en `cartas/trio-juguetona.json`, `cartas/trio-explicita.json` y `cartas/trio-piel.json`: en estas, `{R}` y `{T}` son las otras dos personas, `{S1}`, `{S2}` y `{D}` las del mismo sexo y la otra en los tríos mixtos, `{3}` el grupo, y `"con"` dice qué parejas toca cada carta (`R`, `T`, `RT`, `S1D`, `S2D`, `S1S2`) y si basta con besos y caricias (1) o hace falta «todo» (2). Las cartas que se leen en voz alta, los papeles de Con guion, los Secretos y el oráculo están en `build/plantilla.html`. Las de la escapada, en `escapada/`: `base.json` (lo común, lo de cada estación y lo de cada alojamiento, más las fases, la seguridad y el material) y un archivo por combinación, `<estación>-<alojamiento>.json`, con su título, sus consejos, sus cartas de Perdidos y de la alcoba y sus propuestas. `python3 build/escapada.py --completo` las valida por separado: tamaños por fase, equilibrio Seda/Brasa, versión suave de cada reto, retos de sobra sin «Al aire libre» y los mismos avisos de lenguaje que las cartas.

Después de tocarlas:

```bash
python3 build/inyectar.py              # valida las cartas y regenera doble-llave.html
node herramientas/construir-web.mjs    # regenera web/
cd app-android && npm run sync         # actualiza la app
```

`inyectar.py` comprueba el número de cartas por escena, el equilibrio Seda/Brasa, las etiquetas de los NO y avisa de lenguaje con género, de dominación o más explícito de lo que permite cada modo (Sin rodeos admite más vocabulario, pero no palabras soeces ni anatomía con género). En A flor de piel no avisa: da error si una carta, un giro o una versión `"piel"` lleva Zonas íntimas, Juguetes, Tocarse o Al borde, o nombra los genitales para algo que no sea dejarlos fuera («menos los genitales»), y `escapada.py` hace lo mismo con todo lo que la escapada deja salir a flor de piel. Lo que no detecta una expresión regular, como una carta que dé instrucciones de dónde o cómo, se revisa a mano. Cada carta lleva sus etiquetas (Desnudez, Zonas íntimas, Ataduras…): si una carta pide algo, tiene que llevar su etiqueta, porque es lo que permite vetarla.

Para regenerar los PDF hace falta Python con Playwright y Chrome o Chromium:

```bash
cd print && npm install && cd ..       # tipografías (Cormorant Garamond, IM Fell English y Fraunces, licencia OFL)
python3 print/generar.py               # escribe salida/*.pdf (o: python3 print/generar.py cotidiana)
```

Los iconos y las pantallas de arranque se generan con `python3 herramientas/iconos.py`.

## Estructura

```
doble-llave.html         el juego, en un solo archivo (se genera; no editar a mano)
build/plantilla.html     el motor y los textos del juego, con el hueco donde van las cartas
build/inyectar.py        valida las cartas y la escapada y genera doble-llave.html
build/escapada.py        valida la escapada
cartas/                  las cartas de cada ambientación y modo, los giros de la historia, la cita y el trío
build/vendor/            las librerías del QR (jsQR y qrcode-generator), con sus licencias
escapada/                la escapada: lo común y las 12 combinaciones
musica/catalogo.json     la música de cada escena (Kevin MacLeod, CC BY 4.0)
print/                   generador de los PDF para imprimir
salida/                  los PDF
web/                     la versión web instalable (se genera)
app-android/             el proyecto de Android (Capacitor 8)
herramientas/            iconos, construcción de la web y descarga de la música
.github/workflows/       compilación de la APK y publicación de la web
```
