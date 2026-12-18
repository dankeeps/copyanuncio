"""Ferramentas da skill /copyanuncio. Só lê arquivos (nenhum comando apaga nada).

    python copia.py status  "<pasta da oferta>"
        anúncios, quantos faltam analisar, narrativas e formatos que apareceram

    python copia.py alvo    "<pasta da oferta>" --anuncio 003
    python copia.py alvo    "<pasta da oferta>" --narrativa "01 O Erro Terrível"
        quantos caracteres o anúncio novo deve ter (o do anúncio base, ou a média
        dos anúncios da oferta com aquela narrativa)

    python copia.py medir   "<arquivo.md>" [--alvo 1200]
        caracteres da fala de um roteiro (sem [marcações], sem a ficha) e se
        está dentro de ±10% do alvo

    python copia.py ctas    "<pasta da oferta>"
        CTAs dos anúncios analisados (com quantas vezes aparecem) e as usadas
        nos últimos anúncios criados, para não repetir

    python copia.py sortear "<pasta da oferta>" [--formato-do-mercado]
                            [--narrativa "<nome>"] [--formato "<nome>"]
        sorteia a combinação: anúncio base (a narrativa dele), formato e CTA,
        sem repetir combinação já criada. Com --narrativa, a base sai só dos
        anúncios com essa narrativa (se não houver, fica sem base e o alvo é a
        média da oferta). Com --formato, o formato fica fixo. Mostra também os
        elementos da oferta usados nos últimos criados, para variar.
"""
import json
import os
import random
import re
import sys
from collections import Counter

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOLERANCIA = 0.10


def frontmatter(caminho):
    s = open(caminho, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    d = {}
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] == '"':
                    v = v[1:-1]
                d[k.strip()] = v
    return d, s


def anuncios(pasta):
    pa = os.path.join(pasta, "anuncios")
    out = []
    if os.path.isdir(pa):
        for f in sorted(os.listdir(pa)):
            if re.fullmatch(r"\d{3}\.md", f):
                d, _ = frontmatter(os.path.join(pa, f))
                d["_arquivo"] = f
                out.append(d)
    return out


def criados(pasta):
    pc = os.path.join(pasta, "criados")
    out = []
    if os.path.isdir(pc):
        for f in sorted(os.listdir(pc)):
            if f.endswith(".md"):
                d, _ = frontmatter(os.path.join(pc, f))
                d["_arquivo"] = f
                out.append(d)
    return out


def num(v, padrao=0):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return padrao


def fala(texto):
    """Só o que é falado: tira frontmatter, a ficha, títulos e [marcações]."""
    texto = re.sub(r"^---\n.*?\n---\n", "", texto, flags=re.S)
    texto = re.split(r"\n## Ficha", texto)[0]
    linhas = []
    for l in texto.splitlines():
        l = l.strip()
        if not l or l.startswith("#") or l.startswith(">") or l.startswith("*Pessoa"):
            continue
        l = re.sub(r"\[[^\]]*\]", "", l).strip()
        l = re.sub(r"^\*\*?[^*]+\*\*?:?\s*$", "", l)  # rótulo de fala sozinho na linha
        if l:
            linhas.append(l)
    return re.sub(r"\s+", " ", " ".join(linhas)).strip()


def raiz_copy(pasta):
    return os.path.dirname(os.path.abspath(pasta))


def lista_formatos(pasta):
    nomes = []
    for d in (os.path.join(SKILL, "biblioteca", "formatos"), os.path.join(raiz_copy(pasta), "meus-formatos")):
        if os.path.isdir(d):
            nomes += [f[:-3] for f in sorted(os.listdir(d)) if f.endswith(".md") and f != "Formatos.md"]
    return nomes


def cmd_status(pasta):
    a = anuncios(pasta)
    falta = [x["id"] for x in a if x.get("analisado") != "true"]
    print(f"Anúncios: {len(a)} ({sum(1 for x in a if x.get('origem') == 'concorrente')} de concorrentes, "
          f"{sum(1 for x in a if x.get('origem') == 'meu')} seus) · cópias recebidas: {sum(num(x.get('copias')) for x in a)}")
    print(f"Faltam analisar: {', '.join(falta) or 'nenhum'}")
    nar = Counter(x.get("narrativa") for x in a if x.get("narrativa"))
    fmt = Counter(x.get("formato") for x in a if x.get("formato"))
    if nar:
        print("Narrativas:", " · ".join(f"{k} ({v})" for k, v in nar.most_common()))
    if fmt:
        print("Formatos:", " · ".join(f"{k} ({v})" for k, v in fmt.most_common()))
    of = os.path.join(pasta, "oferta.md")
    lida = os.path.exists(of) and frontmatter(of)[0].get("vsl_lida") == "true"
    print(f"VSL da oferta: {'lida (oferta.md preenchido)' if lida else 'ainda não lida'}")
    print(f"Anúncios criados: {len(criados(pasta))}")


