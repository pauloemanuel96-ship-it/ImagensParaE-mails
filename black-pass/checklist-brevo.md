# Checklist pré-disparo · Black Pass (~100 mil contatos)

Marque cada item. Os itens com 🔴 são bloqueantes: sem eles, **não dispare**.

---

## A. O que já está resolvido no código (conferir, não refazer)

- [x] Layout em tabelas, 600 px, CSS inline e media query para celular
- [x] HTML com ~48 KB, abaixo do limite de ~102 KB em que o Gmail corta a mensagem ("Mensagem cortada")
- [x] 11 imagens únicas, todas com `width`/`height` definidos e `alt` (ícones decorativos com `alt=""`)
- [x] Peso de imagens: ~510 KB para Gmail/Apple/celular e ~370 KB para o Outlook desktop (estáticas no lugar dos GIFs)
- [x] GIFs de 96 a 172 KB; o primeiro quadro é a peça completa
- [x] Texto vivo predominante (~690 palavras); preços, regras e CTAs em HTML, não em imagem
- [x] Botões em HTML, com versão VML para o Outlook
- [x] 15 links: 12 para `app.asbrasil.tur.br` com UTM, mais versão web, descadastro e fonte. Um único domínio de destino, sem encurtadores
- [x] Sem JavaScript, formulários, vídeo ou CSS animation
- [x] Sem urgência ou prazo inventados; disclaimers do guia presentes ("Transfer não inclui ingresso", 12 meses, conforme disponibilidade)
- [x] Descadastro via `{{ unsubscribe }}` e versão web via `{{ mirror }}`

## B. Conteúdo e aprovação

- [ ] 🔴 Aprovação de marketing/comercial para preços, descontos e textos (comparar com o Guia do Cliente 2026)
- [ ] 🔴 URL de compra confirmado: `app.asbrasil.tur.br` (o storyboard mostra `eventos.asbrasil.tur.br`)
- [ ] O Black Pass está disponível para compra no app **no momento do envio** (testar uma compra até o checkout)
- [ ] Data de término da campanha definida? Se sim, decidir se entra no e-mail
- [ ] Rodapé: preencher e descomentar razão social, CNPJ, endereço e canal de atendimento
- [ ] Jurídico: conferir a menção ao regulamento e, se houver página pública, inserir o link

## C. Montagem no Brevo

- [ ] 🔴 Todas as imagens de `assets/` enviadas e os URLs trocados (`ferramentas/substituir-urls.py` não deve acusar arquivo faltando)
- [ ] 🔴 Nenhuma ocorrência de `SUBSTITUIR-URL-BREVO` no HTML final (use Ctrl+F)
- [ ] HTML colado no editor de **código próprio** (não no arrastar e soltar)
- [ ] 🔴 Atributo de nome conferido (`NOME` ou `FIRSTNAME`) e teste feito com contato com e sem nome
- [ ] Assunto e preheader definidos (recomendação: combinação 1)
- [ ] Remetente: nome reconhecível ("AS Brasil") e e-mail **do domínio autenticado** (não usar @gmail etc.)
- [ ] Reply-to: caixa monitorada (respostas viram sinal positivo de reputação)
- [ ] GA tracking do Brevo desligado, ou alinhado com as UTMs já presentes nos links

## D. Autenticação e reputação (depende da conta, não do código)

> Não presuma que está configurado. Confira em **Remetentes, domínios e IPs** no Brevo e num verificador externo (ex.: MXToolbox).

- [ ] 🔴 **Domínio de envio autenticado no Brevo** (status verde)
- [ ] 🔴 **DKIM** do Brevo publicado no DNS e válido, **alinhado** com o domínio do remetente
- [ ] 🔴 **SPF** incluindo o Brevo (`include:` indicado no painel), com um **único** registro SPF no domínio e no máximo 10 consultas DNS
- [ ] 🔴 **DMARC** publicado (`_dmarc.dominio`). Para começar, `p=none` com `rua=` apontando para uma caixa de relatórios. Exigido por Gmail e Yahoo para remetentes em massa (> 5 mil/dia)
- [ ] Link de descadastro funcionando e cabeçalho List-Unsubscribe presente (ver "mostrar original" no Gmail)
- [ ] Google Postmaster Tools configurado para o domínio, para acompanhar reputação e taxa de spam
- [ ] **Histórico do domínio/IP:** se o domínio nunca enviou volume, ou está parado há mais de 30 dias, **não envie 100 mil de uma vez** (ver seção E)
- [ ] Se a conta usa IP dedicado, confirmar que ele está aquecido; se usa IP compartilhado, a reputação recai principalmente sobre o domínio

## E. Base e estratégia de envio

- [ ] 🔴 Base com consentimento (clientes e cadastrados que aceitaram comunicações). **Não** incluir listas compradas ou extraídas
- [ ] 🔴 Remover hard bounces, descadastrados, reclamantes e endereços de papel (contato@, financeiro@) inativos
- [ ] Remover ou isolar contatos sem abertura/clique há mais de 12 meses (alto risco de spam trap e reclamação)
- [ ] **Envio em ondas por engajamento** (recomendado para 100 mil):

| Onda | Segmento | Volume aprox. | Quando |
|---|---|---|---|
| 1 | Abriram ou clicaram nos últimos 90 dias + compradores recentes | 15–25% | Dia 1, manhã |
| 2 | Engajados entre 90 e 180 dias | 25–35% | Dia 1, tarde, **se a onda 1 estiver saudável** |
| 3 | Engajados entre 180 e 365 dias | restante ativo | Dia 2 |
| — | Inativos há mais de 12 meses | — | Não enviar, ou fazer campanha de reengajamento separada |

  Critério para liberar a próxima onda (2 a 4 h após o envio): **bounce < 2%**, **reclamações < 0,1%** e nenhum bloqueio relevante em Gmail/Outlook/Yahoo.
- [ ] Se o domínio é novo ou está frio: aquecimento ao longo de 1 a 2 semanas, começando pelos mais engajados, com volume crescente a cada envio
- [ ] Horário: dias úteis, entre 9h e 12h ou entre 18h e 21h (horário de Brasília). Ajustar ao histórico da conta

## F. Monitoramento pós-disparo

| Métrica | Saudável | Ação se passar do limite |
|---|---|---|
| Hard bounce | < 2% | Pausar as próximas ondas e limpar a base |
| Reclamação de spam | < 0,1% (máx. 0,3% no Gmail) | Pausar, revisar segmento e frequência |
| Descadastro | < 0,5% | Revisar segmentação e expectativa de conteúdo |
| Cliques únicos | ≥ 1,5–3% da base | Testar assunto/CTA nas próximas ondas |
| Bloqueios por provedor | 0 | Ver o relatório de entregabilidade e o Postmaster |

- [ ] Acompanhar no Brevo: entregues, bounces (hard/soft), reclamações, descadastros, cliques por link (`utm_content`)
- [ ] Acompanhar no Analytics/app: sessões e conversões com `utm_campaign=black-pass-2026`
- [ ] Atendimento avisado do disparo (pico de dúvidas no WhatsApp/Instagram), com as respostas do FAQ do guia
