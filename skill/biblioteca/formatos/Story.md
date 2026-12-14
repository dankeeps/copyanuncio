---
tipo: "formato"
categoria: "Mais formatos identificados pela fala"
identifica_por: "fala"
origem: "catálogo espiao-ads"
link_exemplo: ""
---

# Story

> [!warning] Identifique pela transcrição, nunca pelos quadros.

Imita a tela de um Story: barra de status do celular no topo, caixinha sobreposta, texto correndo, botão de link e "arraste para cima" no rodapé. Estático, sem vídeo por baixo.

**Sinal:** barra de status do celular visível no topo do criativo.

**Confunde com:** Caixinha, onde o adesivo abre um vídeo real; aqui a tela inteira é simulação.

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
