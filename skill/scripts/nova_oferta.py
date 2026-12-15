"""Cria (ou completa) a pasta do sistema e a pasta de uma oferta. Não apaga nada.

    python nova_oferta.py "<onde criar>" "<Nome da oferta>"

Cria <onde criar>/Copy Anúncio/ com LEIA-ME.md, minhas-narrativas/, meus-formatos/
e a pasta da oferta com vsl/, oferta.md, argumentos.md, entrada/concorrentes, entrada/meus,
anuncios/ e criados/. O que já existe fica como está.
"""
import os
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def copiar_modelo(nome, destino, oferta):
    if os.path.exists(destino):
        return
    s = open(os.path.join(SKILL, "modelo", nome), encoding="utf-8").read().replace("{{OFERTA}}", oferta)
    open(destino, "w", encoding="utf-8").write(s)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    onde = os.path.abspath(os.path.expanduser(sys.argv[1]))
    oferta = sys.argv[2].strip().replace("/", "-")
    raiz = onde if os.path.basename(onde) == "Copy Anúncio" else os.path.join(onde, "Copy Anúncio")
    pasta = os.path.join(raiz, oferta)
    for d in ("minhas-narrativas", "meus-formatos"):
        os.makedirs(os.path.join(raiz, d), exist_ok=True)
    for d in ("vsl", "entrada/concorrentes", "entrada/meus", "anuncios", "criados"):
        os.makedirs(os.path.join(pasta, d), exist_ok=True)
    copiar_modelo("LEIA-ME.md", os.path.join(raiz, "LEIA-ME.md"), oferta)
    copiar_modelo("oferta.md", os.path.join(pasta, "oferta.md"), oferta)
    copiar_modelo("argumentos.md", os.path.join(pasta, "argumentos.md"), oferta)
    print(raiz)
    print(pasta)


if __name__ == "__main__":
    main()
