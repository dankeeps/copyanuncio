# /copyanuncio — skill do Claude Code

Sistema de criação de copy de anúncio. A skill gira em torno de **três pilares**, e todo anúncio é feito dos três:

| Pilar | O que é | O que já vem na skill |
|---|---|---|
| **Argumentos** | o que o anúncio diz: dores, desejos, promessas, soluções comuns, crenças, objeções, provas, mecanismo, elementos da oferta, ganchos e CTAs | os tipos de argumento, com exemplos |
| **Narrativas** | a estrutura do anúncio, a ordem das batidas | 31 narrativas validadas |
| **Formatos** | o envelope visual: quem aparece, o que a câmera mostra | 53 formatos validados |

Você sobe a **VSL** e os **anúncios** (seus e dos concorrentes). Os argumentos do mercado saem dos anúncios. O **mecanismo** e os **elementos da oferta** saem da **sua VSL**: se a VSL fala do "truque do limão", os anúncios falam do truque do limão, com esse nome.

## Instalar

Precisa do [Claude Code](https://claude.com/claude-code), do `git` e do Python 3 (já vem no Mac). O instalador também instala o `ffmpeg` (pelo Homebrew) e o Whisper, que transcreve os vídeos no seu computador.

```bash
git clone https://github.com/dankeeps/copyanuncio.git && cd copyanuncio && ./instalar.sh
```

Abra o Claude Code e digite `/copyanuncio`.

## Como funciona

**1. Projeto.** Toda vez que você abre a skill numa sessão nova, ela começa pelo projeto: pede o nome e cria a pasta dele (ou continua um que já existe). Na primeira vez, pergunta onde criar a pasta **Copy Anúncio** (Documentos, Mesa, Downloads ou outro lugar). **Não apague essa pasta**: é nela que fica todo o sistema.

```
Copy Anúncio/
  minhas-narrativas/    narrativas que você criar
  meus-formatos/        formatos que você criar
  <Seu projeto>/
    vsl/                a sua VSL (texto, documento ou vídeo)
    oferta.md           o que a skill tirou da VSL: promessa, mecanismo, elementos da oferta, provas
    entrada/
      concorrentes/     arraste aqui os vídeos dos concorrentes
      meus/             arraste aqui os seus vídeos
    anuncios/           transcrição e análise de cada anúncio
    argumentos.md       o mapa de argumentos
    criados/            os anúncios que a skill escreveu
```

**2. VSL.** Logo depois, a skill pede a VSL. Cole o texto no chat, mande o link do Google Docs ou arraste o arquivo (texto, PDF, Word ou o vídeo) para `vsl/`. Ela tira da VSL, com as frases do jeito que estão lá:
- a promessa principal;
- o mecanismo do problema e o da solução;
- os **elementos da oferta**: tudo o que a VSL apresenta com nome ("o truque do limão", "as 3 palavras", "o erro que 9 em 10 cometem");
- as suas provas.

Ela mostra a lista e pergunta se falta algum elemento. Sem a VSL, a skill não cria anúncio.

**3. Anúncios.** Depois ela pede os anúncios, seus ou de concorrentes. Arraste os vídeos para `entrada/` e avise. A skill:
- transcreve cada vídeo e **apaga o vídeo** (só o texto e um mosaico de 9 quadros ficam);
- reconhece anúncio repetido e não conta duas vezes (muita cópia = anúncio escalado);
- marca a **narrativa** e o **formato** de cada anúncio e divide a fala em batidas;
- atualiza o **mapa de argumentos** sem repetir nada: a mesma ideia entra uma vez só, e a coluna "Anúncios" mostra quantos usam. Nada é escrito, tudo é extraído do que foi falado.

Pode subir anúncios novos quando quiser: o mapa vai acumulando.

**4. Criar anúncio.** Dois jeitos:

- **Sorteio**: "faz anúncios pra mim" (ou "faz cinco"). A skill sorteia a combinação, sem repetir uma que já fez: a narrativa de um dos anúncios analisados (batida por batida), argumentos do mapa e um formato da biblioteca.
- **Ideia**: "tive uma ideia: uma mulher na cozinha descobrindo o truque". A skill procura o que dá match com a sua ideia nos três pilares (a narrativa que faz esse trabalho, o formato que grava essa cena, os argumentos que conversam com ela), mostra a combinação e escreve.

Nos dois jeitos:
- o **mecanismo** e um **elemento da oferta** da sua VSL entram no lugar onde o anúncio base falava os dele, com o nome exato da VSL. O elemento aparece sem ser revelado: o anúncio abre, a VSL fecha;
- **mesmo tamanho:** o anúncio novo tem os caracteres do anúncio base (±10%), medidos por script;
- **CTA variada:** usa as chamadas que os concorrentes usam e nunca repete a dos últimos 5 anúncios criados.

## Narrativas e formatos próprios

Peça "cria uma narrativa" ou "salva esse formato". Eles ficam em `minhas-narrativas/` e `meus-formatos/` da sua pasta e valem para todos os projetos. Se um anúncio que você subir não se encaixar em nenhuma narrativa ou formato que já existe, a skill cria um novo ali e avisa.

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
    argumentos/             os tipos de argumento, com exemplos (Argumentos.md)
    narrativas/             31 narrativas + índice (Narrativas.md)
    formatos/               53 formatos + índice (Formatos.md)
    vicios-de-ia.md         jeitos de escrever que denunciam texto de IA
  modelo/                   LEIA-ME, oferta.md e argumentos.md de cada oferta nova
  scripts/
    nova_oferta.py          cria a pasta do sistema e a do projeto
    transcrever.py          transcreve anúncios e VSL, faz o mosaico e apaga os vídeos
    copia.py                status, sorteio (ou combinação fixa do modo ideia), alvo de caracteres, medida e CTAs
instalar.sh
```

Para atualizar a biblioteca do repositório: edite os arquivos em `skill/biblioteca/`, faça `git push` e avise os alunos.
