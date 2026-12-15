"""Transcreve os vídeos da pasta entrada/ de uma oferta e apaga os vídeos.

    python transcrever.py "<pasta da oferta>"

Para cada vídeo em entrada/concorrentes/ e entrada/meus/ (ou solto em entrada/,
que conta como concorrente):
  - transcreve com Whisper (faster-whisper, CPU);
  - grava anuncios/NNN.md com a transcrição, a duração e a contagem de caracteres;
  - grava anuncios/NNN.jpg, um mosaico de 9 quadros, para reconhecer o formato;
  - apaga o vídeo (o MP4 não fica guardado).

Não repete anúncio: o mesmo arquivo (mesmo conteúdo) ou o mesmo texto (90% igual a
um anúncio que já está na pasta) vira "cópia" e não ganha número novo.

VSL em vídeo ou áudio:  python transcrever.py "<pasta da oferta>" --vsl
  transcreve cada vídeo de vsl/ para vsl/<nome>.md (com minutagem a cada ~30 s) e
  apaga o vídeo.

Modelo: large-v3-turbo. Para trocar: COPYANUNCIO_MODELO=small python transcrever.py ...
Para guardar os vídeos: --manter-video
"""
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import warnings

warnings.filterwarnings("ignore")

EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv", ".avi", ".mp3", ".m4a", ".wav", ".ogg", ".aac"}
SEMELHANCA_COPIA = 0.90


def hash_arquivo(caminho):
    h = hashlib.sha1()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def duracao(caminho):
    try:
        return float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", caminho],
            text=True).strip())
    except Exception:
        return 0.0


def mosaico(video, saida, dur):
    """9 quadros espalhados pelo vídeo num JPG 3x3 pequeno."""
    if dur <= 0:
        return False
    passo = max(dur / 10, 0.5)
    filtro = f"fps=1/{passo:.3f},scale=360:-2,tile=3x3"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", filtro, "-frames:v", "1",
                        "-q:v", "5", saida], capture_output=True)
    return r.returncode == 0 and os.path.exists(saida)


def carregar_modelo():
    from faster_whisper import WhisperModel
    nome = os.environ.get("COPYANUNCIO_MODELO", "large-v3-turbo")
    return WhisperModel(nome, device="cpu", compute_type="int8")


