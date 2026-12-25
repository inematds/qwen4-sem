# Qwen4 Sem — Mira si Qwen4 cabe en tu computadora antes de descargarlo

[![¿Qwen4 en tu máquina?](guia/assets/banner-es.jpg)](https://inematds.github.io/qwen4-sem/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

<!-- VIDEOS-LIVES4 -->
**Videos de Lives4 (en portugués)** · [Edición horizontal](https://www.youtube.com/watch?v=JJmogs5jDwo) · [Short vertical](https://www.youtube.com/watch?v=2wg2SMrQrLo)
<!-- /VIDEOS-LIVES4 -->

## Qué es

**Quieres usar una IA potente en tu computadora, sin enviar tus textos afuera, y no quieres descargar 37 GB en vano.** Este kit gratuito trae tres cosas:

- **la tabla de la máquina**: según la memoria de tu computadora, te dice si vale la pena probar Qwen4 o un modelo más pequeño;
- **la prueba**: cuatro tareas con la respuesta correcta y una ficha para anotar aciertos, memoria y tiempo;
- **las comparativas**: dos gráficos con resultados publicados de Qwen4 frente a versiones anteriores, otros modelos abiertos y servicios de pago.

El kit no instala nada por sí solo: tu IA (Claude Code o Codex) lo hace cuando tú dices que sí.

El Qwen4-35B-A3B de Alibaba tiene pesos públicos bajo la licencia Apache 2.0 y admite texto, imágenes y video en su arquitectura original. El nombre **qwen4-sem** identifica el proyecto de INEMA. El modelo es **Qwen4-35B-A3B**.

📖 Guía de uso (presentación + paso a paso): **https://inematds.github.io/qwen4-sem/guia/es/** · [Playbook (en portugués)](PLAYBOOK.md)

### Para empezar, pega este pedido en tu IA

> Lee el repositorio https://github.com/inematds/qwen4-sem (el README, el PLAYBOOK.md y la carpeta ferramentas). Revisa la memoria (RAM), la memoria de la tarjeta de video y el espacio libre de mi computadora y dime, en lenguaje sencillo y según la tabla del README, si vale la pena probar Qwen4-35B-A3B o un modelo más pequeño. No instales ni cambies nada antes de mi sí. Con mi sí: instala el motor indicado, descarga el modelo con un contexto de 4096 tokens y haz una prueba corta. Después ejecuta conmigo las cuatro tareas del kit, tres veces cada una, completa la ficha con aciertos, pico de memoria y tiempo, y explícame el resultado. Al final, quita el modelo de la memoria.

---

## Antes de descargar

| Equipo | Punto de partida |
|---|---|
| 8–16 GB de memoria total | Elige un modelo más pequeño, como Qwen3.5-4B, antes de probar Qwen4. |
| 24–32 GB de memoria total | Opta por un Qwen o un Gemma más pequeño. El archivo de 37 GB supera la memoria total de este rango. |
| 16–24 GB de VRAM y 64 GB de RAM | Busca una configuración híbrida con compatibilidad comprobada con la tabla de n-gramas. Una parte del modelo se aloja en la RAM o en el SSD, según el motor. Empieza con un contexto de 4K y comprueba el consumo real. |
| 48–64 GB de memoria unificada o una estación de trabajo con una GPU de 48 GB | Rango para probar Q4 con un contexto inicial corto. Reserva espacio para el sistema, la caché y los procesos en ejecución. |

Estos rangos son estimaciones que orientan la elección de la configuración. Los **37 GB** corresponden al tamaño de descarga de Q4_K_M que indica Ollama. El modelo usa 35.000 millones de parámetros en el núcleo, con alrededor de 3.000 millones activos por token, además de 20.000 millones en la tabla de n-gramas y 2.000 millones en el módulo MTP, que se usa para proponer varios tokens. El contexto anunciado alcanza aproximadamente un millón de tokens. Empieza con 4.096 u 8.192. En Windows y Linux, los equipos con tarjetas gráficas dedicadas usan RAM y VRAM separadas. En Apple Silicon, la memoria es compartida.

## Cuánto cuesta

La guía, el kit y el modelo son gratuitos, y ejecutar el modelo en tu computadora no tiene cobro por uso. Tú cubres el costo de tu equipo y de la electricidad. Si le pides ayuda a Claude Code o a Codex, gastas el límite de tu plan: consulta el precio en el sitio oficial. Puedes hacerlo todo a mano.

- **🧠 IA:** Claude Code o Codex lee el kit, revisa tu computadora, instala con tu permiso y te acompaña en la prueba. Eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El kit en Python muestra las tareas, crea la ficha y exporta en una tabla los resultados ya publicados. El modelo descargado también se ejecuta en tu computadora, sin gastar tu plan.

## Qué incluye el kit

Este kit te ayuda a saber si vale la pena descargar Qwen4 en tu computadora y a probar, con las mismas tareas, si acierta en lo que necesitas. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Tabla de memoria](README.es.md)**: te dice, según la memoria de tu computadora, si vale la pena probar Qwen4 o empezar con un modelo más pequeño.
- **[Instrucción lista para tu IA](README.es.md)**: le pide a la IA que revise tu computadora, espere tu permiso para instalar y haga la prueba contigo.
- **[Cuatro tareas de prueba](exemplos/casos.json)**: pone a prueba hoja de cálculo, verificación de un dato, código e imagen, con la respuesta correcta o lo que debes revisar; la imagen la aportas tú.
- **[Ficha de la prueba](ferramentas/kit.py)**: crea una tabla con tres rondas por tarea, para que anotes aciertos, memoria y tiempo.

**Qué más incluye**

- **[Cifras para comparar](dados/comparativos.json)**: reúne resultados publicados de Qwen4 y de otros modelos, con su fuente, y el programa te los entrega en una tabla.
- **[Guía de la prueba (en portugués)](PLAYBOOK.md)**: explica la prueba en seis pasos, desde descargar el kit hasta comparar los resultados.

## Instalación técnica

1. Instala una versión actual de [Ollama](https://ollama.com/download) compatible con Qwen4. Deja al menos 45 GB libres en el SSD para el paquete y para tener margen.
2. Ejecuta el modelo cuantizado y fija el contexto de la sesión:

   ```console
   ollama run qwen4:35b-a3b-q4_K_M
   ```

   Dentro del chat, escribe `/set parameter num_ctx 4096` antes de enviar el primer prompt. Comprueba la configuración efectiva con `ollama ps` desde otra terminal. Escribe `/bye` para salir y `ollama stop qwen4:35b-a3b-q4_K_M` para liberar el modelo de la memoria.

3. Para elegir el archivo GGUF y ajustar la distribución de la memoria, usa una versión actual de llama.cpp. La [guía de Unsloth](https://unsloth.ai/docs/models/qwen4) documenta la tabla de n-gramas, las cuantizaciones y las versiones. Para empezar con una prueba de texto, usa el ejecutable actual:

   ```console
   llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M --host 127.0.0.1 -c 4096
   ```

   Consulta la URL local en la terminal. Comprueba si tu motor admite imágenes y vídeo. La ficha de Ollama indica compatibilidad con texto e imágenes para la etiqueta anterior. Ejecuta el servidor en tu equipo y mantén la conexión en la interfaz de bucle local.

4. Si te falta memoria, reduce el contexto y cierra otros procesos. Si el equipo empieza a usar de forma continua el espacio de intercambio en disco, elige una cuantización más pequeña u otro modelo. Para pruebas con textos cortos, desactiva las imágenes en la primera evaluación. Compara las puntuaciones con la misma cuantización antes de decidir.

## El proceso, de principio a fin

1. **Tú** compruebas la RAM, la VRAM y el espacio libre y eliges el modelo según la tabla.
2. **Tú** instalas el motor y ejecutas la prueba de texto anterior.
3. **El script** muestra los casos con `python3 ferramentas/kit.py casos`.
4. **El script** genera la ficha con `python3 ferramentas/kit.py ficha --modelo Qwen4-35B-A3B --quantizacao Q4_K_M --contexto 4096 > ensaio.csv`.
5. **Tú** repites cada caso tres veces en las mismas condiciones, compruebas la respuesta frente a la de referencia y registras el resultado, el pico de memoria y la mediana. Compara cada tarea por separado. Registra aparte la primera ejecución, que incluye la carga del modelo.
6. **El script** exporta los datos publicados con `python3 ferramentas/kit.py dados plotly` y `python3 ferramentas/kit.py dados indice`.

El script solo usa Python 3 y archivos locales. Los resultados de los gráficos proceden de los laboratorios indicados. La instalación del modelo depende de tu equipo. Los vídeos de Lives4 aparecerán en la guía tras su publicación.

## Fuentes oficiales y benchmarks primarios

- [Qwen Team · ficha de Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Alibaba · Qwen4-Max](https://docs.qwencloud.com/changelog/models)
- [Ollama · variantes de Qwen4](https://ollama.com/library/qwen4/tags)
- [llama.cpp · distribución GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [Unsloth · instalación de Qwen4](https://unsloth.ai/docs/models/qwen4)
- [Qwen · Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) y [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Google · Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B)
- [OpenAI · gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [OpenAI · GPT-6.2 Astra y Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- [Anthropic · Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- [Google · Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [Qwen Team · Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Tencent · pesos Hy4 flash](https://huggingface.co/tencent/Hy4-flash-base)
- [Thinking Machines · pesos Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Mistral · lanzamiento de los pesos Large 4](https://mistral.ai/news/mistral-large-4-oss/)
- [Plotly · DataAnalyticsBench](https://plotly.com/blog/qwen4-35b-a3b-plotly-data-analytics-bench/)
- [Artificial Analysis · resultados por modelo](https://artificialanalysis.ai/models/releases)
