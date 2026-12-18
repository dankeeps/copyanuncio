---
name: copyanuncio
description: Sistema de copy de anúncio. Todo anúncio é argumento + narrativa + formato. A cada sessão nova, a skill abre um projeto (a pasta da oferta), pede a VSL, de onde tira o mecanismo, a promessa e os elementos da oferta (como "o truque do limão", "as 3 palavras"), e pede os anúncios, próprios ou de concorrentes. Transcreve os vídeos, apaga os vídeos, monta o mapa de argumentos sem repetir nada e marca a narrativa e o formato de cada anúncio. Cria anúncios de dois jeitos - sorteando a combinação ("faz anúncios pra mim") ou a partir de uma ideia da pessoa ("tive uma ideia...") - sempre usando os elementos da VSL, com o mesmo tamanho em caracteres do anúncio base e CTA variada. Traz os tipos de argumento, 31 narrativas e 53 formatos validados. Use quando pedirem "/copyanuncio", "analisa esses anúncios", "extrai os argumentos", "mapa de argumentos", "cria um anúncio", "faz anúncios", "tive uma ideia de anúncio", "faz uma copy de anúncio", "subi os anúncios", "essa é a minha VSL", ou para cadastrar narrativa ou formato próprio.
---

# /copyanuncio

A skill gira em torno de **três pilares**. Todo anúncio é feito dos três:

| Pilar | O que é | Exemplos (biblioteca da skill) | O do projeto |
|---|---|---|---|
| **Argumentos** | o que o anúncio diz: dores, desejos, promessas, soluções comuns, crenças, objeções, provas, mecanismo, elementos da oferta, ganchos e CTAs | `biblioteca/argumentos/Argumentos.md` (os tipos, com exemplos) | `argumentos.md` (do mercado) e `oferta.md` (da VSL) |
| **Narrativas** | a estrutura, a ordem das batidas | `biblioteca/narrativas/` (31 validadas) | `minhas-narrativas/` |
| **Formatos** | o envelope visual: quem aparece, o que a câmera mostra | `biblioteca/formatos/` (53 validados) | `meus-formatos/` |

De onde vem cada coisa num anúncio criado:

| Vem da **VSL** (`oferta.md`) | Vem dos **anúncios** (`anuncios/` e `argumentos.md`) | Vem da **biblioteca** |
|---|---|---|
| mecanismo do problema e da solução, promessa principal, **elementos da oferta** ("o truque do limão", "as 3 palavras", "o ingrediente de 7 segundos"), provas próprias | as batidas do anúncio base, dores, desejos, crenças, soluções comuns, objeções, ganchos e o jeito de falar a CTA | a narrativa (quando não há anúncio base) e o formato |

Os argumentos são do mercado: os concorrentes usam os mesmos. O mecanismo e os **elementos da oferta** são **nossos**: saem da VSL. Se a VSL fala do truque do limão, o anúncio fala do truque do limão, com esse nome. O anúncio é a porta da VSL: não pode prometer o que ela não entrega nem contar o que ela esconde.

**Regra de ouro: não inventar.** A skill extrai e combina o que já existe. Nada de argumento, prova, número ou elemento que não esteja nos anúncios ou na VSL.

## Onde fica cada coisa

```
~/.claude/skills/copyanuncio/        a skill (reinstalar = biblioteca atualizada)
  biblioteca/argumentos/Argumentos.md   os tipos de argumento, com exemplos
  biblioteca/narrativas/Narrativas.md   índice das narrativas (abra só a nota escolhida)
  biblioteca/formatos/Formatos.md       índice dos formatos (abra só a nota escolhida)
  biblioteca/vicios-de-ia.md            o que não pode aparecer no texto
  scripts/                              nova_oferta.py, transcrever.py, copia.py
~/.config/copyanuncio/config.json    {"raiz": ".../Copy Anúncio"}
~/.config/copyanuncio/venv/          Python com o Whisper (o instalar.sh cria)

<raiz>/Copy Anúncio/                 a pasta da pessoa — NÃO APAGAR
  minhas-narrativas/  meus-formatos/
  <Projeto>/ vsl/  oferta.md  argumentos.md  entrada/{concorrentes,meus}/  anuncios/  criados/
```

