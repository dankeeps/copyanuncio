---
name: copyanuncio
description: Sistema de copy de anúncio. Todo anúncio é argumento (dores, desejos, promessas, soluções comuns, crenças, provas, mecanismo, CTA) + narrativa (a estrutura) + formato. A skill lê a VSL da oferta (de onde saem o mecanismo, a promessa e os elementos de curiosidade, como "as 3 palavras"), recebe vídeos de anúncios (concorrentes e próprios), transcreve, apaga os vídeos, extrai o mapa de argumentos da oferta sem repetir nada e marca a narrativa e o formato de cada um, tudo numa pasta local. Depois cria anúncios novos misturando a narrativa de um anúncio, argumentos já mapeados, o mecanismo e a curiosidade da VSL e um formato da biblioteca, com o mesmo tamanho em caracteres do anúncio base e CTA variada. Traz 31 narrativas e 53 formatos validados. Use quando pedirem "/copyanuncio", "analisa esses anúncios", "extrai os argumentos", "mapa de argumentos", "cria um anúncio", "faz uma copy de anúncio", "subi os anúncios", "essa é a minha VSL", ou para cadastrar narrativa ou formato próprio.
---

# /copyanuncio

Todo anúncio tem três peças:

| Peça | O que é | Onde mora |
|---|---|---|
| **Argumento** | dores, desejos, promessas, soluções comuns, crenças, provas, mecanismo, ganchos e CTAs | `argumentos.md` da oferta, no computador da pessoa |
| **Narrativa** | a estrutura, a ordem das batidas | `biblioteca/narrativas/` desta skill (31 validadas) + `minhas-narrativas/` da pessoa |
| **Formato** | o envelope visual: quem aparece, o que a câmera mostra | `biblioteca/formatos/` desta skill (53 validados) + `meus-formatos/` da pessoa |

De onde vem cada coisa num anúncio criado:

| Vem da **VSL da oferta** (`oferta.md`) | Vem dos **anúncios** (`anuncios/` e `argumentos.md`) | Vem da **biblioteca** |
|---|---|---|
| mecanismo do problema e da solução, promessa principal, **elementos de curiosidade** ("as 3 palavras", "o ingrediente de 7 segundos"), provas próprias | a narrativa (batidas do anúncio base), dores, desejos, crenças, soluções comuns, ganchos e o jeito de falar a CTA | o formato |

Os argumentos são do mercado: os concorrentes usam os mesmos. O mecanismo e a curiosidade são **da oferta**: a pessoa manda a VSL e a skill tira tudo de lá. O anúncio é a porta da VSL: não pode prometer o que ela não entrega nem contar o que ela esconde.

**Regra de ouro: não inventar.** A skill extrai e combina o que já existe. Nada de argumento, prova, número ou curiosidade que não esteja nos anúncios ou na VSL.

## Onde fica cada coisa

```
~/.claude/skills/copyanuncio/        a skill (reinstalar = biblioteca atualizada)
  biblioteca/narrativas/Narrativas.md   índice das narrativas (abra só a nota escolhida)
  biblioteca/formatos/Formatos.md       índice dos formatos (abra só a nota escolhida)
  biblioteca/vicios-de-ia.md            o que não pode aparecer no texto
  scripts/                              nova_oferta.py, transcrever.py, copia.py
~/.config/copyanuncio/config.json    {"raiz": ".../Copy Anúncio"}
~/.config/copyanuncio/venv/          Python com o Whisper (o instalar.sh cria)

<raiz>/Copy Anúncio/                 a pasta da pessoa — NÃO APAGAR
  minhas-narrativas/  meus-formatos/
  <Oferta>/ vsl/  oferta.md  argumentos.md  entrada/{concorrentes,meus}/  anuncios/  criados/
```

Comandos (sempre com este Python):

```bash
PY=~/.config/copyanuncio/venv/bin/python
S=~/.claude/skills/copyanuncio/scripts
```

