---
tipo: "formato"
categoria: "Empréstimo de credibilidade"
identifica_por: "quadros"
origem: "catálogo espiao-ads"
link_exemplo: ""
---

# Jaleco

Alguém de jaleco e estetoscópio fala à câmera de dentro de um consultório, do começo ao fim, enquanto B-roll ilustrativo entra por cima: animação 3D do órgão doente, paciente cansada em casa, mãos preparando o produto. Legenda queimada palavra a palavra. A autoridade aqui não é citada — é vestida.

**Sinal:** jaleco, estetoscópio e cenário clínico como assinatura fixa da peça, e a fala se colocando no papel ("meus pacientes", "quando eu fui num congresso").

**Confunde com:** Palestrinha, que apoia a fala num slide de TV; Entrevista, onde alguém de fora pergunta; e Corte de Podcast, que reaproveita material gravado para outro fim. Se a peça só empresta o nome de um especialista sem encenar o consultório, não é Jaleco.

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