Cada **projeto** é uma pasta dentro de `Copy Anúncio`: uma oferta (ou uma VSL) com os anúncios dela.

Comandos (sempre com este Python):

```bash
PY=~/.config/copyanuncio/venv/bin/python
S=~/.claude/skills/copyanuncio/scripts
```

Se o `$PY` não existir, crie: `python3 -m venv ~/.config/copyanuncio/venv && ~/.config/copyanuncio/venv/bin/pip install -q faster-whisper`. Sem `ffmpeg`: `brew install ffmpeg`.

## 1. Abrir a sessão: o projeto

**Toda vez que a skill rodar numa sessão nova**, comece por aqui, antes de qualquer outra coisa (mesmo que a pessoa já chegue pedindo anúncio: abra o projeto primeiro e depois atenda o pedido).

Leia `~/.config/copyanuncio/config.json`.

**Sem configuração (primeira vez):** pergunte numa mensagem só:

> Vamos criar a pasta do projeto.
> 1. Qual é o nome do projeto? (o nome da oferta)
> 2. Onde eu crio a pasta do sistema de copy?
>    - Documentos (`~/Documents`)
>    - Mesa (`~/Desktop`)
>    - Downloads (`~/Downloads`)
>    - outro lugar (me diga o caminho)

**Com configuração:** liste os projetos que já existem na raiz (as pastas, menos `minhas-narrativas` e `meus-formatos`) e pergunte:

> Vamos criar a pasta de um projeto novo? Me diga o nome.
> Ou, se for continuar um que já existe: <lista>.

Projeto novo:
```bash
$PY $S/nova_oferta.py "<raiz ou lugar escolhido>" "<Projeto>"
```
Salve a raiz em `~/.config/copyanuncio/config.json` (se for a primeira vez), abra a pasta do projeto no Finder (`open "<pasta>"`) e peça as duas coisas, curto:

> Criei a pasta **<Projeto>** dentro de **Copy Anúncio**. **Não apague a pasta Copy Anúncio**: é nela que fica todo o sistema de criação de copy.
> 1. **Me mande a VSL**: cole o texto aqui, mande o link do Google Docs, ou arraste o arquivo (texto, PDF, Word ou o próprio vídeo) para `vsl/`. É dela que eu tiro o mecanismo e os elementos que vão nos anúncios (tipo "o truque do limão").
> 2. **Me mande os anúncios**: arraste os vídeos dos concorrentes para `entrada/concorrentes` e os seus para `entrada/meus`, e me avise.

Projeto que já existe: rode `$PY $S/copia.py status "<pasta>"`, mostre em duas linhas onde ele está (VSL lida ou não, quantos anúncios, quantos criados) e pergunte se tem VSL nova ou anúncios novos para subir. Se `vsl_lida: false`, peça a VSL. Se não há nenhum anúncio, peça os anúncios.

## 2. Ler a VSL

Sempre que a pessoa mandar a VSL (ou uma nova, que substitui a antiga):

1. **Deixar em texto, dentro de `vsl/`:**
   - texto colado no chat: grave em `vsl/VSL.md`;
   - link do Google Docs: leia pelo conector do Google Drive/Docs e grave em `vsl/VSL.md`;
   - `.docx`/`.doc`/`.rtf`: `textutil -convert txt -output "<pasta>/vsl/VSL.txt" "<arquivo>"`; PDF e `.txt`/`.md`: leia direto;
   - vídeo ou áudio (em segundo plano, ~1 min a cada 5 min de VSL):
     ```bash
     $PY $S/transcrever.py "<pasta do projeto>" --vsl
     ```
     grava `vsl/<nome>.md` com marcação de tempo e **apaga o vídeo**.
