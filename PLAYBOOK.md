# Playbook · Qwen4 Sem

Monte um ensaio local que responde a duas perguntas separadas. O modelo cabe com folga? Ele acerta o que você precisa?

```text
Máquina → motor e variante → contexto fixo → três repetições → ficha CSV
Dados públicos → comparativos.json → gráficos e exportação CSV
```

1. **Você** obtém o kit e entra na pasta.

   ```console
   git clone https://github.com/inematds/qwen4-sem.git
   cd qwen4-sem
   python3 ferramentas/kit.py casos
   ```

   A saída mostra os prompts e gabaritos de `planilha`, `fonte`, `codigo` e `imagem`. A exportação exige apenas Python 3. A execução do modelo exige RAM, disco e um motor compatível conforme o README. O kit é gratuito. Energia e hardware são custos da sua máquina.

2. **Você** inventaria a máquina. No Linux, `free -h` mostra RAM e `df -h .` mostra espaço livre. Em NVIDIA, `nvidia-smi` mostra o uso da GPU. No Windows, veja a aba Desempenho do Gerenciador de Tarefas. No Mac, confira a pressão de memória no Monitor de Atividade. Guarde a versão do driver, do motor e a tag ou o hash do arquivo.
3. **Você** carrega a variante indicada no README com um contexto de 4.096. Valide primeiro uma conversa curta. Se falhar no carregamento, procure incompatibilidade da versão do motor, espaço em disco, pressão de memória ou falta de suporte ao modelo escolhido.
4. **O script** prepara o CSV:

   ```console
   python3 ferramentas/kit.py ficha --modelo Qwen4-35B-A3B --quantizacao Q4_K_M --contexto 4096 > ensaio.csv
   ```

   Confira 13 linhas, incluindo o cabeçalho. A ficha distingue segundos até o primeiro token de tokens gerados por segundo.
5. **Você** roda três vezes cada caso. Use a mesma temperatura, limite de saída, motor e arquivo, quando possível. Registre mudanças de configuração. Compare medianas dos tempos e acertos por caso. Repita com 8.192 tokens apenas se a configuração inicial tiver margem.
6. **O script** publica os números de referência em CSV:

   ```console
   python3 ferramentas/kit.py dados plotly
   python3 ferramentas/kit.py dados indice
   ```

   A primeira saída tem seis linhas incluindo o cabeçalho. A segunda tem oito. Resultados hospedados e ensaios locais têm condições diferentes.

## Arquivos

- `dados/comparativos.json` guarda os valores publicados e a data de consulta.
- `exemplos/casos.json` contém os prompts e os gabaritos.
- `ferramentas/kit.py` exporta comparativos e cria a ficha.
- `guia/` contém a página e os gráficos.

Rode sob demanda. Guarde o CSV da sua máquina junto da versão do modelo. Se for comparar uma quantização mais agressiva, repita o conjunto inteiro. Se for comparar um serviço remoto, use casos fictícios e registre provedor, versão e esforço.
