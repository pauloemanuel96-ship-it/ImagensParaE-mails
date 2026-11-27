# Black Pass AS Brasil · E-mail marketing (Black Friday 2026)

Pacote de implantação do e-mail da campanha **Black Pass**, para envio a cerca de 100 mil contatos pelo Brevo.

## Conteúdo do pacote

| Arquivo | Para quê |
|---|---|
| `black-pass-email.html` | **Versão de produção.** As imagens usam o caminho provisório `https://SUBSTITUIR-URL-BREVO/<arquivo>` |
| `black-pass-email-demo.html` | Versão de demonstração com imagens embutidas (abre direto no navegador). **Não enviar** (≈1 MB) |
| `assets/` | 3 GIFs, 3 imagens estáticas de fallback, logo, 3 ícones e 1 foto |
| `ferramentas/substituir-urls.py` + `urls.csv` | Troca automática dos caminhos provisórios pelos URLs do Brevo |
| `preview/preview-desktop.png` · `preview-mobile.png` | Prévias renderizadas (Chrome, 800 px e 375 px) |
| `checklist-brevo.md` | Checklist antes do disparo |
| `assunto-e-preheader.md` | Opções de assunto e preheader, com recomendação |
| `plano-de-testes.md` | Testes de renderização, links e disparo |

## Estrutura do e-mail

1. **Impacto:** GIF do selo + "BLACK PASS", saudação personalizada, a headline "Seu dinheiro pode valer até o dobro." e o CTA 1
2. **Fita da campanha:** "Compre agora ✦ Escolha depois ✦ Viva mais"
3. **A oferta:** GIF do card Ultra, Ultra também em texto vivo, depois Diamante, Ouro, Prata e Bronze (valor pago, valor recebido e economia)
4. **Como funciona:** 4 passos (fundo claro)
5. **Benefícios:** validade de 12 meses, liberdade de escolha, compartilhamento e fidelidade
6. **Chama os amigos:** foto real e a divisão ilustrativa do Ultra entre 2 a 5 pessoas
7. **Tire suas dúvidas:** 5 perguntas do guia
8. **Conversão:** GIF "A Black Friday passa. A economia fica.", bloco "Até 50% OFF" e o CTA final
9. **Rodapé:** condições, identificação, versão web e descadastro

Todas as informações comerciais vêm do *Guia do Cliente Black Pass 2026*. Preços, descontos, regras e condições estão em **texto HTML**: o e-mail continua compreensível com as imagens bloqueadas.

## Assets

| Arquivo | Dimensão exibida | Peso | Uso |
|---|---|---|---|
| `bp-hero.gif` | 600×430 | ~172 KB | Hero: o neon percorre o anel do selo e um brilho passa pelos stickers. Loop de 2 s |
| `bp-hero-static.jpg` | 600×430 (arquivo 2×) | ~107 KB | Fallback do hero (Outlook desktop) |
| `bp-card-ultra.gif` | 600×300 | ~96 KB | Card Ultra com reflexo percorrendo. Loop de 1,8 s |
| `bp-card-ultra-static.jpg` | 600×300 (2×) | ~66 KB | Fallback |
| `bp-cta-economia.gif` | 600×300 | ~125 KB | Sticker final com brilho e faíscas. Loop de 2 s |
| `bp-cta-economia-static.jpg` | 600×300 (2×) | ~84 KB | Fallback |
| `bp-foto-galera.jpg` | 540×302 (2×) | ~91 KB | Foto real do storyboard |
| `bp-icone-*.png` (3) | 56×56 (2×) | ~5 KB cada | Ícones do storyboard |
| `as-logo-branco.png` | 64×30 (2×) | ~4 KB | Logo AS |

**Como funcionam os fallbacks:**
- O **primeiro quadro de cada GIF já é a composição completa**. Clientes que não animam GIF mostram uma peça finalizada.
- O **Outlook desktop (Windows)** recebe as imagens `-static.jpg` por comentário condicional `<!--[if mso]>`. Os demais clientes recebem o GIF.
- Nenhuma animação depende de CSS, JavaScript ou vídeo.

