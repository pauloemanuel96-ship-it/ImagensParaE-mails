# Plano de testes · Black Pass

## 1. O que já foi testado na produção deste pacote

| Teste | Ambiente | Resultado |
|---|---|---|
| Estrutura HTML (tags balanceadas, fora dos condicionais MSO) | Parser Python | OK, sem tags abertas |
| Peso do HTML | — | ~48 KB (limite do Gmail: ~102 KB) |
| Renderização desktop | Chrome, janela de 800 px | OK, ver `preview/preview-desktop.png` |
| Renderização mobile | Chrome, 375 px (iPhone), 2× | OK, sem rolagem horizontal (`scrollWidth` = 375). Ver `preview/preview-mobile.png` |
| Imagens referenciadas × arquivos em `assets/` | Script | 11/11 presentes, todas com largura, altura e alt |
| GIFs | gifsicle | Loop infinito, paleta de 128 cores, de 96 a 172 KB; primeiro quadro completo |
| Links | Script | 15 hrefs; 12 de destino com UTM e `utm_content` único por posição |
| Variáveis Brevo | Script | Só `contact.NOME` (com fallback), `mirror` e `unsubscribe` |

## 2. O que **ainda precisa** ser testado (não executado: requer conta Brevo e clientes reais)

### 2.1 Envio de teste pelo Brevo
Envie um e-mail de teste para uma lista-semente com contas reais:

| Cliente | Plataforma | Prioridade |
|---|---|---|
| Gmail app | Android | 🔴 Alta (maior fatia da base BR) |
| Gmail app | iOS | 🔴 Alta |
| Gmail web | Chrome desktop | 🔴 Alta |
| Apple Mail | iOS (iPhone) | 🔴 Alta |
| Outlook desktop | Windows (365/2019/2021) | 🟠 Média: confirma estáticas no lugar dos GIFs e botões VML |
| Outlook.com / Hotmail | Web | 🟠 Média |
| Outlook app | iOS/Android | 🟡 Baixa |
| Yahoo Mail | Web/app | 🟡 Baixa |
| Apple Mail | macOS | 🟡 Baixa |

Opcional: Litmus ou Email on Acid cobrem esses clientes com capturas de tela automáticas.

### 2.2 Roteiro por cliente

- [ ] Assunto, remetente e preheader aparecem corretamente na caixa de entrada
- [ ] Sem o aviso "Mensagem cortada" (Gmail)
- [ ] Os 3 GIFs animam (Gmail, Apple Mail); o Outlook desktop mostra as versões estáticas
- [ ] Hero, card Ultra, foto e GIF final sem distorção e sem faixas brancas entre os blocos
- [ ] Cantos arredondados (em alguns Outlooks ficam retos, o que é aceitável) e cores corretas
- [ ] Botões "Garanta seu Black Pass" clicáveis na área toda e sem quebra de linha
- [ ] Tabela de planos legível no celular ("Você paga" e "Você recebe" lado a lado)
- [ ] Divisão do Ultra (2 a 5 pessoas) em 4 colunas no desktop e 2×2 no celular
- [ ] **Imagens bloqueadas:** desative as imagens e confira se os textos alternativos e todo o conteúdo comercial continuam legíveis
- [ ] **Modo escuro:** Gmail iOS/Android, Apple Mail e Outlook.com. Conferir os blocos claros ("Como funciona" e "Tire suas dúvidas") e se o texto azul-marinho continua legível
- [ ] Zoom 200% / fonte aumentada no celular sem cortar conteúdo

### 2.3 Personalização
- [ ] Contato **com** nome: "Maria, o próximo show ainda nem foi anunciado…"
- [ ] Contato **sem** nome: "O próximo show ainda nem foi anunciado…"
- [ ] Nome com acento ou com espaço extra exibido corretamente

### 2.4 Links (clicar um a um no e-mail de teste)

| `utm_content` | Onde está |
|---|---|
| `logo` | Logo no topo |
| `hero-imagem` | GIF do hero |
| `cta-hero` | Botão 1 |
| `card-ultra` | GIF do Ultra |
| `link-planos` | "Escolher meu pacote" |
| `foto-amigos` | Foto da galera |
| `cta-final-imagem` | GIF final |
| `cta-final` | Botão final |
| `url-texto` | app.asbrasil.tur.br (bloco final) |
| `rodape` | app.asbrasil.tur.br (rodapé) |

- [ ] Todos abrem `app.asbrasil.tur.br` (redirecionamento de rastreio do Brevo → destino) em HTTPS, sem erro
- [ ] O app preserva as UTMs (ou ao menos registra a origem) e permite chegar à compra do Black Pass
- [ ] "Ver no navegador" abre a versão web
- [ ] "Descadastre-se aqui" descadastra de verdade (testar com um contato descartável e conferir o status no Brevo)

### 2.5 Entregabilidade antes do disparo
- [ ] Enviar o teste para mail-tester.com (meta: nota ≥ 9/10) e verificar SPF, DKIM e DMARC = pass
- [ ] Gmail → "Mostrar original": SPF, DKIM e DMARC = PASS e domínio DKIM alinhado ao remetente
- [ ] Caixa de destino no Gmail: Principal ou Promoções (aceitável) e **não** spam

## 3. Disparo controlado

1. **Onda 1** (engajados de 90 dias) e espera de 2 a 4 h
2. Conferir: bounce < 2%, reclamação < 0,1%, cliques registrando com UTM e compras chegando no app
3. Se estiver saudável, liberar a **Onda 2**; repetir a verificação; depois a **Onda 3** (ver `checklist-brevo.md`, seção E)
4. Se algum limite estourar: **pausar** as ondas seguintes, diagnosticar (segmento, provedor, conteúdo) e corrigir antes de continuar
