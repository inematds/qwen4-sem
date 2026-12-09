#!/usr/bin/env python3
"""Gera os guias estáticos com um arquivo de texto por idioma."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://inematds.github.io/qwen4-sem/guia/"
REPO = "https://github.com/inematds/qwen4-sem"
ESC = html.escape


def carregar(caminho):
    return json.loads((ROOT / caminho).read_text(encoding="utf-8"))


dados = carregar("dados/comparativos.json")
caso = carregar("exemplos/casos.json")["casos"][0]["prompt"]
fontes = re.findall(
    r"\[([^\]]+)\]\((https://[^)]+)\)", (ROOT / "README.md").read_text().split("## Fontes oficiais")[1]
)
template = (ROOT / "guia/modelo.html").read_text(encoding="utf-8")


def secao(id_, rotulo, titulo, conteudo):
    return f'<section id="{id_}"><div class="wrap"><p class="rot">{rotulo}</p><h2>{titulo}</h2>{conteudo}</div></section>'


def grafico(linhas, maximo, indice=False):
    partes = []
    for nome, valor, *_ in sorted(linhas, key=lambda item: item[1], reverse=True):
        classe = " destaque" if nome.startswith("Qwen4-35B") else ""
        nota = f"{valor}" if indice else f"{valor}/{maximo}"
        partes.append(f'<li class="{classe.strip()}"><span>{ESC(nome)}</span><b>{nota}</b><div class="trilho"><i style="--w:{100 * valor / maximo:.2f}%"></i></div></li>')
    return '<ul class="grafico">' + "".join(partes) + "</ul>"


def gerar(lang):
    prefixo = "" if lang == "pt" else "../"
    t = carregar(f"dados/{lang}.json")
    if lang != "pt":
        original = carregar("dados/pt.json")
        for chave, texto in original.items():
            assert type(t[chave]) is type(texto), chave
            if isinstance(texto, list):
                assert len(t[chave]) == len(texto), chave
    t = {k: [ESC(x) for x in v] if isinstance(v, list) else ESC(v) for k, v in t.items()}
    s = t["resumo"]
    secoes = [secao("resumo", *s[:2], f"<p>{s[2]}</p>")]
    p = t["passos"]
    passos = "".join(f"<li><h3>{p[i]}</h3><p>{p[i+1]}</p></li>" for i in range(2, len(p), 2))
    secoes.append(secao("passos", *p[:2], f'<img class="grade" src="{prefixo}assets/grade.jpg" alt=""><ol class="passos">{passos}</ol>'))
    m = t["maquina"]
    botoes = "".join(f'<button type="button" aria-pressed="{str(i == 0).lower()}" aria-controls="hw-{i}" data-hw="{i}">{item}</button>' for i, item in enumerate(m[3:7]))
    respostas = "".join(f'<p id="hw-{i}" class="hw" aria-live="polite">{item}</p>' for i, item in enumerate(m[7:]))
    secoes.append(secao("maquina", *m[:2], f'<p>{m[2]}</p><div class="opcoes">{botoes}</div>{respostas}'))
    q = t["questoes"]
    secoes.append(secao("questoes", *q[:2], f"<p>{q[2]}</p><h3>{q[3]}</h3><p>{q[4]}</p>"))
    f = t["familia"]
    linhas = "".join(f"<dt>{f[i]}</dt><dd>{f[i+1]}</dd>" for i in range(2, len(f), 2))
    secoes.append(secao("familia", *f[:2], f'<dl class="familia">{linhas}</dl>'))
    p = t["pratica"]
    readme = "README.md" if lang == "pt" else f"README.{lang}.md"
    secoes.append(secao("comecar", *p[:2], f'''<p>{p[2]}</p><pre id="prompt">{ESC(caso)}</pre><button id="copy" class="btn" data-ok="{p[4]}" data-error="{p[5]}">{p[3]}</button><span id="status" role="status"></span><p class="links"><a href="{REPO}/blob/main/{readme}">{p[6]}</a> · <a href="{REPO}/blob/main/PLAYBOOK.md">{p[7]}</a> · <a href="{REPO}">{p[8]}</a></p>'''))
    v = t["video"]
    secoes.append(secao("video", *v[:2], f'<p>{v[2]}</p><!-- VIDEO:{lang} -->'))
    med = t["medido"]
    plotly = dados["plotly"]
    def moeda(valor):
        custo = f"{valor:.2f}"
        return custo if lang == "en" else custo.replace(".", ",")

    numeros = "".join(f'<tr><th scope="row">{ESC(n)}</th><td>{v}/43</td><td>{s} s</td><td>US$ {moeda(c)}</td></tr>' for n, v, s, c in plotly["modelos"])
    graf = grafico(plotly["modelos"], 43)
    tab = f'<div class="tabela"><table><thead><tr>{"".join(f"<th>{x}</th>" for x in med[6:10])}</tr></thead><tbody>{numeros}</tbody></table></div>'
    ind = dados["indice"]
    graf2 = grafico(ind["modelos"], 100, True)
    secoes.append(secao("medido", *med[:2], f'<div class="painel"><h3>{med[2]}</h3>{graf}{tab}<p>{med[3]}</p><a href="{plotly["fonte"]}">{med[12]}</a></div><div class="painel"><h3>{med[4]}</h3>{graf2}<p>{med[5]}</p><a href="{ind["fonte"]}">{med[12]}</a></div>'))
    faq = t["faq"]
    detalhes = "".join(f"<details><summary>{faq[i]}</summary><p>{faq[i+1]}</p></details>" for i in range(1, len(faq), 2))
    secoes.append(secao("perguntas", faq[0], faq[1], detalhes))
    links = "".join(f'<li><a href="{ESC(url)}">{ESC(label)}</a></li>' for label, url in fontes)
    secoes.append(secao("fontes", *t["fontes"], f'<ul class="fontes">{links}</ul>'))
    idiomas = "".join(f'<a hreflang="{l}" href="{prefixo + ("" if l == "pt" else l + "/") or "./"}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>' for l in ("pt", "en", "es"))
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{"" if l == "pt" else l + "/"}">' for l in ("pt", "en", "es"))
    nav = "".join(f'<a href="#{k}">{n}</a>' for k,n in zip(("maquina","medido","video","fontes"),t["nav"]))
    batidas = "".join(f"<span>{x}</span>" for x in t["batidas"])
    banner = "assets/banner.jpg" if lang == "pt" else f"assets/banner-{lang}.jpg"
    valores = {
        "lang": lang, "titulo": t["titulo"], "lead": t["lead"], "alternates": alternates,
        "idiomas": idiomas, "nav": nav, "batidas": batidas, "cta1": t["cta"][0], "cta2": t["cta"][1],
        "banner": prefixo + banner,
        "asset": prefixo + "assets/", "secoes": "\n".join(secoes), "fecho": t["fecho"],
    }
    destino = ROOT / "guia" / ("" if lang == "pt" else lang)
    destino.mkdir(parents=True, exist_ok=True)
    saida = destino / "index.html"
    anterior = saida.read_text() if saida.exists() else ""
    pagina = re.sub(r"\{\{(\w+)\}\}", lambda m: valores[m[1]], template)
    # The publisher inserts embeds inside these markers after the videos reach the queue.
    bloco = re.search(r"<!-- PUBLICADOS -->.*?<!-- /PUBLICADOS -->", anterior, re.S)
    if bloco:
        pagina = pagina.replace(f"<!-- VIDEO:{lang} -->", f"<!-- VIDEO:{lang} -->{bloco[0]}")
    saida.write_text(pagina, encoding="utf-8")


if __name__ == "__main__":
    for locale in ("pt", "en", "es"):
        if (ROOT / "dados" / f"{locale}.json").exists():
            gerar(locale)
