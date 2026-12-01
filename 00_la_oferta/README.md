# La oferta, punto por punto · Ingeniero IA (UTP)

Cada punto de la oferta explicado con una **analogía** y un **ejemplo ficticio**. Para todo el documento se usa una sola historia:

> **Universidad Demo** tiene 20 000 estudiantes. Cada ciclo recibe **50 000 comentarios** de encuestas («el profe explica bien», «la plataforma se cayó en el examen»…) y **3 000 consultas** al mes en su mesa de ayuda («¿cuándo vence el pago?», «¿cómo pido una beca?»). Quiere usar IA para dos cosas: **clasificar los comentarios** y **responder las consultas**.

**La analogía general:** el puesto es como ser el **jefe de cocina de un restaurante grande**. Los datos son los ingredientes, el LLM es el horno, los prompts son las recetas y el gateway es la única puerta de proveedores. Además, nada sale a la mesa sin que alguien lo pruebe antes.

---

## 1 · Propósito

> «Implementar de extremo a extremo los casos de uso de IA… RAG… scoring batch… agentes… a través de la pasarela única… evaluadas contra golden sets…»

**Qué significa:** no basta con hacer una demo bonita. Tienes que llevar cada caso de IA **desde los datos hasta producción**, medirlo y demostrar que vale la pena.

**Analogía:** no te contratan para inventar un plato una vez, sino para que el plato **salga igual de bien mil veces al día**, con ingredientes certificados y con su costo calculado.

**Ejemplo ficticio:** la Universidad Demo quiere un asistente que responda las consultas de pagos. Tú lo construyes, lo mides (**92 de 100 respuestas correctas**), lo pones en producción y reportas cuánto ahorra: menos tickets para la mesa de ayuda.

---

## 2 · Las 12 funciones

### F1 · RAG con búsqueda vectorial sobre datos certificados (capa gold)
**Qué es:** el modelo responde **leyendo primero los documentos oficiales**, no de memoria.
**Analogía:** un **examen a libro abierto**. El alumno (el LLM) no inventa: busca en el libro (tus documentos) y responde citando la página.
**Ejemplo:** el alumno pregunta *«¿cuándo vence la segunda cuota?»*. El sistema busca en el reglamento oficial, encuentra el párrafo *«la segunda cuota vence el 15 de mayo»* y responde citando la fuente: **[Reglamento de pagos, art. 4]**.
**Palabras clave:** *chunking* (cortar el libro en párrafos), *embeddings* (convertir cada párrafo en números según su significado), *índice vectorial* (el buscador por significado).

### F2 · Scoring batch con LLM y JSON estricto
**Qué es:** procesar **miles de textos de una vez** y que el LLM devuelva siempre el **mismo formato**.
**Analogía:** un **formulario con casillas obligatorias**. El LLM no puede escribir una carta libre: debe llenar el formulario exacto, y si deja una casilla mal, el formulario se rechaza.
**Ejemplo:** los 50 000 comentarios se procesan de noche. Cada uno devuelve `{"satisfaccion": 2, "tema": "plataforma", "urgencia": "alta"}`. Si **300** salen mal formados, van a una **bandeja de revisión** (casos no conformes) en vez de romper el reporte.

### F3 · Agentes con prompts y herramientas versionados en Git con CI
**Qué es:** un agente es un LLM que puede **usar herramientas**, como consultar una base de datos. Sus instrucciones viven en Git, como el código.
**Analogía:** un **asistente con acceso a tu agenda y tu correo**. Puede hacer cosas, no solo hablar. Y su manual de instrucciones tiene **versiones**: si la v2 sale peor, vuelves a la v1.
**Ejemplo:** el alumno pregunta *«¿cuánto debo?»*. El agente usa la herramienta `consultar_deuda(codigo_alumno)` y responde *«debes S/ 450 de la segunda cuota»*. Cambiar su prompt requiere un **Pull Request** que pase el CI: nadie lo edita a mano en producción.

### F4 · Golden sets y evaluación antes de promover
**Qué es:** una lista de **preguntas con su respuesta correcta**, revisada por humanos, que sirve para calificar al sistema **antes** de lanzarlo.
**Analogía:** el **examen de manejo antes de darte la licencia**. Si no apruebas, no sales a la pista.
**Ejemplo:** un golden set de **200 consultas reales** con su respuesta correcta. El asistente acierta 184 (**92 %**). La meta era 90 %, así que pasa la compuerta. Si sacaba 85 %, **no se promueve**.
**Métricas:** *QWK* para calificaciones de 1 a 5 (mide si el modelo coincide con el humano y castiga más los errores grandes), *exactitud* y *anclaje en fuentes* para RAG.

