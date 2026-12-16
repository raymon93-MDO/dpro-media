# Playbook de redes · DPRO · Proyectos & Obras

Guía para gestionar las publicaciones semanales de DPRO en Instagram y Facebook.

## Cuentas (conector Windsor.ai for Social Media)

| Red | Cuenta | ID en Windsor |
|---|---|---|
| Instagram | @dpro_proyectos_obras | 17841477275519628 |
| Facebook | Página "DPRO · Proyectos & Obras" | 1358249884048379 |

- Instagram: `create_carousel_post` (2–10 JPEG, 4:5) o `create_image_post`.
- Facebook (Página "DPRO · Proyectos & Obras", 1358249884048379): **sí publicar siempre por Windsor** con `create_photo_post` (portada + texto completo), además de Instagram. El compartido automático que configuró Chapa va desde Instagram a la cuenta de Facebook vinculada (perfil "Dpro Proyectos Obras"), no a esta Página.
- TikTok: descartado por decisión de Chapa.

## Actualizaciones de obras (siempre)

Cada semana, antes de proponer contenido, buscar novedades del sector en Paraguay: obras y proyectos destacados (Revista Mandu'a: mandua.com.py/notas), noticias de construcción e inmobiliario (InfoNegocios InfoConstrucción / InfoMiCasa), tendencias de diseño contemporáneo y variaciones de precios (CAPACO: capaco.org.py/ceec). Usar esas novedades como tema de al menos un post o historia por semana, siempre en palabras propias y citando la fuente en el texto. Nunca reproducir fotos ni textos de terceros.

## Regla de oro

**Nada se publica sin el OK explícito de Chapa en la misma conversación.** Puede aprobar varios posts juntos ("ok" a la propuesta de la semana). Sin respuesta, no se publica.

## Alojamiento de imágenes

Instagram exige URLs públicas. Cada post va en `posts/AAAA-MM-<slug>/` como JPEG 1080x1350 y se publica desde:

`https://raw.githubusercontent.com/raymon93-MDO/dpro-media/main/posts/<carpeta>/<archivo>.jpg`

Verificar con `curl` que devuelva 200 e `image/jpeg` antes de publicar.

## Estilo

- **Estilo vigente (desde 10/11/2026): render fotorrealista + láminas técnicas.** Portada con render generado en Gemini (cuenta de Chapa, vía Claude in Chrome, prompts en `renders/prompts_gemini.md`), luego planta, vista 3D (si existe en `generador/iso.py`) y ficha. Se arma con `python3 generador/slides4.py <modelo> renders/<modelo>_render.jpg <salida>`.
- Revisar cada render antes de usarlo: mismo número de plantas y mismos materiales que el modelo. Si Gemini se equivoca, pedirle que regenere con la corrección.
- La portada dice "Render ilustrativo". Los renders no son fotos de obras construidas.
- Plantilla minimalista para láminas sin render: `generador/slides3.py` (fondo claro, tipografía fina, acento naranja #F07A1D).
- Modelos de vivienda en `generador/models.py` (verificar que los m² sumen con `python3 models.py`).
- Texto en "vos", corto, con datos concretos y cierre **"Escribí PLANO por WhatsApp"**.
- No publicar precios salvo que Chapa los valide con el listado CAPACO vigente.
- Solo diseños originales de DPRO; nunca imágenes de terceros.

## Calendario

- Lunes, miércoles y viernes a las 19:00 (America/Asuncion).
- Planilla de calendario: https://claude.ai/artifact/M7NHuQ9XjtEJyfKtXFiSG3 (hoja "Calendario", actualizada al 16/11 con lo publicado, lo programado, el Reel del martes 24/11 como "Pendiente Gemini" y el banco de ideas). Mantenerla al día en cada cambio de estado.
- Ritmo: carruseles lun/mié/vie + Reel los martes, todo a las 19:00.
- Semana 16–20/11 (aprobada y programada). Semana 23–27/11: lunes "Cómo leer un plano" y viernes "Casa por etapas" aprobados y programados como prueba (Chapa decide después si sigue el formato educativo); el miércoles 25 va con novedades frescas. Antes: Quinta Lapacho (`posts/2026-11-16-quinta-lapacho/`), Novedades BCP (`posts/2026-11-18-novedades-construccion/`), Tormentas (`posts/2026-11-20-casa-tormentas/`). `posts/proximos/` quedó vacío: los 4 modelos ya tienen carrusel. Láminas informativas: `python3 generador/info.py <sector|tormentas> <salida>`.
- Textos de los modelos: `posts/textos_publicaciones.md`.

## Decisión de Inge (14/12/2026): sin leyenda "ilustrativo"

- **Desde el 14/12, las publicaciones nuevas van sin "Render ilustrativo" / "Imagen ilustrativa"** (láminas, historias, Reels y textos). Esta regla reemplaza a las anteriores que pedían la leyenda. Los generadores ya no la agregan (`info.py`, `slides4.py`, `stories.py`, `reel*.py`). Lo que ya estaba programado en Meta Business Suite antes del 14/12 sale como estaba.
- Series "Así se construye" (etapas de obra): llevan la leyenda "Proyecto DPRO" para que no se lean como una obra real en curso (Inge, OK 14/12). Historias: pie por defecto "Proyecto DPRO".
- Siguen vigentes estas reglas: nada de fotos ni textos de terceros, nada de precios inventados y nada se publica sin el OK de Inge.

## Decisiones de Inge (9/12/2026)

- **Publicación: pasar a Meta Business Suite (gratis)** en lugar de Windsor (Windsor está en prueba, sin plan pago). Se programa desde el navegador de la compu de Inge; Meta publica sola a la hora fijada. Lo ya programado por Windsor (9/12 y 11/12) sale como estaba. Historias de la serie Tajy (9–12/12): Inge confirmó el 9/12 "publicá igual" por Windsor. Windsor se sigue usando para leer métricas mientras dure la prueba.
- **Las obras reales de Inge son privadas: no se publican.** Todo el material visual sale de Gemini.
- **Más realismo con seguimiento:** series de "obra en progreso" de los modelos DPRO (mismo render editado por etapas, clima y entorno que cambian, avance semana a semana) y Reels envolventes de 10–12 s (guion en `renders/prompts_gemini.md`, sección "Reels envolventes"). Siempre con la leyenda "Render ilustrativo" / "Imagen ilustrativa": nunca presentarlas como obras reales ni de clientes.

## Meta Business Suite (desde 9/12/2026)

- Instagram @dpro_proyectos_obras quedó vinculado a la Página el 9/12 (Inge confirmó con su llave de acceso). Programar desde business.facebook.com con Claude in Chrome: carruseles en `latest/composer`, Reels en `latest/reels_composer` (el composer común rechaza 9:16).
- Subir archivos: copiarlos a `Proyectos_Civil/DPRO_Modelos_Originales/Publicaciones/` (device_commit_files), stage a /mnt/user-data/uploads y usar file_upload sobre el input de archivo (parchar `HTMLInputElement.prototype.click` para que el botón no abra el selector nativo).
- Fechas: escribir dd/mm/aaaa + Enter; horas y minutos clic en cada campo y escribir 19 / 00. Al terminar, "Tal vez más tarde" en la oferta de promoción (sin anuncios).
- Programado el 9/12: Tajy carrusel 14/12, Reel 15/12, ¿1 o 2 plantas? 18/12, Trío carrusel 28/12, Reel 29/12, Construir para alquilar 30/12 (todo 19:00, IG + FB).
- Historias en `latest/story_composer`: un archivo por historia, "Programar", llamar a `find` antes de usar los campos de fecha/hora (FB e IG por separado), 12:00. Desde el 9/12 todas las historias se programan acá (Windsor solo métricas).
- 10/12: etapas 1–3 de la Tajy corregidas en Gemini (nublado con lluvia / mediodía de sol / media mañana con nubes; carretilla, arena y materiales en otro lugar en cada etapa). Reel Tajy rearmado (etapa 3 ahora es foto, no el clip viejo). Inge aprobó (10/12 8:20) reemplazar todo: carrusel 11/12 ya toma las láminas nuevas (la tarea lee de raw GitHub); historia 3/5 (hoy 12:00) y Reel 15/12 se reemplazan en Meta Business Suite cuando Chrome esté conectado (el navegador integrado no tiene sesión de Meta ni subida de archivos). Si la descarga de Claude in Chrome no está, el navegador integrado sí baja a Descargas con canvas → `<a download>` (probado 10/12 con el panel visible).
- Historias programadas el 9/12 (12:00, IG + FB): Tajy 3/5 10/12, 4/5 11/12, 5/5 12/12 (se borraron las tareas viejas de Windsor para no duplicar); Trío 45 1–5/5 el 21, 22, 23, 24 y 26/12.

## Control de realismo (Inge, 9/12/2026: "siempre controlar el realismo")

Antes de mostrar o usar cualquier imagen o video de Gemini, revisarlo cuadro por cuadro (hoja de 8 cuadros por clip) y descartar o recortar si aparece:
- arquitectura que cambia durante el clip (ventanas que se vuelven paneles, pisos o columnas que aparecen, volúmenes que se deforman);
- elementos que se duplican o aparecen de la nada (palmeras, autos, cortinas, personas);
- materiales o colores que cambian respecto del render; autos con marca; texto o logos;
- en series por etapas: mismo ángulo y mismo terreno, pero clima, luz, materiales y carretilla que cambian; nada clavado en el mismo lugar.
Lección del 9/12: las **órbitas de cámara** hacen que Veo invente arquitectura (fachada Tajy: panel negro en la ventana y palmera duplicada desde el segundo 3). Para fachadas usar **empuje lento casi fijo** y usar solo los segundos que pasan el control.

## Reglas de calidad y mercado (Inge, 2/12/2026)

- **Nada de íconos ni dibujos lineales.** Todas las imágenes (portadas, informativos, historias) son fotorrealistas de Gemini, profesionales, que no parezcan IA (prompts en `renders/prompts_gemini.md`, sección "Fotos para informativos e historias"). Fotos en `renders/info/`. Portada con foto: `photo_cover()` en `generador/info.py`. Siempre con leyenda "Imagen ilustrativa" / "Render ilustrativo".
- Aplica a lo que se planifique desde el 2/12: lo ya programado (novedades 2/12, informativo salón 4/12) se publica como estaba.
- **Historias:** diversas y realistas, de proyectos futuros; ser ingeniosos. Formato base `story_photo()` en `generador/stories.py` (foto a sangre + texto mínimo). Serie modelo: "Así se construye" (el mismo render editado en Gemini en 4 etapas de obra + la casa terminada), una por día la semana antes de presentar el modelo. Instagram no permite stickers por API: la interacción se pide por mensaje. Objetivo (Inge): más interacción y mostrar lo serio que es DPRO. En las series por etapas, variar clima/luz y mover materiales y carretilla entre etapas (ver prompts_gemini.md).
- **Siempre mirar qué vende en el mercado paraguayo** antes de proponer diseños o temas (InfoNegocios InfoMiCasa, InfoCasas, Última Hora, La Nación, Capadei). Lectura del 2/12/2026: el inversor local prefiere casas con patio/quincho y dúplex en Gran Asunción; la compra para alquilar crece (el alquiler cubre la cuota); los 2 dormitorios lideran en alquiler y en uso propio; zonas más buscadas en Central: Luque, Mariano Roque Alonso, San Bernardino (renta de temporada); el acceso al crédito es la gran traba.

## Proyectos nuevos (desde 24/11/2026)

- Pedido de Inge (24/11): siempre tener diseños nuevos, cada uno completo con carrusel del modelo + Reel de Gemini + carrusel informativo. Un proyecto cada 2 semanas (lunes modelo, martes Reel, viernes informativo; los miércoles quedan para novedades).
- Tanda 1 (elegida por Inge): Casa Salón Yvoty (`yvoty144`), Casa Tajy 120 (`tajy120`), Renta Trío 45 (`renta45`). Material en `posts/proximos/` (modelo, `info-<tema>`, `reel-yvoty`). Informativos: `python3 generador/info.py <salon|plantas|renta> <salida>`.
- Bajar imágenes y videos de Gemini: el botón de descarga de Gemini no funciona desde Claude in Chrome. Usar `javascript_tool`: imagen → canvas → `<a download>`; video → `fetch(video.src)` → blob → `<a download>`. Cae en Descargas de la compu de Inge; de ahí `device_stage_files`.
- **Pedido de Inge (24/11): los Reels muestran fachada + interior.** Flujo: render de fachada + 1–2 renders interiores (estar-cocina, dormitorio) en Gemini con los mismos materiales; un clip de video por render; unir con `reel_gemini.py` (fachada → interior → cierre). Se arma la semana anterior a cada Reel.
- Decisión pendiente: con el Reel de Tajy (15/12, se arma la semana del 7/12) evaluar si el cupo de video del plan Plus de Gemini alcanza; según eso, recomendarle a Inge pasar o no a Google AI Pro ($19,99).
- Yvoty (30/11, 1/12, 4/12) programado el 24/11. No mover `posts/proximos/` mientras haya publicaciones programadas que apuntan ahí.
- Revisar en cada render que los autos no tengan marca reconocible (Tajy salió con una camioneta de marca y se pidió a Gemini reemplazarla por una genérica).

## Reels (1 por semana, desde 16/11/2026)

- Decisión de Chapa (16/11): mantener el ritmo de carruseles (lun/mié/vie) y sumar **un Reel por semana**, en un día sin carrusel (martes, 19:00).
- **Decisión de Chapa (16/11): el Reel lo genera Gemini, bien profesional (video animado), no el montaje de la nube.** Los montajes `posts/2026-11-17-reel-lapacho/` y `posts/2026-11-24-reel-nanduti/` quedan como borrador y **no se publican**. Se necesita la compu de Chapa conectada con Claude in Chrome. Pedirle a Gemini un video 9:16 de 15–20 s a partir del render del modelo: recorrido de cámara suave, mismas plantas y materiales, sin personas ni texto. Revisarlo, sumar la leyenda "Render ilustrativo" y el cierre "Escribí PLANO", mostrárselo a Chapa y publicarlo solo con su OK.
- **Reel Quinta Lapacho (Gemini) aprobado por Chapa el 16/11:** `posts/2026-11-17-reel-lapacho-gemini/` (2 clips de Gemini unidos con `python3 generador/reel_gemini.py <clip1.mp4> <clip2.mp4> "<KICKER>" "<título>" "<bajada>" <salida.mp4>`: 18,8 s, leyenda "Render ilustrativo", cierre "Escribí PLANO", audio ambiente de Gemini). Programado para el martes 17/11 a las 19:00.
- Borrador alternativo (solo si Chapa lo pide): `python3 generador/reel.py <render.jpg> <lamina_planta.jpg> <lamina_ficha.jpg> "<KICKER>" "<título 1>" "<título 2>" "<bajada>" <salida.mp4>`: 9:16, 1080x1920, unos 19 s, paneo sobre el render de Gemini + planta + ficha + cierre "Escribí PLANO". Sin música (sin riesgo de derechos). Portada: el frame de 0,5 s exportado como JPEG.
- Renders nuevos de Gemini (o un video animado de Gemini) solo se pueden pedir cuando la compu de Chapa está conectada con Claude in Chrome (prompts en `renders/prompts_gemini.md`).
- Publicación: Instagram `create_video_post` con `cover_url`. **raw.githubusercontent.com sirve el MP4 como application/octet-stream**, así que el video se publica desde jsDelivr fijado al commit: `https://cdn.jsdelivr.net/gh/raymon93-MDO/dpro-media@<commit>/posts/<carpeta>/<video>.mp4` (verificado: 200 y video/mp4). En la Página de Facebook: `create_photo_post` con la portada y el texto (Windsor no publica videos en la Página).
- Motivo: en el informe del 06–12/11 los carruseles solo llegaron a seguidores (alcance 15 y 12). El Reel es el formato que Instagram muestra a quienes no te siguen.

## Aprendizajes de rendimiento (leer antes de proponer contenido)

Informe del 4/12/2026 (semanas 21–27/11 y 28/11–4/12, Instagram vía Windsor). Inge pidió (4/12) que estos aprendizajes se tengan en cuenta al armar las publicaciones nuevas.

- **Reels: el arranque decide todo.** Salteo en los primeros 3 s: Lapacho 64 % (alcance 44), Ñandutí 74 % (alcance 38, 23 no seguidores ese día), Yvoty 80 % (alcance 5, casi 0 no seguidores). Tiempo promedio visto: 4–6 s de unos 19 s. Para el próximo Reel (Tajy, 15/12): abrir con la toma más fuerte (interior iluminado o la casa terminada), una frase grande en pantalla desde el primer segundo y una duración de 10–12 s. La serie "Así se construye" (etapas → casa terminada) es buen gancho para un Reel.
- **Carruseles:** llegan casi solo a seguidores (alcance promedio de unas 7 personas). Los de modelo con render rinden más que los educativos (alcance promedio 11 contra 5).
- **Formato educativo (en prueba):** Tormentas, Plano y Etapas tuvieron alcance de 4–7 y 0 guardados y compartidos. Propuesta pendiente de decisión de Inge: pasarlo a Reel corto o publicarlo 1 vez cada 2 semanas, cerrando con un llamado a guardar ("guardalo para cuando arranques tu obra").
- **Pedir respuesta en el texto:** hay 0 comentarios desde el 10/11 y 0 toques en los enlaces del perfil. Sumar en cada pie una pregunta concreta (ej.: "¿Salón abajo o quincho atrás? Comentá") además de "Escribí PLANO por WhatsApp", y revisar que el perfil tenga botón de WhatsApp activo.
- **Facebook (Página):** las publicaciones tienen 0–3 personas alcanzadas; el post del Reel con portada tuvo 0. Seguidores de la Página: 2 al 4/12.
- **Pendiente de verificar:** la publicación de novedades del 2/12 no aparece ni en Instagram ni en Facebook.
- Base al 4/12: 36 seguidores en Instagram.

## Registro de publicaciones

| Fecha | Post | Instagram | Facebook |
|---|---|---|---|
| 2026-11-10 | Casa Brisa 58 (carrusel moderno) | https://www.instagram.com/p/DfkdgstDfpu/ | Post 1358249884048379_122093166489555754 |
| 2026-11-11 | Casa Ñandutí 92 (carrusel con render) | https://www.instagram.com/p/DfngZj0EU8Y/ | Post 1358249884048379_122093891493555754 |
| 2026-11-13 | Dúplex Dúo 70 (carrusel con render) | https://www.instagram.com/p/Dfsp9pakVkn/ | Post 1358249884048379_122095073577555754 |
| 2026-11-16 | Quinta Lapacho (carrusel con render) | https://www.instagram.com/p/Df0YXbGEYNl/ | Post 1358249884048379_122097244545555754 |
| 2026-11-17 | Reel Quinta Lapacho (video Gemini) | https://www.instagram.com/reel/Df29H0-DOJ-/ | Post 1358249884048379_122097893775555754 (portada + texto) |
| 2026-11-18 | La construcción vuelve a empujar (novedades BCP, carrusel) | https://www.instagram.com/p/Df5iAsyDfVA/ | Post 1358249884048379_122098620291555754 |
| 2026-11-20 | Tu casa, lista para el temporal (educativo, carrusel con checklist) | https://www.instagram.com/p/Df-rkANDQ9r/ | Post 1358249884048379_122100236979555754 |
| 2026-11-23 | Cómo leer el plano de tu casa (educativo, carrusel) | https://www.instagram.com/p/DgGZ8rFiOni/ | Post 1358249884048379_122103078933555754 |
| 2026-11-24 | Reel Casa Ñandutí 92 (video Gemini) | https://www.instagram.com/reel/DgI-vRZjZ0Y/ | Post 1358249884048379_122104013415555754 |
| 2026-11-27 | Tu casa, por etapas (educativo, carrusel) | https://www.instagram.com/p/DgQtEeFjRdC/ | Post 1358249884048379_122107000479555754 |
| 2026-11-30 | Casa Salón Yvoty (carrusel con render) | https://www.instagram.com/p/DgYbmLCDB_O/ | Post 1358249884048379_122109295239555754 |
| 2026-12-01 | Reel Casa Salón Yvoty (video Gemini) | https://www.instagram.com/reel/DgbAVUHTCED/ | Post 1358249884048379_122109876759555754 |
| 2026-12-04 | Educativo · Que tu casa te deje ingresos | https://www.instagram.com/p/DgiuopXjA9g/ | Post 1358249884048379_122111572665555754 |
| 2026-12-08 | Historia 1/5 · Así se construye Tajy 120 (cimientos) | Historia, media id 18139937623737220 | — |
| 2026-12-09 | La construcción se prepara para 2027 (novedades, carrusel; era el del lunes 7/12, salió el 9/12 al recibir el ok) | https://www.instagram.com/p/DguqPw7DsYR/ | Post 1358249884048379_122113802199555754 |
| 2026-12-09 | Historia 2/5 · Así se construye Tajy 120 (estructura) | Historia, media id 18018889193975807 (publicada 12:12 con OK de Inge) | — |
| 2026-12-09 | ¿Construís en 2027? Empezá en diciembre (planificación, carrusel) | https://www.instagram.com/p/DgvmmLKFrD-/ | Post 1358249884048379_122113996845555754 |
| 2026-12-11 | Así se construye: Casa Tajy 120 (carrusel de etapas, previa del 14/12) | Media id 17936270535166725 (enlace pendiente: lecturas de Windsor pausadas por plan gratuito) | Post 1358249884048379_122114890803555754 |
| 2026-12-16 | ¿Tus ventanales aguantan el temporal? (novedades InfoNegocios 10/12, carrusel; primero sin leyenda "ilustrativo") | Media id 18171744880483595 (enlace pendiente: lecturas de Windsor pausadas por plan gratuito) | Post 1358249884048379_122116758051555754 |