Se o `$PY` não existir, crie: `python3 -m venv ~/.config/copyanuncio/venv && ~/.config/copyanuncio/venv/bin/pip install -q faster-whisper`. Sem `ffmpeg`: `brew install ffmpeg`.

## 1. Começar: oferta e pasta

Leia `~/.config/copyanuncio/config.json`.

**Sem configuração (primeira vez):** pergunte numa mensagem só, direto:

> 1. Qual é a oferta? (o nome)
> 2. Onde eu crio a pasta do sistema de copy?
>    - Documentos (`~/Documents`)
>    - Mesa (`~/Desktop`)
>    - Downloads (`~/Downloads`)
>    - outro lugar (me diga o caminho)

**Com configuração:** liste as ofertas que já existem na raiz e pergunte qual é (ou o nome de uma nova).

Depois:
```bash
$PY $S/nova_oferta.py "<lugar escolhido>" "<Oferta>"
```
Salve a raiz em `~/.config/copyanuncio/config.json`, abra a pasta da oferta no Finder (`open "<pasta>"`) e diga, curto:

> Criei a pasta **Copy Anúncio** em <lugar>. **Não apague essa pasta**: é nela que fica todo o sistema de criação de copy.
> 1. **Me mande a VSL da oferta**: cole o texto aqui, mande o link do Google Docs, ou arraste o arquivo (texto, PDF, Word ou o próprio vídeo) para `vsl/`. É dela que eu tiro o mecanismo e a curiosidade dos anúncios.
> 2. Arraste os vídeos dos concorrentes para `entrada/concorrentes` e os seus para `entrada/meus`, e me avise.

Oferta que já existe com `vsl_lida: false` no `oferta.md`: peça a VSL de novo antes de criar anúncio.

## 1b. Ler a VSL

Sempre que a pessoa mandar a VSL (ou uma VSL nova, que substitui a antiga):

1. **Deixar em texto, dentro de `vsl/`:**
   - texto colado no chat: grave em `vsl/VSL.md`;
   - link do Google Docs: leia pelo conector do Google Drive/Docs e grave em `vsl/VSL.md`;
   - `.docx`/`.doc`/`.rtf`: `textutil -convert txt -output "<pasta>/vsl/VSL.txt" "<arquivo>"`; PDF e `.txt`/`.md`: leia direto;
   - vídeo ou áudio (em segundo plano, ~1 min a cada 5 min de VSL):
     ```bash
     $PY $S/transcrever.py "<pasta da oferta>" --vsl
     ```
     grava `vsl/<nome>.md` com marcação de tempo e **apaga o vídeo**.
2. **Extrair para `oferta.md`**, cada linha com a frase **do jeito que está na VSL** (nada escrito):
   - Produto, público, preço/condição.
   - **Promessa principal**.
   - **Mecanismo do problema** e **mecanismo da solução** (com o nome que a VSL dá).
   - **Elementos de curiosidade**: tudo o que a VSL nomeia e segura para depois, e que puxa para assistir: "as X palavras", "o ingrediente de Y segundos", "o erro que 9 em 10 cometem", um nome próprio, um lugar, um número, uma descoberta. Na terceira coluna anote o que é de verdade (se a VSL revela), só para referência: isso **nunca** vai para o anúncio.
   - **Provas próprias** (resultados, depoimentos, estudos, autoridade).
   - Dores e desejos que a VSL usa.
   - Mude `vsl_lida: true`.
3. **Mostrar à pessoa** o mecanismo, a promessa e a lista de elementos de curiosidade, e perguntar só: "Falta algum elemento de curiosidade ou tem algum que não pode ir para anúncio?". Ajuste o que ela disser.

## 2. Analisar os anúncios

Sempre que a pessoa avisar que subiu anúncios (ou mandar vídeos de outro lugar: copie para `entrada/` antes):

