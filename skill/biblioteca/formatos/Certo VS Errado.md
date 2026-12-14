---
tipo: "formato"
categoria: "Mais formatos identificados pela fala"
identifica_por: "fala"
origem: "catálogo espiao-ads"
link_exemplo: "https://drive.google.com/drive/folders/1-Vdi5z_WLponFDzYn9_SucDHIH7NBxqH"
estudado: "2026-09-25"
---

# Certo VS Errado

> [!warning] Identifique pela transcrição, nunca pelos quadros.

A mesma pessoa executa algo das duas formas: primeiro errado, depois certo, com a legenda corrigindo.

**Sinal:** a mesma ação repetida em duas versões contrastadas.

**Confunde com:** Analogia, que compara valores para justificar preço; aqui o contraste é entre comportamentos.

## Como gravar

Formato comparativo e educativo onde o expert demonstra visualmente a execução incorreta de uma ação ou hábito comum e, em seguida, ensina a versão correta. Prende a atenção imediatamente ao gerar a dúvida 'será que estou fazendo errado?' e resolve a tensão entregando a correção de forma prática e visual.

**Quem aparece:** Geralmente uma única pessoa executando as duas versões (podendo interpretar papéis opostos, como quem erra e quem corrige) ou demonstrando a ação enquanto narra e explica.

**Não pode faltar:**
- Demonstração visual clara da forma incorreta logo no início
- Demonstração visual da forma correta como contraste
- Sinalização clara do que é o erro e do que é o acerto (por fala, texto na tela ou elementos visuais)
- Explicação do porquê o erro atrapalha e do porquê o acerto funciona
- Chamada para ação coerente com a melhoria ensinada

**Como marcar no roteiro:**
- [Pessoa 1] ou [Pessoa 2] antes da fala correspondente
- [Texto na tela: "..."] para marcar avisos de certo/errado ou passos da correção (ex.: [Texto na tela: "ERRADO ❌"] ou [Texto na tela: "FORMA CORRETA"])
- [Ação visual direta] para orientar qual execução está sendo feita sem detalhar movimentos banais (ex.: [Executando da forma errada] ou [Executando da forma correta])

**Evite:**
- Apenas falar sobre o erro sem demonstrá-lo na prática
- Mostrar o erro e não ensinar o passo a passo de como fazer o certo
- Marcar cortes de câmera, expressões de esforço/frustração ou efeitos sonoros de acerto/erro
- Demorar para introduzir a comparação nos primeiros segundos do vídeo

*Estudado em 2026-09-25 a partir de 2 vídeo(s) da pasta de exemplos.*

## Exemplo roteirizado

### Exemplo 1

*Pessoa 1 = o instrutor / personal, de camiseta preta; Pessoa 2 = o aluno na cadeira extensora, de camiseta cinza (interpretado pela mesma pessoa)*

[Texto na tela: "CADEIRA EXTENSORA"]

[Pessoa 1]
[Texto na tela: "Ajusta o apóio de baixo"]

[Pessoa 2]
[Texto na tela: "Esse?"]

[Pessoa 1]
[Texto na tela: "Linha do tornozelo"]

[Texto na tela: "Seu joelho está muito para frente"]

[Texto na tela: "Ajusta o banco"]

[Texto na tela: "Joelho na linha do banco..."]

[Texto na tela: "Vai"]

[Texto na tela: "Segura a mão e firma o quadril no banco"]

[Texto na tela: "Ponta do pé pra cima"]

[Texto na tela: "Agora sobe e aperta o músculo"]

[Texto na tela: "Vai se lascar de dor amanhã 🤌🏼"]

[Pessoa 2]
[Texto na tela: "Aprendeu e quer transformar seu corpo?"]

[Texto na tela: "Clique no link do perfil"]

### Exemplo 2

*Pessoa 1 = O treinador/personal trainer, homem de camiseta preta que explica a execução correta; Pessoa 2 = A aluna/praticante, mulher que executa o exercício no banco*

[Pessoa 1]
Isso, tá errado. E isso aqui, também tá errado. Mas agora, eu vou te ensinar o passo a passo pra você fazer elevação pélvica da forma correta.

E até pra não pagar mico na academia, né?

O primeiro ponto é que você não vai ficar com as costas apoiadas no banco e sim as suas escápulas.

O maior erro que você faz e paga mico é isso; só movimentando o quadril. Não faça assim.

Agora no passo a passo, calcanhares alinhados com o seu joelho, queixo para baixo, abdômen contraído.

E aqui está o grande segredo; o movimento é com o seu tronco acompanhando junto, não apenas o quadril. Observe como a coluna dela acompanha junto.

E agora, com a barra, ela faz o movimento, mantendo aquele pico de contração, contraindo glúteo, e o tronco acompanha até esse ponto e retorna.

Se você descer totalmente, além de descansar a musculatura, você pode prejudicar sua coluna.

Isso aqui é elevação pélvica da forma correta.

## Inteligência de edição

*Escrita pela skill com 3 ou mais referências de anúncio neste formato: cortes por minuto, recursos que se repetem, o que a edição faz que a copy não faz sozinha. Até lá, vazia.*

## No swipe

```dataview
TABLE WITHOUT ID file.link AS "Peça", peca AS "Tipo", cortes_min AS "Cortes/min", recursos_edicao AS "Recursos", narrativa
FROM [[]]
WHERE tipo = "referencia"
SORT id ASC
```

## Anúncios neste formato

```dataview
TABLE WITHOUT ID file.link AS "Anúncio", status, big_idea AS "Big idea", narrativa
FROM [[]]
WHERE tipo = "anuncio"
SORT status ASC
```
