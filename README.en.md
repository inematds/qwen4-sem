# Qwen4 Sem — Check whether Qwen4 fits on your computer before you download it

[![Qwen4 on your machine?](guia/assets/banner-en.jpg)](https://inematds.github.io/qwen4-sem/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

<!-- VIDEOS-LIVES4 -->
**Lives4 videos (in Portuguese)** · [Widescreen edition](https://www.youtube.com/watch?v=JJmogs5jDwo) · [Vertical Short](https://www.youtube.com/watch?v=2wg2SMrQrLo)
<!-- /VIDEOS-LIVES4 -->

## What it is

**You want to use a strong AI on your own computer, without sending your texts anywhere, and you don't want to download 37 GB for nothing.** This free kit brings three things:

- **the machine table**: based on your computer's memory, it tells you whether Qwen4 is worth a try or a smaller model fits better;
- **the test run**: four tasks with the right answer and a worksheet to record accuracy, memory and time;
- **the comparisons**: two charts with published results of Qwen4 against earlier versions, other open models and paid services.

The kit installs nothing on its own: your AI (Claude Code or Codex) does that once you say yes.

Alibaba's Qwen4-35B-A3B has publicly available weights under Apache 2.0, and its original architecture supports text, images and video. **qwen4-sem** is the name of the INEMA project. The model is **Qwen4-35B-A3B**.

📖 User guide (landing + step by step): **https://inematds.github.io/qwen4-sem/guia/en/** · [Playbook (in Portuguese)](PLAYBOOK.md)

### To get started, paste this request into your AI

> Read the repository https://github.com/inematds/qwen4-sem (the README, PLAYBOOK.md and the ferramentas folder). Check my computer's memory (RAM), graphics card memory and free disk space, and tell me in plain language, using the README table, whether Qwen4-35B-A3B is worth trying or a smaller model is better. Do not install or change anything before I say yes. Once I say yes: install the recommended engine, download the model with a 4,096-token context and run a short test. Then run the kit's four tasks with me, three times each, fill in the worksheet with accuracy, peak memory and time, and explain the result. At the end, unload the model from memory.

---

## Before you download

| Machine | Starting point |
|---|---|
| 8–16 GB of total memory | Choose a smaller model, such as Qwen3.5-4B, before trying Qwen4. |
| 24–32 GB of total memory | Choose a smaller Qwen or Gemma model. The 37 GB file exceeds the total memory in this range. |
| 16–24 GB of VRAM and 64 GB of RAM | Look for a hybrid setup with verified support for the n-gram table. Part of the model resides in RAM or on the SSD, depending on the runtime. Start with a 4K context and check actual memory usage. |
| 48–64 GB of unified memory, or a workstation with a 48 GB GPU | Try Q4 with a small context window to start. Leave room for the operating system, cache, and running processes. |

These ranges are estimates to help you choose a setup. The **37 GB** figure is the download size Ollama lists for Q4_K_M. The model has 35 billion parameters in its core, with about 3 billion active per token. It also has 20 billion parameters in the n-gram table and 2 billion in the MTP module, which proposes multiple tokens. The advertised context window is about 1 million tokens. Start with 4,096 or 8,192. On Windows and Linux, dedicated GPUs have VRAM separate from system RAM. Apple Silicon uses shared memory.

## How much it costs

The guide, the kit, and the model are free, and running the model on your computer has no usage fees. You cover the cost of your own equipment and electricity. If you ask Claude Code or Codex for help, it uses your plan's limit: check the price on the official website. You can do everything by hand.

- **🧠 AI:** Claude Code or Codex reads the kit, checks your computer, installs with your permission, and guides you through the test. This uses your plan's limit.
- **⚙️ Software, no AI:** The Python kit shows the tasks, creates the results sheet, and exports the published comparison results as a table. The downloaded model also runs on your computer, without using your plan.

## What’s in the kit

This kit helps you decide whether Qwen4 is worth downloading to your computer and test, using the same tasks each time, whether it gets right what you need. Here’s what you get:

**The main pieces**

- **[Memory guide](README.en.md)**: shows, based on your computer's memory, whether to try Qwen4 or start with a smaller model.
- **[Ready-made prompt for your AI](README.en.md)**: asks the AI to check your computer, wait for your permission to install, and run the hands-on test with you.
- **[Four test tasks](exemplos/casos.json)**: tests a spreadsheet, fact-checking, code, and an image, with the expected answer or what to check; you provide the image.
- **[Results sheet](ferramentas/kit.py)**: creates a table with three runs per task, so you can record accuracy, memory use, and time.

**What else is included**

- **[Numbers to compare](dados/comparativos.json)**: gathers published results for Qwen4 and other models, with sources, and the program delivers them in a table.
- **[Test playbook (in Portuguese)](PLAYBOOK.md)**: explains the hands-on test in six steps, from downloading the kit to comparing the results.

## Technical installation

1. Install a current version of [Ollama](https://ollama.com/download) that supports Qwen4. Keep at least 45 GB free on your SSD for the package below and some extra working space.
2. Run the quantized model and set the context size for the session.

   ```console
   ollama run qwen4:35b-a3b-q4_K_M
   ```

   In the chat, enter `/set parameter num_ctx 4096` before your first prompt. Check the actual settings with `ollama ps` in another terminal. Enter `/bye` to exit and `ollama stop qwen4:35b-a3b-q4_K_M` to unload the model.

3. To choose a GGUF file and adjust how memory is allocated, use a current version of llama.cpp. The [Unsloth setup guide](https://unsloth.ai/docs/models/qwen4) documents the n-gram table, quantization options, and versions. Use the following command to run an initial text test with the current executable.

   ```console
   llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M --host 127.0.0.1 -c 4096
   ```

   Look for the local URL in the terminal output. Check whether your runtime supports images and video. Ollama lists text and image support for the tag above. Run the server on your local machine and keep the connection on the loopback interface.

4. If you run low on memory, reduce the context size and close other workloads. If your computer starts swapping to disk continuously, choose a smaller quantization or a different model. For short text tasks, disable images in the initial test. Compare scores using the same quantization before deciding.

## The process, from start to finish

1. **You** check RAM, VRAM, and free disk space, then use the table to choose a model.
2. **You** install the runtime and run the text test above.
3. **The script** displays the test cases with `python3 ferramentas/kit.py casos`.
4. **The script** generates the worksheet with `python3 ferramentas/kit.py ficha --modelo Qwen4-35B-A3B --quantizacao Q4_K_M --contexto 4096 > ensaio.csv`.
5. **You** run each case three times under the same conditions, score the answers against the answer key, and record peak memory usage and the median. Compare tasks individually. Track the first run separately because it includes model loading.
6. **The script** exports the published data with `python3 ferramentas/kit.py dados plotly` and `python3 ferramentas/kit.py dados indice`.

The script uses only Python 3 and local files. The results in the charts come from the labs listed below. Model installation depends on your hardware. The Lives4 videos will be linked from the guide after publication.

## Official sources and primary benchmarks

- [Qwen Team · Qwen4-35B-A3B model card](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Alibaba · Qwen4-Max](https://docs.qwencloud.com/changelog/models)
- [Ollama · Qwen4 variants](https://ollama.com/library/qwen4/tags)
- [llama.cpp · GGUF distribution](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [Unsloth · Qwen4 installation](https://unsloth.ai/docs/models/qwen4)
- [Qwen · Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) and [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Google · Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26b-a4b)
- [OpenAI · gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [OpenAI · GPT-6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- [Anthropic · Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- [Google · Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [Qwen Team · Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Tencent · Hy4 flash weights](https://huggingface.co/tencent/Hy4-flash-base)
- [Thinking Machines · Inkling 2 Mini weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Mistral · Large 4 weights release](https://mistral.ai/news/mistral-large-4-oss/)
- [Plotly · DataAnalyticsBench](https://plotly.com/blog/qwen4-35b-a3b-plotly-data-analytics-bench/)
- [Artificial Analysis · results by model](https://artificialanalysis.ai/models/releases)