1. **Transcrever** (em segundo plano; ~1 min por vídeo, a primeira vez baixa o modelo):
   ```bash
   $PY $S/transcrever.py "<pasta da oferta>"
   ```
   Cria `anuncios/NNN.md` (transcrição, duração, caracteres) e `anuncios/NNN.jpg` (mosaico de 9 quadros) e **apaga o vídeo**. Anúncio repetido (mesmo arquivo ou 90% do mesmo texto) não ganha número: vira cópia do original, e o campo `copias` sobe. Muita cópia = anúncio escalado.
2. **Analisar cada anúncio com `analisado: false`.** Leia a transcrição e olhe o mosaico. Preencha o frontmatter e troque o "(preenchida pela skill)" da seção `## Análise`:
   - `narrativa`: o nome do arquivo da narrativa (ex. `01 O Erro Terrível`). Leia o índice `Narrativas.md` e as de `minhas-narrativas/`; abra só a nota candidata para confirmar.
   - `formato`: nome do formato (dois com `+`, ex. `POV + Meme`). Leia o índice `Formatos.md` e os de `meus-formatos/`. Os de assinatura visual se reconhecem pelo mosaico; os da parte "só a fala identifica", pela transcrição.
   - `cta`: a chamada final **exatamente como foi falada**.
   - `analisado: true`.
   - Na seção `## Análise`, escreva:
     - **Por que essa narrativa e esse formato** (uma linha cada).
     - **Batidas**: a transcrição dividida na ordem da narrativa (`1. Gancho — "frase"`, `2. Erro — "frase"`...). É esse esqueleto que vira base de anúncio novo.
     - **Argumentos usados**: lista curta, cada um com a categoria.
3. **Atualizar `argumentos.md`**, sem redundância:
   - Cada ideia entra **uma vez**. Antes de criar linha, procure se a ideia já está na tabela (mesmo sentido, palavras diferentes contam como a mesma). Se está, só acrescente o número do anúncio na coluna **Anúncios**.
   - **Argumento** = a ideia em poucas palavras. **Como aparece** = a frase do anúncio, do jeito que foi falada (a mais forte, se tiver várias).
   - Nada de escrever argumento novo: só o que foi dito.
   - Ganchos (primeira frase), CTAs (chamada final) e **Curiosidade** (como o concorrente cria curiosidade sem entregar: "as 3 palavras", "um truque de 10 segundos") também entram, cada um com seus anúncios.
   - Mantenha cada tabela ordenada pelo número de anúncios, do maior para o menor.
4. **Narrativa ou formato que não existe.** Se um anúncio não cabe em nenhuma narrativa (ou formato) da biblioteca nem nas da pessoa, crie a nota em `minhas-narrativas/` (numeração a partir de 32, no mesmo modelo das da biblioteca: A ideia, Estrutura, Exemplo) ou em `meus-formatos/` (Sinal, Como gravar, Não pode faltar, Como marcar no roteiro, Evite), com o anúncio como exemplo. Avise a pessoa.
5. **Resumo para a pessoa** (curto): quantos novos, quantas cópias, as narrativas e formatos que apareceram (`$PY $S/copia.py status "<pasta>"`), os 5 argumentos que mais se repetem e o que entrou de novo no mapa.

## 3. Criar anúncio

Quando pedirem "cria um anúncio" (ou N anúncios, ou com narrativa/formato específico):

0. **A VSL tem que estar lida** (`vsl_lida: true` em `oferta.md`). Se não estiver, peça a VSL e faça a etapa 1b antes; o `sortear` recusa sem ela.
1. **Sortear a combinação** (se a pessoa não escolheu):
   ```bash
   $PY $S/copia.py sortear "<pasta da oferta>"            # formato de toda a biblioteca
   $PY $S/copia.py sortear "<pasta da oferta>" --formato-do-mercado   # só formatos que os concorrentes usam
   ```
   Devolve o anúncio base (e a narrativa dele), o formato, o alvo de caracteres e CTAs que não foram usadas nos últimos 5 criados. Se a pessoa escolheu a narrativa: `copia.py alvo "<pasta>" --narrativa "<nome>"`; se escolheu um anúncio base: `--anuncio NNN`.
