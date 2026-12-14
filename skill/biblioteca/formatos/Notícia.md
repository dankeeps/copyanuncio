---
tipo: "formato"
categoria: "Empréstimo de credibilidade"
identifica_por: "quadros"
origem: "catálogo espiao-ads"
link_exemplo: ""
---

# Notícia

Peça estática vestida de matéria jornalística: tarja de editoria, manchete serifada, linha fina, assinatura de repórter com data, foto de contexto e uma faixa de logos de veículos conhecidos ao pé.

**Sinal:** layout de portal, byline com nome e horário, "foi notícia também em".

**Confunde com:** Jornal Nacional, que encena telejornal em vídeo em vez de imitar página.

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
