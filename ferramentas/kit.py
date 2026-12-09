#!/usr/bin/env python3
"""Consulta os dados e gera uma ficha de ensaio. A execução é inteiramente offline."""
import argparse
import csv
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def carregar(caminho):
    return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="acao", required=True)
    dados = sub.add_parser("dados", help="Exporta um benchmark em CSV")
    dados.add_argument("grupo", choices=["plotly", "indice"])
    ficha = sub.add_parser("ficha", help="Gera uma ficha CSV para registrar medições")
    ficha.add_argument("--modelo", required=True)
    ficha.add_argument("--quantizacao", required=True)
    ficha.add_argument("--contexto", type=int, choices=[4096, 8192, 16384, 32768], required=True)
    sub.add_parser("casos", help="Mostra os prompts e gabaritos")
    args = parser.parse_args()
    saida = csv.writer(sys.stdout, lineterminator="\n")
    if args.acao == "dados":
        grupo = carregar("dados/comparativos.json")[args.grupo]
        campos = {
            "plotly": ["modelo", "acertos_de_43", "mediana_s", "rodada_usd"],
            "indice": ["modelo_e_esforco", "indice_pontos", "pesos_abertos"],
        }
        saida.writerow([*campos[args.grupo], "fonte"])
        saida.writerows([*linha, grupo["fonte"]] for linha in grupo["modelos"])
    elif args.acao == "ficha":
        saida.writerow([
            "caso", "modelo", "quantizacao", "contexto_tokens", "runtime_versao",
            "hardware", "repeticao", "primeiro_token_s", "geracao_tokens_s",
            "pico_ram_gib", "pico_vram_gib", "acerto", "observacoes",
        ])
        for caso in carregar("exemplos/casos.json")["casos"]:
            for repeticao in range(1, 4):
                saida.writerow([
                    caso["id"], args.modelo, args.quantizacao, args.contexto, "",
                    "", repeticao, "", "", "", "", "", "",
                ])
    else:
        print(json.dumps(carregar("exemplos/casos.json"), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