2. **Extrair para `oferta.md`**, cada linha com a frase **do jeito que está na VSL** (nada escrito):
   - Produto, público, preço/condição.
   - **Promessa principal**.
   - **Mecanismo do problema** e **mecanismo da solução** (com o nome que a VSL dá).
   - **Elementos da oferta**: tudo o que a VSL apresenta **com nome** e que o anúncio pode citar: o truque ("o truque do limão"), o ingrediente, o ritual, o método, "as X palavras", "o erro que 9 em 10 cometem", um nome próprio, um lugar, um número, uma descoberta. Grave o **nome exato**. Na terceira coluna anote o que é de verdade (se a VSL revela), só para referência: isso **nunca** vai para o anúncio.
   - **Provas próprias** (resultados, depoimentos, estudos, autoridade).
   - Dores e desejos que a VSL usa.
   - Mude `vsl_lida: true`.
3. **Mostrar à pessoa** a promessa, o mecanismo e a lista de elementos da oferta, e perguntar só: "Falta algum elemento ou tem algum que não pode ir para anúncio?". Ajuste o que ela disser.

## 3. Analisar os anúncios

Sempre que a pessoa avisar que subiu anúncios (ou mandar vídeos de outro lugar: copie para `entrada/` antes). Pode ser anúncio dela, de concorrente ou os dois.

1. **Transcrever** (em segundo plano; ~1 min por vídeo, a primeira vez baixa o modelo):
   ```bash
   $PY $S/transcrever.py "<pasta do projeto>"
   ```
   Cria `anuncios/NNN.md` (transcrição, duração, caracteres) e `anuncios/NNN.jpg` (mosaico de 9 quadros) e **apaga o vídeo**. Anúncio repetido (mesmo arquivo ou 90% do mesmo texto) não ganha número: vira cópia do original, e o campo `copias` sobe. Muita cópia = anúncio escalado.
2. **Analisar cada anúncio com `analisado: false`.** Leia a transcrição e olhe o mosaico. Preencha o frontmatter e troque o "(preenchida pela skill)" da seção `## Análise`:
   - `narrativa`: o nome do arquivo da narrativa (ex. `01 O Erro Terrível`). Leia o índice `Narrativas.md` e as de `minhas-narrativas/`; abra só a nota candidata para confirmar.
   - `formato`: nome do formato (dois com `+`, ex. `POV + Meme`). Leia o índice `Formatos.md` e os de `meus-formatos/`. Os de assinatura visual se reconhecem pelo mosaico; os da parte "só a fala identifica", pela transcrição.
   - `cta`: a chamada final **exatamente como foi falada**.
   - `analisado: true`.
   - Na seção `## Análise`, escreva:
     - **Por que essa narrativa e esse formato** (uma linha cada).
     - **Batidas**: a transcrição dividida na ordem da narrativa (`1. Gancho — "frase"`, `2. Erro — "frase"`...), cada batida com o **tipo de argumento** que ela usa. É esse esqueleto que vira base de anúncio novo.
     - **Argumentos usados**: lista curta, cada um com o tipo.
3. **Atualizar `argumentos.md`**, sem redundância. Use `biblioteca/argumentos/Argumentos.md` para decidir o tipo de cada frase.
   - Cada ideia entra **uma vez**. Antes de criar linha, procure se a ideia já está na tabela (mesmo sentido, palavras diferentes contam como a mesma). Se está, só acrescente o número do anúncio na coluna **Anúncios**.
   - **Argumento** = a ideia em poucas palavras. **Como aparece** = a frase do anúncio, do jeito que foi falada (a mais forte, se tiver várias).
   - Nada de escrever argumento novo: só o que foi dito.
   - Ganchos (primeira frase), CTAs (chamada final) e **Curiosidade** (como o concorrente nomeia o que vende sem entregar: "as 3 palavras", "um truque de 10 segundos") também entram, cada um com seus anúncios.
   - Mantenha cada tabela ordenada pelo número de anúncios, do maior para o menor.