### F5 · Todo el consumo de LLM por la pasarela única (AI gateway)
**Qué es:** ninguna aplicación habla directo con OpenAI, Bedrock o quien sea. **Todo pasa por una sola puerta** controlada.
**Analogía:** la **recepción de un edificio**. Nadie sube directo: todos pasan por recepción, que registra quién entra, cuánto se queda y le pone un límite.
**Ejemplo:** las 3 apps de la universidad llaman al gateway. El gateway registra **1,2 millones de tokens este mes**: 70 % del asistente de pagos y 30 % del scoring. Aplica un límite de 100 llamadas por minuto, y si OpenAI cae, cambia de modelo sin tocar las apps.

### F6 · Publicar, servir y monitorear modelos (registro y ciclo de vida)
**Qué es:** poner el modelo **disponible como un servicio**, guardar sus versiones y vigilar que no se degrade.
**Analogía:** un **auto con historial de mantenimiento y tablero de alertas**. Sabes qué versión del motor lleva, cuándo se cambió y una luz te avisa si algo falla.
**Ejemplo:** el modelo de scoring v3 está registrado en MLflow. En producción responde en **1,8 s (p95)**. En marzo, los alumnos empiezan a escribir sobre una plataforma nueva que el modelo no conoce, y su precisión cae de 90 % a 78 %. Eso es **deriva**, y el monitoreo lo detecta y avisa.

### F7 · Clasificar datos personales y seudonimizarlos antes de cualquier LLM (Ley 29733)
**Qué es:** **identificar los datos personales** y reemplazarlos **antes** de mandarlos al modelo.
**Analogía:** **tachar los nombres con plumón negro** antes de enviar un documento a un proveedor externo.
**Ejemplo:** *«Soy María Quispe, DNI 45879123, no puedo pagar»* se convierte en *«Soy <NOMBRE_1>, DNI <DNI_1>, no puedo pagar»*. El LLM nunca ve el DNI real. La tabla que une `<DNI_1>` con el DNI real queda guardada en tu servidor.
**Clasificar por sensibilidad:** DNI = alto, correo = medio, carrera = bajo. Cada nivel tiene su regla según el destino.

### F8 · Empaquetar y desplegar como paquetes declarativos por CI/CD (nada desde notebooks)
**Qué es:** el despliegue se describe en un **archivo** (qué jobs, qué modelos, qué permisos), y un pipeline automático lo aplica.
**Analogía:** **IKEA con su manual**. No armas el mueble improvisando: sigues el manual (el archivo declarativo), y cualquiera que lo siga obtiene el mismo mueble.
**Ejemplo:** el archivo `databricks.yml` dice *«job de scoring todas las noches a las 2:00, con el modelo v3»*. Haces merge en GitHub y el CI lo despliega. Nadie copia y pega código en un notebook de producción.

### F9 · Ficha del caso (Registro de Valor), spec-first y decisiones documentadas
**Qué es:** antes de construir, escribes **qué problema resuelves y cómo lo medirás** (la spec). Las decisiones importantes se anotan (ADR). Y cada caso tiene una ficha con su valor y su costo.
**Analogía:** el **plano antes de construir la casa** y el **cuaderno de obra** donde se anota por qué se cambió algo.
**Ejemplo:** la ficha del asistente de pagos dice: *«problema: 3 000 tickets al mes; meta: resolver 40 % sin humano; métrica: 92 % de exactitud; costo: 18 USD al mes; ahorro: 1 200 tickets menos al mes»*. El ADR-003 dice *«elegimos búsqueda híbrida porque la vectorial sola fallaba con nombres de cursos»*.

### F10 · Exigir contratos de datos y tablas certificadas
**Qué es:** no usas cualquier tabla. Pides un **contrato** que diga qué columnas trae, qué reglas cumple y quién responde por ella.
**Analogía:** **comprar ingredientes solo a proveedores con registro sanitario**. Si el pollo no tiene certificado, no entra a la cocina.
**Ejemplo:** el contrato de `comentarios_silver` dice: *«columnas: id, fecha, texto, nota (1–5); la nota nunca es nula; se actualiza a diario; responsable: equipo de datos»*. Si un día llega una nota de 7, la tabla **no se certifica** y la IA no la consume.

### F11 · Etiquetar costos por caso de uso y revisión semanal (FinOps)
**Qué es:** cada recurso lleva una **etiqueta** que dice a qué caso pertenece, así sabes cuánto cuesta cada uno. Cada semana se revisa y se optimiza.
**Analogía:** **separar los recibos de luz por departamento** en un edificio, para saber quién consume cuánto.
**Ejemplo:** etiqueta `caso=asistente-pagos`. En la revisión semanal ves que el asistente gastó 25 USD, más de lo esperado, porque usaba un modelo grande. Lo cambias por uno pequeño que da la misma exactitud y **baja a 9 USD**.