def ler_indice(pasta_anuncios):
    p = os.path.join(pasta_anuncios, ".indice.json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    return {"hashes": {}, "proximo": 1}


def gravar_indice(pasta_anuncios, indice):
    json.dump(indice, open(os.path.join(pasta_anuncios, ".indice.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


def textos_existentes(pasta_anuncios):
    out = {}
    for f in sorted(os.listdir(pasta_anuncios)):
        if re.fullmatch(r"\d{3}\.md", f):
            s = open(os.path.join(pasta_anuncios, f), encoding="utf-8").read()
            m = re.search(r"## Transcrição\n\n(.*?)(\n## |\Z)", s, re.S)
            if m:
                out[f[:3]] = m.group(1).strip()
    return out


def normal(t):
    return re.sub(r"[^\w ]", "", t.lower())


def achar_copia(texto, existentes):
    n = normal(texto)
    for k, t in existentes.items():
        if difflib.SequenceMatcher(None, n, normal(t)).ratio() >= SEMELHANCA_COPIA:
            return k
    return None


def anotar_copia(pasta_anuncios, original, arquivo, origem):
    p = os.path.join(pasta_anuncios, f"{original}.md")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"^copias: (\d+)$", lambda m: f"copias: {int(m.group(1)) + 1}", s, count=1, flags=re.M)
    linha = f"- `{arquivo}` ({origem})\n"
    if "\n## Cópias\n" in s:
        s = re.sub(
            r"(\n## Cópias\n\n(?:- .*\n)*)", lambda m: m.group(1) + linha, s, count=1)
    else:
        s = s.replace("\n## Análise\n", "\n## Cópias\n\n" + linha + "\n## Análise\n", 1)
    open(p, "w", encoding="utf-8").write(s)


def transcrever_vsl(pasta, manter):
    vsl = os.path.join(pasta, "vsl")
    os.makedirs(vsl, exist_ok=True)
    fila = [a for a in sorted(os.listdir(vsl)) if os.path.splitext(a)[1].lower() in EXT]
    if not fila:
        print("Nenhum vídeo ou áudio em vsl/.")
        return
    modelo = None
    for a in fila:
        caminho = os.path.join(vsl, a)
        if modelo is None:
            print("Carregando o Whisper (a primeira vez baixa o modelo)...", flush=True)
            modelo = carregar_modelo()
        dur = duracao(caminho)
        segs, _ = modelo.transcribe(caminho, language="pt", beam_size=5, vad_filter=True,
                                    condition_on_previous_text=False)
        blocos, atual, inicio = [], [], 0.0
        for sg in segs:
            if not atual:
                inicio = sg.start
            atual.append(sg.text.strip())
            if sg.end - inicio >= 30:
                blocos.append((inicio, " ".join(atual)))
                atual = []
        if atual:
            blocos.append((inicio, " ".join(atual)))
        blocos = [(t, re.sub(r"\s+", " ", x)) for t, x in blocos]
        corpo = "\n\n".join(f"[{int(t // 60):02d}:{int(t % 60):02d}] {x}" for t, x in blocos)
        texto = " ".join(x for _, x in blocos)
        saida = os.path.join(vsl, os.path.splitext(a)[0] + ".md")
        open(saida, "w", encoding="utf-8").write(
            f"---\narquivo: \"{a}\"\nduracao_s: {round(dur)}\ncaracteres: {len(texto)}\n---\n\n"
            f"# VSL — transcrição\n\n{corpo or '(sem fala)'}\n")
        if not manter:
            os.remove(caminho)
        print(f"vsl    {a}  {round(dur) // 60} min  {len(texto)} caracteres  -> {os.path.basename(saida)}", flush=True)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    pasta = os.path.abspath(os.path.expanduser(sys.argv[1]))
    manter = "--manter-video" in sys.argv
    if "--vsl" in sys.argv:
        if shutil.which("ffmpeg") is None:
            print("Falta o ffmpeg. No Mac: brew install ffmpeg")
            sys.exit(1)
        transcrever_vsl(pasta, manter)
        return
    entrada = os.path.join(pasta, "entrada")
    anuncios = os.path.join(pasta, "anuncios")
    os.makedirs(anuncios, exist_ok=True)
    if shutil.which("ffmpeg") is None:
        print("Falta o ffmpeg. No Mac: brew install ffmpeg")
        sys.exit(1)

    fila = []
    for raiz, dirs, arquivos in os.walk(entrada):
        dirs.sort()  # concorrentes antes de meus
        for a in sorted(arquivos):
            if os.path.splitext(a)[1].lower() in EXT:
                rel = os.path.relpath(raiz, entrada).split(os.sep)[0]
                origem = "meu" if rel.lower() in ("meus", "meu", "meus anuncios", "meus anúncios") else "concorrente"
                fila.append((os.path.join(raiz, a), origem))
    if not fila:
        print("Nenhum vídeo em entrada/. Arraste para entrada/concorrentes ou entrada/meus.")
        return

    indice = ler_indice(anuncios)
    existentes = textos_existentes(anuncios)
    modelo = None
    novos, copias = [], []

    for caminho, origem in fila:
        nome = os.path.basename(caminho)
        h = hash_arquivo(caminho)
        if h in indice["hashes"]:
            original = indice["hashes"][h]
            anotar_copia(anuncios, original, nome, origem)
            copias.append((nome, original))
            if not manter:
                os.remove(caminho)
            print(f"cópia  {nome} = anúncio {original}", flush=True)
            continue

        if modelo is None:
            print("Carregando o Whisper (a primeira vez baixa o modelo)...", flush=True)
            modelo = carregar_modelo()
        dur = duracao(caminho)
        segs, _ = modelo.transcribe(caminho, language="pt", beam_size=5, vad_filter=True,
                                    condition_on_previous_text=False)
        texto = " ".join(s.text.strip() for s in segs).strip()
        texto = re.sub(r"\s+", " ", texto)

        original = achar_copia(texto, existentes) if texto else None
        if original:
            indice["hashes"][h] = original
            anotar_copia(anuncios, original, nome, origem)
            copias.append((nome, original))
            gravar_indice(anuncios, indice)
            if not manter:
                os.remove(caminho)
            print(f"cópia  {nome} = anúncio {original} (mesmo texto)", flush=True)
            continue

        nid = f"{indice['proximo']:03d}"
        indice["proximo"] += 1
        tem_imagem = mosaico(caminho, os.path.join(anuncios, f"{nid}.jpg"), dur)
        pouca_fala = len(texto.split()) < 40
        md = f"""---
id: "{nid}"
origem: "{origem}"
arquivo: "{nome}"
duracao_s: {round(dur)}
caracteres: {len(texto)}
palavras: {len(texto.split())}
copias: 0
analisado: false
narrativa: ""
formato: ""
cta: ""
---

# Anúncio {nid}

{"![quadros](" + nid + ".jpg)" if tem_imagem else "(sem imagem)"}
{chr(10) + "> Pouca fala: o formato e a mensagem estão na imagem. Olhe o mosaico." + chr(10) if pouca_fala else ""}
## Transcrição

{texto or "(sem fala)"}

## Análise

(preenchida pela skill)
"""
        open(os.path.join(anuncios, f"{nid}.md"), "w", encoding="utf-8").write(md)
        indice["hashes"][h] = nid
        existentes[nid] = texto
        gravar_indice(anuncios, indice)
        if not manter:
            os.remove(caminho)
        novos.append(nid)
        print(f"novo   {nid}  {origem:<11} {round(dur):>3}s {len(texto):>5} caracteres  {nome}", flush=True)

    # limpa pastas vazias que sobraram dentro de entrada/
    for raiz, dirs, arqs in sorted(os.walk(entrada), reverse=True):
        if raiz not in (entrada, os.path.join(entrada, "concorrentes"), os.path.join(entrada, "meus")):
            try:
                os.rmdir(raiz)
            except OSError:
                pass
    print(f"FIM  novos: {', '.join(novos) or 'nenhum'}  |  cópias: {len(copias)}", flush=True)


if __name__ == "__main__":
    main()