4. **Narrativa ou formato que não existe.** Se um anúncio não cabe em nenhuma narrativa (ou formato) da biblioteca nem nas da pessoa, crie a nota em `minhas-narrativas/` (numeração a partir de 32, no mesmo modelo das da biblioteca: A ideia, Estrutura, Exemplo) ou em `meus-formatos/` (Sinal, Como gravar, Não pode faltar, Como marcar no roteiro, Evite), com o anúncio como exemplo. Avise a pessoa.
5. **Resumo para a pessoa** (curto): quantos novos, quantas cópias, as narrativas e formatos que apareceram (`$PY $S/copia.py status "<pasta>"`), os 5 argumentos que mais se repetem e o que entrou de novo no mapa.

## 4. Criar anúncio

Antes de criar: **a VSL tem que estar lida** (`vsl_lida: true`). Se não estiver, peça a VSL e faça a etapa 2; o `sortear` recusa sem ela. Sem nenhum anúncio analisado, dá para criar só pelo modo ideia (a narrativa vem da biblioteca), mas avise que com anúncios do mercado o resultado é melhor.

Há **dois modos**. Descubra qual pelo pedido:

- **Modo sorteio**: a pessoa só pede ("faz anúncios pra mim", "cria 5 anúncios"). A skill sorteia a combinação.
- **Modo ideia**: a pessoa traz uma ideia ("tive a ideia de uma mulher na cozinha descobrindo o truque", "queria um anúncio de médico desmentindo o jejum"). A skill procura na biblioteca e no projeto o que dá match com a ideia.

### 4a. Modo sorteio

```bash
$PY $S/copia.py sortear "<pasta do projeto>"                        # formato de toda a biblioteca
$PY $S/copia.py sortear "<pasta do projeto>" --formato-do-mercado   # só formatos que os anúncios do projeto usam
```
Devolve o anúncio base (e a narrativa dele), o formato, o alvo de caracteres, CTAs que não foram usadas nos últimos 5 criados e os elementos da oferta já usados (para variar). Siga para **4c**.

### 4b. Modo ideia

1. **Entender a ideia.** Separe o que ela já define: uma cena, um personagem, um tom (→ formato), uma estrutura ou um jeito de contar (→ narrativa), um ângulo, uma dor, uma crença a quebrar, um elemento da oferta (→ argumentos).
2. **Achar o match, nos três pilares:**
   - **Narrativa**: leia `Narrativas.md` (e `minhas-narrativas/`). Cada narrativa tem a linha "quando usar": escolha a que faz o trabalho que a ideia pede. Se a ideia já traz a estrutura, use a que mais se parece.
   - **Formato**: leia `Formatos.md` (e `meus-formatos/`) e escolha o que grava a cena da ideia.
   - **Argumentos**: em `argumentos.md` e `oferta.md`, pegue os que conversam com a ideia (a dor que ela cita, a crença que ela quer quebrar, o elemento da oferta que ela menciona ou o que mais combina).
3. **Mostrar o match em 3 linhas** (narrativa, formato, argumentos principais + elemento da oferta), com o porquê em poucas palavras, e seguir sem esperar, a menos que haja duas opções muito diferentes: aí pergunte qual.
4. **Pegar o alvo e a base:**
   ```bash
   $PY $S/copia.py sortear "<pasta do projeto>" --narrativa "<narrativa>" --formato "<formato>"
   ```
   Se algum anúncio do projeto tem essa narrativa, ele vira o anúncio base. Se não tem (`anuncio_base: null`), siga as batidas da **nota da narrativa** e use o alvo de caracteres que o script der.
5. **A ideia manda.** Onde a ideia da pessoa e o anúncio base discordam, vale a ideia; o anúncio base só empresta o ritmo, o tamanho e o jeito de falar. Siga para **4c**.

### 4c. Escrever