2. **Ler só o necessário:** o anúncio base (transcrição e batidas), a nota da narrativa, a nota do formato, `argumentos.md`, `oferta.md` e `biblioteca/vicios-de-ia.md`. A VSL inteira (`vsl/`) só se precisar conferir uma frase. Para não repetir curiosidade, veja o campo `curiosidade` dos últimos criados.
3. **Escrever** seguindo as **batidas do anúncio base, na mesma ordem**, trocando o conteúdo:
   - Cada frase vem de um argumento do mapa (prefira os que mais se repetem) ou de `oferta.md`.
   - **Mecanismo**: sempre o da VSL (`oferta.md`), nunca o do anúncio base. Onde o anúncio base fala o mecanismo dele, entra o nosso.
   - **Curiosidade**: onde o anúncio base cria curiosidade (um número, "um truque", "uma palavra", um nome), entra **um elemento de curiosidade da VSL**, falado do jeito que o mercado fala (tabela Curiosidade de `argumentos.md`) e **sem revelar o que é**: o anúncio abre, a VSL fecha. Se o anúncio base não tem curiosidade, ponha uma no gancho ou logo antes da CTA. Varie o elemento entre os anúncios criados.
   - **Promessa**: nada além da promessa principal da VSL.
   - Prova: prefira as provas próprias de `oferta.md`.
   - Marcações do roteiro do jeito que a nota do formato manda ("Como marcar no roteiro").
   - Fala de gente: sem os vícios de `vicios-de-ia.md`.
   - **CTA**: uma das sugeridas, no jeito que os concorrentes falam, adaptada à oferta. **Nunca** a mesma CTA dos últimos 5 criados, e nunca o "clique no link abaixo" genérico se o mercado não fala assim. Na dúvida: `$PY $S/copia.py ctas "<pasta>"`.
4. **Tamanho:** grave o rascunho em `criados/` e meça:
   ```bash
   $PY $S/copia.py medir "<arquivo>" --alvo <alvo>
   ```
   Tem que dar `"dentro": true` (±10% dos caracteres do anúncio base). Se não der, corte ou acrescente **usando argumentos do mapa** e meça de novo.
5. **Gravar** em `criados/NNN - <narrativa> - <formato>.md`:
   ```
   ---
   base: "003"
   narrativa: "01 O Erro Terrível"
   formato: "POV"
   cta: "<a CTA usada>"
   curiosidade: "<elemento da VSL usado>"
   caracteres: 1180
   alvo: 1200
   ---

   # NNN — <narrativa> · <formato>

   <roteiro>

   ## Ficha
   - Base: anúncio 003 (concorrente)
   - Argumentos usados: <categoria — argumento (anúncios onde aparece)>
   - Mecanismo: <qual, de oferta.md>
   - Curiosidade: <qual elemento da VSL>
   ```
6. **Mostrar no chat** o roteiro e a ficha curta (base, narrativa, formato, caracteres/alvo). Ajustes que a pessoa pedir valem no mesmo arquivo; meça de novo depois.

Vários anúncios de uma vez: sorteie um por um (o sorteio já evita repetir base + formato) e não repita CTA nem elemento de curiosidade entre eles, enquanto houver outros.

## Narrativas e formatos próprios

"Cria uma narrativa/um formato" ou "salva essa estrutura": nota nova em `minhas-narrativas/` ou `meus-formatos/` da raiz, no modelo das da biblioteca. Vale para todas as ofertas. **Nunca** mexa em `biblioteca/` da skill: ela é substituída quando a pessoa atualiza.

## Atualizar a biblioteca

Quando o dono do repositório avisar que atualizou: na pasta do repositório, `git pull && ./instalar.sh`. A pasta **Copy Anúncio** da pessoa não é tocada.