def cmd_alvo(pasta, anuncio=None, narrativa=None):
    a = [x for x in anuncios(pasta) if num(x.get("caracteres")) > 0]
    if anuncio:
        x = next((x for x in a if x.get("id") == anuncio.zfill(3)), None)
        if not x:
            print(f"Anúncio {anuncio} não encontrado.")
            sys.exit(1)
        alvo = num(x["caracteres"])
        print(json.dumps({"alvo": alvo, "minimo": round(alvo * (1 - TOLERANCIA)), "maximo": round(alvo * (1 + TOLERANCIA)),
                          "base": f"anúncio {x['id']}"}, ensure_ascii=False))
        return
    grupo = [x for x in a if narrativa and x.get("narrativa", "").lower() == narrativa.lower()]
    base = f"média de {len(grupo)} anúncio(s) com a narrativa {narrativa}"
    if not grupo:
        grupo, base = a, f"média de todos os {len(a)} anúncios da oferta (nenhum com essa narrativa)"
    if not grupo:
        print("Ainda não há anúncios transcritos nesta oferta.")
        sys.exit(1)
    alvo = round(sum(num(x["caracteres"]) for x in grupo) / len(grupo))
    print(json.dumps({"alvo": alvo, "minimo": round(alvo * (1 - TOLERANCIA)), "maximo": round(alvo * (1 + TOLERANCIA)),
                      "base": base}, ensure_ascii=False))


def cmd_medir(arquivo, alvo=None):
    t = fala(open(arquivo, encoding="utf-8").read())
    out = {"caracteres": len(t), "palavras": len(t.split())}
    if alvo:
        alvo = int(alvo)
        out.update(alvo=alvo, minimo=round(alvo * (1 - TOLERANCIA)), maximo=round(alvo * (1 + TOLERANCIA)))
        out["dentro"] = out["minimo"] <= len(t) <= out["maximo"]
        if not out["dentro"]:
            out["ajuste"] = f"{'corte' if len(t) > alvo else 'acrescente'} uns {abs(len(t) - alvo)} caracteres"
    print(json.dumps(out, ensure_ascii=False))


def ctas_de(pasta):
    mercado = Counter(x.get("cta") for x in anuncios(pasta) if x.get("cta"))
    usadas = [x.get("cta") for x in criados(pasta) if x.get("cta")]
    return mercado, usadas


def cmd_ctas(pasta):
    mercado, usadas = ctas_de(pasta)
    print("CTAs do mercado (anúncios analisados):")
    for k, v in mercado.most_common():
        print(f"  {v}x  {k}")
    print("Usadas nos últimos 5 criados (não repetir):")
    for k in usadas[-5:]:
        print(f"  - {k}")


def cmd_sortear(pasta, do_mercado=False, narrativa=None, formato_fixo=None):
    a = [x for x in anuncios(pasta) if x.get("analisado") == "true" and x.get("narrativa")]
    of = os.path.join(pasta, "oferta.md")
    if not os.path.exists(of) or frontmatter(of)[0].get("vsl_lida") != "true":
        print("A VSL da oferta ainda não foi lida: o mecanismo e os elementos da oferta saem dela. "
              "Coloque a VSL em vsl/ e preencha oferta.md antes de criar.")
        sys.exit(1)
    if not a and not narrativa:
        print("Nenhum anúncio analisado ainda. Analise os anúncios antes de criar.")
        sys.exit(1)
    if narrativa:
        a = [x for x in a if x.get("narrativa", "").lower() == narrativa.lower()]
    feitos = {(x.get("base"), x.get("formato")) for x in criados(pasta)}
    if formato_fixo:
        formatos = [formato_fixo]
    elif do_mercado:
        formatos = sorted({f.strip() for x in anuncios(pasta) for f in x.get("formato", "").split("+") if f.strip()})
    else:
        formatos = lista_formatos(pasta)
    base = None
    if a:
        # anúncios com mais cópias (mais escalados) têm mais chance de ser a base
        pesos = [1 + num(x.get("copias")) + (1 if x.get("origem") == "concorrente" else 0) for x in a]
        for _ in range(200):
            base = random.choices(a, weights=pesos)[0]
            formato = random.choice(formatos)
            if (base["id"], formato) not in feitos:
                break
        alvo = num(base.get("caracteres"))
    else:
        formato = random.choice(formatos)
        todos = [num(x.get("caracteres")) for x in anuncios(pasta) if num(x.get("caracteres")) > 0]
        alvo = round(sum(todos) / len(todos)) if todos else 0
    mercado, usadas = ctas_de(pasta)
    livres = [c for c, _ in mercado.most_common() if c not in usadas[-5:]] or [c for c, _ in mercado.most_common()]
    elementos = [x.get("elemento") or x.get("curiosidade") for x in criados(pasta)]
    print(json.dumps({
        "anuncio_base": base["id"] if base else None,
        "narrativa": base.get("narrativa") if base else narrativa,
        "formato_do_anuncio_base": base.get("formato") if base else None,
        "formato_sorteado": formato,
        "alvo_caracteres": alvo,
        "faixa": [round(alvo * (1 - TOLERANCIA)), round(alvo * (1 + TOLERANCIA))],
        "ctas_sugeridas": livres[:3],
        "elementos_usados_nos_ultimos_5": [e for e in elementos[-5:] if e],
        "aviso": None if base else "nenhum anúncio analisado tem essa narrativa: siga as batidas da nota da narrativa; alvo = média da oferta",
    }, ensure_ascii=False, indent=1))


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, alvo_arg = sys.argv[1], sys.argv[2]
    resto = sys.argv[3:]

    def opc(nome):
        return resto[resto.index(nome) + 1] if nome in resto and resto.index(nome) + 1 < len(resto) else None

    if cmd == "status":
        cmd_status(alvo_arg)
    elif cmd == "alvo":
        cmd_alvo(alvo_arg, opc("--anuncio"), opc("--narrativa"))
    elif cmd == "medir":
        cmd_medir(alvo_arg, opc("--alvo"))
    elif cmd == "ctas":
        cmd_ctas(alvo_arg)
    elif cmd == "sortear":
        cmd_sortear(alvo_arg, "--formato-do-mercado" in resto, opc("--narrativa"), opc("--formato"))
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