1. **Ler só o necessário:** o anúncio base (transcrição e batidas) ou a nota da narrativa, a nota do formato, `argumentos.md`, `oferta.md`, `biblioteca/argumentos/Argumentos.md` (se precisar ver o tipo de uma batida) e `biblioteca/vicios-de-ia.md`. A VSL inteira (`vsl/`) só se precisar conferir uma frase.
2. **Escrever** seguindo as **batidas do anúncio base (ou da narrativa), na mesma ordem**, trocando o conteúdo:
   - Cada batida pede um tipo de argumento. Cada frase vem de um argumento do mapa (prefira os que mais se repetem) ou de `oferta.md`.
   - **Mecanismo**: sempre o da VSL (`oferta.md`), nunca o do anúncio base. Onde o anúncio base fala o mecanismo dele, entra o nosso.
   - **Elemento da oferta**: todo anúncio usa **pelo menos um**, com o **nome exato da VSL** ("o truque do limão", nunca "uma técnica com limão"). Onde o anúncio base cria curiosidade (um número, "um truque", "uma palavra", um nome), entra o nosso elemento, falado do jeito que o mercado fala (tabela Curiosidade de `argumentos.md`) e **sem revelar como se faz**: o anúncio abre, a VSL fecha. Se o anúncio base não tem curiosidade, ponha o elemento no gancho ou logo antes da CTA. Varie o elemento entre os anúncios criados.
   - **Promessa**: nada além da promessa principal da VSL.
   - **Prova**: prefira as provas próprias de `oferta.md`.
   - Marcações do roteiro do jeito que a nota do formato manda ("Como marcar no roteiro").
   - Fala de gente: sem os vícios de `vicios-de-ia.md`.
   - **CTA**: uma das sugeridas, no jeito que os concorrentes falam, adaptada à oferta. **Nunca** a mesma CTA dos últimos 5 criados, e nunca o "clique no link abaixo" genérico se o mercado não fala assim. Na dúvida: `$PY $S/copia.py ctas "<pasta>"`.
3. **Tamanho:** grave o rascunho em `criados/` e meça:
   ```bash
   $PY $S/copia.py medir "<arquivo>" --alvo <alvo>
   ```
   Tem que dar `"dentro": true` (±10% do alvo). Se não der, corte ou acrescente **usando argumentos do mapa** e meça de novo.
4. **Gravar** em `criados/NNN - <narrativa> - <formato>.md`:
   ```
   ---
   modo: "sorteio"            # ou "ideia"
   base: "003"                # ou "" quando veio só da narrativa
   narrativa: "01 O Erro Terrível"
   formato: "POV"
   cta: "<a CTA usada>"
   elemento: "<elemento da oferta usado>"
   caracteres: 1180
   alvo: 1200
   ---

   # NNN — <narrativa> · <formato>

   <roteiro>

   ## Ficha
   - Modo: sorteio (ou: ideia — "<a ideia da pessoa, em uma linha>")
   - Base: anúncio 003 (concorrente) — ou: nota da narrativa
   - Argumentos usados: <tipo — argumento (anúncios onde aparece)>
   - Mecanismo: <qual, de oferta.md>
   - Elemento da oferta: <qual>
   ```
5. **Mostrar no chat** o roteiro e a ficha curta (modo, base, narrativa, formato, elemento, caracteres/alvo). Ajustes que a pessoa pedir valem no mesmo arquivo; meça de novo depois.

Vários anúncios de uma vez: no modo sorteio, sorteie um por um (o sorteio já evita repetir base + formato); no modo ideia, varie a narrativa ou o formato entre eles, mantendo a ideia. Em qualquer modo, não repita CTA nem elemento da oferta entre eles, enquanto houver outros.

## Narrativas e formatos próprios

"Cria uma narrativa/um formato" ou "salva essa estrutura": nota nova em `minhas-narrativas/` ou `meus-formatos/` da raiz, no modelo das da biblioteca. Vale para todos os projetos. **Nunca** mexa em `biblioteca/` da skill: ela é substituída quando a pessoa atualiza.

## Atualizar a biblioteca

Quando o dono do repositório avisar que atualizou: na pasta do repositório, `git pull && ./instalar.sh`. A pasta **Copy Anúncio** da pessoa não é tocada.
