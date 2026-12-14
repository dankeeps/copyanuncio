---
tipo: "formato"
categoria: "Prova e relato"
identifica_por: "quadros"
origem: "catálogo espiao-ads"
link_exemplo: "https://drive.google.com/drive/folders/1FM65gtbQZyohnQ43LWppplbR1eiVAWJg"
estudado: "2026-09-25"
---

# Depoimento

Mostra a trajetória de uma cliente: imagens caseiras, painéis de antes/depois, e o fecho na plataforma. A prova é a pessoa comum e a transformação dela.

**Sinal:** antes/depois lado a lado, material de arquivo de baixa produção.

**Confunde com:** UGC, que avalia o produto no presente; aqui o eixo é o resultado ao longo do tempo.

## Como gravar

É um formato centrado na jornada e na transformação de uma pessoa comum, combinando relatos autênticos com registros visuais de evolução. Prende a atenção porque gera identificação imediata e quebra o ceticismo do público, substituindo a fala de vendas do especialista pela experiência real de quem viveu a mudança.

**Quem aparece:** O cliente real (Pessoa 1) contando sua própria história e mostrando seus resultados, podendo contar com a entrada do especialista (Pessoa 2) no encerramento para fazer a chamada para ação.

**Não pode faltar:**
- Relato em primeira pessoa com linguagem espontânea e tom caseiro.
- Contraste claro entre o ponto de partida (dor/dificuldade) e o resultado conquistado.
- Elemento visual de prova social, como material de arquivo caseiro ou comparativo de antes e depois.
- Fechamento direcionando para o produto, plataforma ou contato comercial via chamada para ação.

**Como marcar no roteiro:**
- [Pessoa 1] antes da fala do cliente e [Pessoa 2] antes da fala do especialista.
- [Tela dividida: antes e depois] no momento exato em que a comparação visual deve ser exibida.
- [Registro caseiro: executando a atividade] para indicar cenas de arquivo do cliente em seu cotidiano.
- [Tela do aplicativo] ou [Demonstração do produto] para marcar a exibição da solução no encerramento.

**Evite:**
- Especialista falando sozinho e apenas lendo prints ou comentários sem exibir o depoente de fato.
- Produção excessivamente polida, iluminação de estúdio ou falas decoradas que destruam a sensação de conteúdo amador e genuíno.
- Depoimentos que só rasgam elogios sem contextualizar a dor inicial e a transformação prática gerada.
- Marcar decupagem técnica como trocas de ângulo, respirações, legendas padrão ou expressões faciais.

*Estudado em 2026-09-25 a partir de 3 vídeo(s) da pasta de exemplos.*

## Exemplo roteirizado

### Exemplo 1

*Pessoa 1 = Locutora da narração em off*

[Pessoa 1]
Quantas vezes prometemos que no próximo ano seríamos prioridade? Mas muita gente diz que é só mais uma promessa de final de ano. Dessa vez tudo pode ser diferente,

[Tela dividida: antes e depois]
basta você decidir que seu esforço vai valer a pena e colher os frutos dessa decisão. Somos mulheres reais com resultados reais.

[Tela do aplicativo]
Clique no link e saiba mais.

### Exemplo 2

*[Pessoa 1] = Denise, cliente da assessoria de marketing (mulher de óculos gravando em formato selfie); [Pessoa 2] = Representante da empresa anunciante (homem de moletom amarelo)*

[Pessoa 1]
Domingo passado foi a nossa venda recorde com apenas um mês. Foi correria, mas deu tudo certo e eu estou muito feliz.

[Pessoa 1]
E se organize, porque quando esses menino entram em ação, vem chuva de vendas, vem muitos clientes novos.

[Pessoa 1]
Eu estava navegando no Instagram e vi essa empresa, algumas pessoas relatando sobre o trabalho deles, e aí eu: "Por que não?". E aí resolvi entrar em contato com os meninos, e de prontidão a gente já fechou o contrato, já bateu o martelo e aí veio a grande surpresa.

[Pessoa 1]
Realmente os meninos são bons, a Alpha é uma empresa séria e o programa que eles têm para dar assistência às empresas na divulgação é excelente. Obrigada, empresa Alpha!

[Pessoa 2]
Então você que é dono de restaurante, acabou de ver esse depoimento, clica aqui embaixo, envie uma mensagem para o nosso time que a gente vai entrar em contato e fazer uma consultoria gratuita com você.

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
