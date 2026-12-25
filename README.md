# Qwen4 Sem — Veja se o Qwen4 cabe no seu computador antes de baixar

[![Qwen4 na sua máquina?](guia/assets/banner.jpg)](https://inematds.github.io/qwen4-sem/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

<!-- VIDEOS-LIVES4 -->
**Vídeos do Lives4** · [Edição 16:9](https://www.youtube.com/watch?v=JJmogs5jDwo) · [Short 9:16](https://www.youtube.com/watch?v=2wg2SMrQrLo)
<!-- /VIDEOS-LIVES4 -->

## O que é

**Você quer usar uma IA forte no seu computador, sem enviar seus textos para fora, e não quer baixar 37 GB à toa.** Este kit gratuito traz três coisas:

- **a tabela da máquina**: pela memória do seu computador, diz se vale tentar o Qwen4 ou um modelo menor;
- **o ensaio**: quatro tarefas com a resposta certa e uma ficha para anotar acerto, memória e tempo;
- **os comparativos**: dois gráficos com resultados publicados do Qwen4 contra versões anteriores, outros modelos abertos e serviços pagos.

O kit não instala nada sozinho: a sua IA (Claude Code ou Codex) faz isso com o seu sim.

O Qwen4-35B-A3B da Alibaba tem pesos públicos sob Apache 2.0 e aceita texto, imagens e vídeo na arquitetura original. O nome **qwen4-sem** identifica o projeto do INEMA. O modelo é o **Qwen4-35B-A3B**.

📖 Guia de uso (landing + passo a passo): **https://inematds.github.io/qwen4-sem/guia/** · [Playbook](PLAYBOOK.md)

### Para começar, cole este pedido na sua IA

> Leia o repositório https://github.com/inematds/qwen4-sem (o README, o PLAYBOOK.md e a pasta ferramentas). Confira a memória (RAM), a memória da placa de vídeo e o espaço livre do meu computador e me diga, em linguagem simples e pela tabela do README, se vale tentar o Qwen4-35B-A3B ou um modelo menor. Não instale nem mude nada antes do meu sim. Com o meu sim: instale o motor indicado, baixe o modelo com contexto de 4.096 tokens e faça um teste curto. Depois rode comigo as quatro tarefas do kit, três vezes cada, preencha a ficha com acerto, pico de memória e tempo, e me explique o resultado. No fim, tire o modelo da memória.

---

## Antes de baixar

| Máquina | Ponto de partida |
|---|---|
| 8–16 GB de memória total | Escolha um modelo menor, como Qwen3.5-4B, antes de tentar o Qwen4. |
| 24–32 GB de memória total | Prefira um Qwen menor ou um Gemma menor. O arquivo de 37 GB excede a memória total dessa faixa. |
| 16–24 GB de VRAM e 64 GB de RAM | Consulte uma configuração híbrida que comprove suporte à tabela n-grama. Parte fica na RAM ou no SSD, conforme o motor. Comece em 4K e verifique o uso real. |
| 48–64 GB de memória unificada, ou uma workstation com GPU de 48 GB | Faixa para experimentar Q4 com contexto inicial baixo. Reserve espaço para o sistema, cache e processos em execução. |

As faixas orientam a escolha. São estimativas de configuração. Os **37 GB** são o tamanho do download Q4_K_M listado pelo Ollama. O modelo usa 35 bilhões de parâmetros no núcleo, com cerca de 3 bilhões ativos por token, além de 20 bilhões na tabela de n-gramas e 2 bilhões no módulo MTP, usado para propor vários tokens. O contexto anunciado chega a cerca de 1 milhão de tokens. Inicie com 4.096 ou 8.192. Windows e Linux usam RAM e VRAM separadas em placas dedicadas. No Apple Silicon a memória é compartilhada.

## Quanto custa

O guia, o kit e o modelo são gratuitos, e rodar o modelo no seu computador não tem cobrança por uso. Você arca com a máquina e a energia. Se pedir ajuda ao Claude Code ou ao Codex, gasta o limite do seu plano: confira o preço no site oficial. Dá para fazer tudo à mão.

- **🧠 IA:** O Claude Code ou o Codex lê o kit, confere sua máquina, instala com o seu sim e acompanha o ensaio. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O kit em Python mostra as tarefas, cria a ficha e exporta em tabela os resultados já publicados. O modelo baixado também roda na sua máquina, sem gastar o plano.

## O que vem no kit

Este kit serve para você saber se vale baixar o Qwen4 no seu computador e testar, com tarefas iguais, se ele acerta o que você precisa. Para isso, você recebe:

**As peças principais**

- **[Tabela da máquina](README.md)**: mostra, pela memória do computador, se vale tentar o Qwen4 ou começar por um modelo menor.
- **[Pedido pronto para a sua IA](README.md)**: pede à IA que confira a máquina, espere o seu sim para instalar e faça o ensaio com você.
- **[Quatro tarefas de teste](exemplos/casos.json)**: testa planilha, leitura de fonte, código e imagem, com a resposta certa ou o que conferir; a imagem é você quem fornece.
- **[Ficha do ensaio](ferramentas/kit.py)**: cria uma tabela com três rodadas por tarefa, para você anotar acerto, memória e velocidade.

**O que vem junto**

- **[Números para comparar](dados/comparativos.json)**: reúne resultados publicados do Qwen4 e de outros modelos, com a fonte, e o programa os entrega em tabela.
- **[Playbook do ensaio](PLAYBOOK.md)**: explica o ensaio em seis passos, de baixar o kit a comparar os resultados.

## Instalação técnica

1. Instale uma versão atual do [Ollama](https://ollama.com/download) compatível com Qwen4. Tenha pelo menos 45 GB livres no SSD para o pacote abaixo e espaço de manobra.
2. Rode o modelo quantizado e fixe o contexto na sessão:

   ```console
   ollama run qwen4:35b-a3b-q4_K_M
   ```

   Dentro do chat, digite `/set parameter num_ctx 4096` antes do primeiro prompt. Confira a configuração real com `ollama ps` em outro terminal. Digite `/bye` para sair e `ollama stop qwen4:35b-a3b-q4_K_M` para descarregar o modelo.

3. Para escolher o arquivo GGUF e ajustar a distribuição de memória, use uma versão atual do llama.cpp. A [receita Unsloth](https://unsloth.ai/docs/models/qwen4) documenta a tabela n-grama, quantizações e versões. Exemplo inicial em texto com o executável atual:

   ```console
   llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M --host 127.0.0.1 -c 4096
   ```

   Leia no terminal a URL local. Confira o suporte à imagem e ao vídeo do seu motor. A ficha do Ollama anuncia texto e imagem para a tag acima. Serve em máquina local e mantenha a conexão em loopback.

4. Se faltar memória, reduza o contexto e feche outras cargas. Se o computador começar a usar troca em disco de forma contínua, escolha uma quantização menor ou outro modelo. Para texto curto, desative imagens no ensaio inicial. Compare as notas com a mesma quantização antes de decidir.

## O processo, do início ao fim

1. **Você** confere RAM, VRAM e espaço livre e escolhe o modelo pela tabela.
2. **Você** instala o motor e executa o teste de texto acima.
3. **O script** exibe os casos com `python3 ferramentas/kit.py casos`.
4. **O script** gera a ficha com `python3 ferramentas/kit.py ficha --modelo Qwen4-35B-A3B --quantizacao Q4_K_M --contexto 4096 > ensaio.csv`.
5. **Você** repete cada caso três vezes nas mesmas condições, mede e registra o gabarito, o pico de memória e a mediana. Compare as tarefas individualmente. Separe a primeira execução, que inclui o carregamento.
6. **O script** exporta os dados publicados com `python3 ferramentas/kit.py dados plotly` e `python3 ferramentas/kit.py dados indice`.

O script usa somente Python 3 e arquivos locais. Os resultados dos gráficos vêm dos laboratórios indicados. A instalação do modelo depende da sua máquina. Os vídeos do Lives4 entram no guia após a publicação.

## Fontes oficiais e benchmarks primários

- [Qwen Team · cartão Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Alibaba · Qwen4-Max](https://docs.qwencloud.com/changelog/models)
- [Ollama · variantes Qwen4](https://ollama.com/library/qwen4/tags)
- [llama.cpp · distribuição GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [Unsloth · instalação Qwen4](https://unsloth.ai/docs/models/qwen4)
- [Qwen · Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) e [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Google · Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B)
- [OpenAI · gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [OpenAI · GPT-6.2 Astra e Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- [Anthropic · Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- [Google · Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [Qwen Team · Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Tencent · pesos Hy4 flash](https://huggingface.co/tencent/Hy4-flash-base)
- [Thinking Machines · pesos Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Mistral · lançamento dos pesos Large 4](https://mistral.ai/news/mistral-large-4-oss/)
- [Plotly · DataAnalyticsBench](https://plotly.com/blog/qwen4-35b-a3b-plotly-data-analytics-bench/)
- [Artificial Analysis · resultados por modelo](https://artificialanalysis.ai/models/releases)