### F12 · Apoyar la migración de cargas legacy al lakehouse
**Qué es:** ayudar a pasar sistemas antiguos (reportes viejos, bases de datos antiguas) a la plataforma nueva cuando un caso de IA lo necesita.
**Analogía:** **mudarte de casa sin perder nada**: empacas, etiquetas y verificas que todo llegue igual.
**Ejemplo:** los comentarios de 2019 a 2024 están en un Excel y un SQL Server antiguo. Para entrenar y evaluar, se migran a la capa bronze del lakehouse y se verifica que los 230 000 registros lleguen completos.

---

## 3 · Los 7 KPIs (cómo te van a medir)

| KPI | Meta | Analogía | Ejemplo ficticio |
|---|---|---|---|
| **Calidad de respuesta RAG** | ≥ 90 % correctas y ancladas en fuentes | Examen a libro abierto: no basta acertar, hay que citar la página correcta | 184 de 200 preguntas del golden set correctas y con cita válida = **92 %** ✅ |
| **Calidad por caso (p. ej. QWK)** | ≥ 0,75 | Dos profesores corrigen el mismo examen: ¿coinciden sus notas? | El modelo y los humanos califican 500 comentarios del 1 al 5: **QWK = 0,81** ✅ |
| **Validez estructural del batch** | ≥ 99 % JSON válido a la primera | El formulario llega con todas las casillas bien llenas | 49 700 de 50 000 salidas válidas = **99,4 %** ✅ |
| **Cobertura de evaluación pre-productiva** | 100 % | Ningún auto sale de la fábrica sin pasar la revisión técnica | 4 casos en producción y los 4 tienen golden set y una corrida registrada en MLflow = **100 %** ✅ |
| **Tráfico LLM por la pasarela** | 100 % | Nadie entra al edificio sin pasar por recepción | Llamadas al modelo: 120 000; llamadas registradas en el gateway: 120 000 = **100 %** ✅ |
| **SLO de serving** | Disponibilidad ≥ 99 % y p95 ≤ lo pactado | El delivery que promete llegar en 30 minutos: ¿cumple 95 de cada 100 veces? | Disponible 99,6 % del mes; el 95 % de las respuestas llega en menos de 2 s (p95 = 1,8 s) ✅ |
| **Activos de IA versionados** | 100 % desde Git con CI | Toda receta del restaurante está en el recetario oficial, nada a mano | 12 prompts y 3 agentes, los 15 desplegados desde Git = **100 %** ✅ |

> **Nota de la oferta:** las metas son «orientativas» y se acuerdan con el dueño del caso. En la entrevista, lo valioso es mostrar que **sabes medirlas**, no prometer que siempre llegarás.

---

## 4 · Lo que piden de ti

### Formación
- **Bachiller o titulado** en Computación, Sistemas, Software, Estadística o carreras afines. Ingeniería Electrónica cuenta como afín.
- **Certificación de nivel asociado en ML o IA generativa** (Databricks, Snowflake, AWS, Azure o GCP), **o el compromiso de sacarla en 6 meses**. Esa segunda opción es la tuya: *«me comprometo con la Databricks Generative AI Engineer Associate en 6 meses»*.

### Experiencia
- **3+ años de ML/IA en producción** y **1+ año con LLMs** (RAG, prompts, salidas estructuradas, agentes).
- Lakehouse, MLOps (MLflow), Git y CI/CD.
- **Deseable:** sectores con datos sensibles, como educación.
- **Analogía:** piden un cocinero con años de servicio. Si te faltan años, compensas mostrando **platos reales que ya cocinaste y mediste**: tus laboratorios.

### Conocimientos específicos
Son la lista técnica detrás de las funciones: RAG (embeddings, chunking, reranking), prompts versionados y JSON estricto, agentes con guardrails, lakehouse y medallón, MLflow, gateway, catálogo de datos (Unity Catalog), paquetes declarativos, IAM, KMS y redes privadas, evaluación con jueces LLM y humanos, deriva, PII y Ley 29733, contratos de datos, spec-first, FinOps, Python y SQL, Git y CI, y Terraform como deseable.

### Competencias
- **Genéricas:** orientación a resultados, comunicación, colaboración, aprendizaje continuo, pensamiento analítico, ownership y adaptabilidad.
- **Específicas:**
  - **Rigor experimental:** nada se promueve sin evaluación.
  - **Disciplina de versionado:** todo en Git y por CI.
  - **Seudonimización sin excepciones.**
  - **Mentalidad de producto:** cada caso con dueño, línea base y KPI.
  - **Optimización del costo por token.**
  - **Confiabilidad operativa:** asumes que todo modelo se degrada.
  - **Solo datos certificados.**
  - **Traducir negocio a IA.**

---

## 5 · El mapa en una frase

> **Datos certificados** (F10, F12) → **seudonimizados** (F7) → **pasan por el gateway** (F5) hacia el LLM, que hace **RAG** (F1), **scoring** (F2) o funciona como **agente** (F3) → **se evalúa** con golden sets (F4) → **se despliega** por CI/CD (F8) → **se sirve y se monitorea** (F6) → **se mide su costo** (F11) y **su valor** (F9).
