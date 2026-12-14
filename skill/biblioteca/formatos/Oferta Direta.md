---
tipo: "formato"
categoria: "Formatos que só a fala identifica"
identifica_por: "fala"
origem: "catálogo espiao-ads"
link_exemplo: ""
---

# Oferta Direta

> [!warning] Identifique pela transcrição, nunca pelos quadros.

Peça estática, sem vídeo. Pergunta-dor em tarja no topo, solução em uma linha, preço riscado ao lado do novo em corpo enorme, pessoa recortada, marca no rodapé.

**Sinal:** nenhum gancho narrativo — a oferta se apresenta de cara.

**Confunde com:** Notícia, que também é estática mas se disfarça de matéria; aqui não há disfarce nenhum.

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
