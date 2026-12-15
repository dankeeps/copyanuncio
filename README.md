# /copyanuncio — skill do Claude Code

Sistema de criação de copy de anúncio. Todo anúncio é feito de três peças:

| Peça | O que é |
|---|---|
| **Argumentos** | dores, desejos, promessas, soluções comuns, crenças, provas, mecanismo, ganchos e CTAs |
| **Narrativa** | a estrutura do anúncio, a ordem das batidas |
| **Formato** | o envelope visual: quem aparece, o que a câmera mostra |

Os argumentos são do mercado: os concorrentes usam os mesmos. O **mecanismo** e os **elementos de curiosidade** ("as 3 palavras", "o ingrediente de 7 segundos") são da sua oferta: saem da **sua VSL**. As provas próprias também, para não ficar igual a todo mundo.

A skill já vem com **31 narrativas e 53 formatos validados**.

## Instalar

Precisa do [Claude Code](https://claude.com/claude-code), do `git` e do Python 3 (já vem no Mac). O instalador também instala o `ffmpeg` (pelo Homebrew) e o Whisper, que transcreve os vídeos no seu computador.

```bash
git clone https://github.com/dankeeps/copyanuncio.git && cd copyanuncio && ./instalar.sh
```

Abra o Claude Code e digite `/copyanuncio`.

## Como funciona

**1. Oferta e pasta.** Na primeira vez, a skill pergunta o nome da oferta e onde criar a pasta (Documentos, Mesa, Downloads ou outro lugar). Ela cria a pasta **Copy Anúncio**. **Não apague essa pasta**: é nela que fica todo o sistema.

```
Copy Anúncio/
  minhas-narrativas/    narrativas que você criar
  meus-formatos/        formatos que você criar
  <Sua oferta>/
    vsl/                a sua VSL (texto, documento ou vídeo)
    oferta.md           o que a skill tirou da VSL: promessa, mecanismo, curiosidade, provas
    entrada/
      concorrentes/     arraste aqui os vídeos dos concorrentes
      meus/             arraste aqui os seus vídeos
    anuncios/           transcrição e análise de cada anúncio
    argumentos.md       o mapa de argumentos
    criados/            os anúncios que a skill escreveu
```

**2. Mandar a VSL.** Cole o texto no chat, mande o link do Google Docs ou arraste o arquivo (texto, PDF, Word ou o vídeo) para `vsl/`. A skill tira dela, com as frases do jeito que estão na VSL:
- a promessa principal;
- o mecanismo do problema e o da solução;
- os **elementos de curiosidade**: o que a VSL nomeia e segura para depois ("as 3 palavras", "o erro que 9 em 10 cometem");
- as suas provas.

Ela mostra a lista e pergunta se falta algum elemento. Sem a VSL, a skill não cria anúncio.

**3. Subir anúncios.** Arraste os vídeos para `entrada/` e avise a skill. Ela:
- transcreve cada vídeo e **apaga o vídeo** (só o texto e um mosaico de 9 quadros ficam);
- reconhece anúncio repetido e não conta duas vezes (muita cópia = anúncio escalado);
- marca a **narrativa** e o **formato** de cada anúncio;
- atualiza o **mapa de argumentos** sem repetir nada: a mesma ideia entra uma vez só, e a coluna "Anúncios" mostra quantos usam. Nada é escrito, tudo é extraído do que foi falado.

Pode subir anúncios novos quando quiser: o mapa vai acumulando.

**4. Criar anúncio.** Peça "cria um anúncio" (ou cinco). A skill sorteia a combinação, sem repetir uma que já fez:
- a **narrativa** de um dos anúncios analisados (a estrutura dele, batida por batida);
- **argumentos** do mapa;
- o **mecanismo** e um **elemento de curiosidade** da sua VSL, no lugar onde o anúncio base falava os dele. A curiosidade aparece sem ser revelada: o anúncio abre, a VSL fecha;
- um **formato** da biblioteca.

E segue duas regras:
- **Mesmo tamanho:** o anúncio novo tem os caracteres do anúncio base (±10%), medidos por script.
- **CTA variada:** usa as chamadas que os concorrentes usam e nunca repete a dos últimos 5 anúncios criados.

Você também pode escolher: "cria um anúncio com a narrativa O Erro Terrível no formato POV".

## Narrativas e formatos próprios

Peça "cria uma narrativa" ou "salva esse formato". Eles ficam em `minhas-narrativas/` e `meus-formatos/` da sua pasta e valem para todas as ofertas. Se um anúncio que você subir não se encaixar em nenhuma narrativa ou formato que já existe, a skill cria um novo ali e avisa.

## Atualizar a biblioteca

Quando avisarmos que há narrativas e formatos novos:

```bash
cd copyanuncio && git pull && ./instalar.sh
```

A sua pasta **Copy Anúncio** não é tocada.

## O que tem aqui

```
skill/
  SKILL.md                  instruções que o Claude segue
  biblioteca/
    narrativas/             31 narrativas + índice (Narrativas.md)
    formatos/               53 formatos + índice (Formatos.md)
    vicios-de-ia.md         jeitos de escrever que denunciam texto de IA
  modelo/                   LEIA-ME, oferta.md e argumentos.md de cada oferta nova
  scripts/
    nova_oferta.py          cria a pasta do sistema e a da oferta
    transcrever.py          transcreve anúncios e VSL, faz o mosaico e apaga os vídeos
    copia.py                status, sorteio, alvo de caracteres, medida e CTAs
instalar.sh
```

Para atualizar a biblioteca do repositório: edite os arquivos em `skill/biblioteca/`, faça `git push` e avise os alunos.