## Publicação no Brevo (passo a passo)

1. **Suba as imagens.** Envie todos os arquivos de `assets/` para a biblioteca de imagens/arquivos da conta Brevo e copie o URL público (https) de cada um.
2. **Troque os URLs**, escolhendo uma das opções:
   - **Automática:** preencha `ferramentas/urls.csv` e rode, dentro desta pasta, `python3 ferramentas/substituir-urls.py`. O script gera `black-pass-email-final.html` e avisa se faltar algum URL.
   - **Manual:** use "localizar e substituir" no editor de código, trocando cada `https://SUBSTITUIR-URL-BREVO/<arquivo>` pelo URL correspondente (11 arquivos, alguns aparecem mais de uma vez).
3. **Crie a campanha** de e-mail e escolha o editor de **código HTML próprio** ("colar seu código"). Evite o editor de arrastar e soltar, que reescreve o HTML e quebra os comentários condicionais do Outlook.
4. **Cole o HTML final**, defina o assunto e o preheader (`assunto-e-preheader.md`) e o remetente.
5. **Confira a personalização.** O e-mail usa o atributo **`NOME`**:
   `{% if contact.NOME %}{{ contact.NOME }}, o próximo{% else %}O próximo{% endif %} show…`
   - Abra **Contatos → Configurações → Atributos** e confirme o nome exato do atributo. Em contas em inglês costuma ser `FIRSTNAME`. Se for diferente, troque as **duas** ocorrências de `contact.NOME` na linha acima.
   - Se o campo estiver vazio, o texto cai em "O próximo show…", sem erro de envio.
6. **Variáveis do sistema** (não precisam de configuração): `{{ mirror }}` para a versão web e `{{ unsubscribe }}` para o link de descadastro. O Brevo também adiciona o cabeçalho de descadastro com um clique (List-Unsubscribe).
7. **Rastreamento.** Todos os links já têm UTM (`utm_source=brevo`, `utm_medium=email`, `utm_campaign=black-pass-2026` e um `utm_content` por posição). Se a opção de rastreamento do Google Analytics da campanha estiver ativa no Brevo, desative-a ou use os mesmos valores, para não duplicar parâmetros. O rastreamento de cliques do Brevo pode ficar ligado.
8. Siga o `checklist-brevo.md` e o `plano-de-testes.md` antes do disparo.

## Pontos pendentes de validação pela AS Brasil

- **E-mail anterior:** o HTML do e-mail anterior não veio no material recebido. Todo o conteúdo foi validado pelo Guia do Cliente.
- **Domínio de compra:** a cena final do storyboard mostra `eventos.asbrasil.tur.br`. Este e-mail usa `app.asbrasil.tur.br`, que aparece no brief e no guia.
- **Prazo da campanha:** a data de término não está documentada, por isso o e-mail não tem contagem regressiva nem data. Se houver data oficial, ela pode entrar na fita ou no bloco final.
- **Pontos de fidelidade:** a quantidade de pontos por pacote não está documentada. O e-mail diz apenas que os pontos são creditados ao titular, conforme as regras do programa.
- **Rodapé:** há uma linha comentada para **razão social, CNPJ, endereço e canal de atendimento**. Recomenda-se preencher e descomentar.
- **Instagram @voudeas:** aparece como texto, sem link. Confirme o perfil antes de transformá-lo em link.
- **Regulamento:** o rodapé pede que o cliente consulte o regulamento da campanha. Se houver uma página pública do regulamento, vale linkar.

## Fontes

Bricolage Grotesque e Roboto Flex são carregadas do Google Fonts apenas onde o cliente de e-mail suporta (Apple Mail e iOS). No Gmail e no Outlook, o texto cai para Arial Black/Arial. Nenhuma informação depende da fonte web.
