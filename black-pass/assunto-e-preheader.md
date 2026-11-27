# Assunto e preheader · Black Pass

Diretrizes: assunto com até ~45 caracteres (cabe no celular), sem caixa alta inteira, no máximo um emoji e sem termos de spam ("grátis", "urgente", "última chance"). Também não há prazo nem escassez, porque nenhum dos dois está documentado. O preheader complementa o assunto, sem repeti-lo.

| # | Assunto | Preheader | Ângulo |
|---|---|---|---|
| **1 ★** | **Seu dinheiro pode valer até o dobro** | **Black Pass: pague R$ 750 e receba R$ 1.500 em créditos para transfers e camarotes.** | Curiosidade + prova numérica |
| 2 | Pague R$ 750, receba R$ 1.500 em créditos | Black Pass AS Brasil: até 50% OFF, válido por 12 meses. Escolha os shows depois. | Oferta direta, número no assunto |
| 3 | O próximo show nem foi anunciado. Sua economia, sim. | Compre créditos com até 50% OFF agora e escolha os eventos depois. | Narrativa do guia (capa) |
| 4 | Chegou o Black Pass: até 50% OFF em créditos | Cinco pacotes, de R$ 160 a R$ 750, para transfers e camarotes da AS Brasil. | Anúncio + faixa de preço |
| 5 | A Black Friday passa. A economia fica. | Créditos com até 50% OFF para usar em 12 meses. Compre agora, escolha depois. | Assinatura da campanha |
| 6 | {{ contact.NOME \| default:"Ei" }}, seu próximo rolê começa aqui | Black Pass com até 50% OFF em créditos para transfers e camarotes. | Personalizado (ver nota) |

## Recomendação

**Combinação 1.** O assunto dá a promessa ("até o dobro") e o preheader entrega a prova concreta (R$ 750 → R$ 1.500). Juntos, eles são verdadeiros, curtos e geram vontade de abrir sem parecer spam. A combinação também espelha a headline do e-mail, então a expectativa criada na caixa de entrada se confirma ao abrir.

### Teste A/B sugerido (se o plano Brevo tiver teste A/B)
- **A:** combinação 1 · **B:** combinação 2
- Amostra de 10% a 20% da primeira onda de envio. Vencedor definido por **taxa de cliques** (melhor indicador de venda do que a abertura, que é inflada pelo Apple Mail Privacy Protection) após 2 a 4 horas.

### Notas
- O preheader do assunto escolhido deve ser colado também no campo **"Texto de pré-visualização"** do Brevo. O HTML já traz, como preheader oculto, o texto exato da combinação recomendada. Se usar outra combinação, atualize o texto na `div` de preheader no início do `<body>`.
- **Opção 6:** confirme o nome do atributo (`NOME` ou `FIRSTNAME`) e teste com um contato sem nome antes de usar.
