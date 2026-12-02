# Relatório de QA: site da Rhayron Klaiver Advocacia

**Auditor:** Lupa (Revisor de Qualidade)
**Escopo:** `index.html`, `css/style.css`, `js/main.js` (versão lida em 02/12/2026)
**Referência:** `docs/BRIEFING.md`

## Veredito: **APROVADO** (0 bloqueantes, 3 importantes, 5 ajustes)

Critério usado: REPROVADO se houver qualquer bloqueante. Os 3 importantes não reprovam, mas devem ser corrigidos antes de publicar, porque afetam regra da OAB e SEO.

---

## Resumo por severidade

| Severidade | Quantidade |
|---|---|
| Bloqueante | 0 |
| Importante | 3 |
| Ajuste | 5 (+ 1 nota) |

---

## Importantes

### I-1. Nome da OAB, WhatsApp, e-mail, horário e atendimento só aparecem com JavaScript
- **Onde:** `index.html` linha 61 (hero, `data-site="oab"`), linha 298 (rodapé), linhas 264 a 282 (bloco de contato). Os `<span>` e `<dd>` estão vazios no HTML e são preenchidos por `js/main.js` (linhas 86 a 89).
- **Problema:** a regra da OAB exige que nome e número da OAB fiquem visíveis. Com o JS desativado, ou em rastreadores que não executam JS, o número da OAB, o WhatsApp, o e-mail e o horário não aparecem. Os links de WhatsApp e e-mail também ficam apontando para `#contato`.
- **Como corrigir:** escrever os valores reais direto no HTML (`OAB/PB 34.764`, `(83) 99809-3166`, `rhayron10@gmail.com`, `Segunda a sexta, das 8h às 17h`, `Presencial e online`, `João Pessoa – PB`). O JS pode continuar atualizando a partir de `SITE`, mas o texto estático precisa existir. Os `href` de WhatsApp (`https://wa.me/5583998093166?text=...`) também podem ser gravados no HTML.

### I-2. JSON-LD existe só depois da execução do JS
- **Onde:** `js/main.js` linhas 121 a 145. Não há nenhum `<script type="application/ld+json">` no `index.html`.
- **Verificação:** rodei o `main.js` com um DOM simulado (`qa/jsonld.js`). O JSON gerado é válido (`@type` LegalService, `telephone`, `email`, `sameAs`, `address`). Saída em `qa/jsonld-saida.json`.
- **Problema:** rastreadores que não executam JS não veem os dados estruturados.
- **Como corrigir:** colocar o mesmo objeto como `<script type="application/ld+json">` estático dentro do `<head>` do `index.html`. Manter o JS só se for necessário para o restante.

### I-3. Falta `og:image` (imagem de compartilhamento)
- **Onde:** `index.html` linhas 10 a 13 (bloco Open Graph).
- **Problema:** ao compartilhar o link no WhatsApp ou no Instagram, o card sai sem imagem. O título e a descrição existem.
- **Como corrigir:** criar uma imagem 1200×630 (foto ou logo sobre preto, com o nome e a OAB) e adicionar `<meta property="og:image">` com URL absoluta. **[CONFIRMAR: domínio final do site, para montar a URL absoluta]**.

---

## Ajustes

### A-1. Botão flutuante do WhatsApp cobre o texto ao rolar (mobile)
- **Onde:** `css/style.css` linhas 407 a 413 (`.flutuante`, `position: fixed; right: 16px; bottom: 16px`).
- **Evidência:** `qa/lupa-390-dobra-faq.png`, na seção Sobre, o botão cobre o fim de "Seriedade, ética e transparência em cada etapa" enquanto a página rola.
- **Como corrigir:** ocultar ou recuar o botão dentro da seção `#contato`, ou reduzir o tamanho no mobile (de 58px para 52px). O rodapé já tem `padding-bottom: 112px` e não é afetado.

### A-2. Rótulo e título repetidos na seção de dúvidas
- **Onde:** `index.html` linhas 201 e 202: `<p class="rotulo">Dúvidas frequentes</p>` e `<h2>Dúvidas frequentes</h2>`.
- **Como corrigir:** trocar o rótulo por algo como "Perguntas e respostas" ou "Orientação geral". O texto é de responsabilidade da Pena (`docs/conteudo.md`).

### A-3. Frase de urgência na FAQ trabalhista
- **Onde:** `index.html` linha 210: "Como o tempo corre contra o trabalhador, vale buscar orientação assim que possível."
- **Motivo:** a regra da OAB proíbe urgência apelativa. A frase é informativa, mas sugere pressa. Sugiro reescrever como: "O prazo é contado a partir do fim do contrato; por isso, a orientação precoce ajuda a não perder direitos." **[CONFIRMAR: aprovação da Pena]**.

### A-4. Falta `canonical` e `og:url`
- **Onde:** `index.html` linhas 10 a 13 e o `<head>`.
- **Como corrigir:** `<link rel="canonical" href="...">` e `<meta property="og:url" content="...">`, com a URL final. **[CONFIRMAR: domínio final]**.

### A-5. `matchMedia(...).addEventListener` em navegadores antigos
- **Onde:** `js/main.js` linha 175.
- **Problema:** Safari abaixo da 14 não aceita `addEventListener` no `MediaQueryList`. Nesse caso o script lança erro antes de registrar o listener de rolagem da linha 184, e a sombra do cabeçalho deixa de funcionar.
- **Como corrigir:** usar `addListener` como fallback (`if (mq.addEventListener) ... else mq.addListener(...)`).

### Nota (sem ação obrigatória)
- **`img.contato__marca`** (`index.html` linha 255, marca d'água decorativa): passa da largura da tela em todas as larguras testadas, mas a seção tem `overflow: hidden`, então não há rolagem horizontal. Só registrando, para não confundir numa revisão futura.

---

## Responsividade (capturas em `qa/`)

Capturas feitas com Edge headless. Larguras de 360 e 390 pelo iframe, 768, 1024 e 1440 direto.

| Largura | Arquivo | Resultado |
|---|---|---|
| 360 | `qa/lupa-360.png` | OK. Cabeçalho, hero, áreas e contato sem cortes. |
| 390 | `qa/lupa-390.png` | OK. Ver A-1 sobre o botão flutuante. |
| 390 (menu aberto) | `qa/lupa-390-menu-aberto.png` | OK. Links, botão de fechar e CTA visíveis. |
| 768 | `qa/lupa-768.png` | OK. Coluna única até 900px. |
| 1024 | `qa/lupa-1024.png` | OK. Grade de duas colunas e menu horizontal. |
| 1440 | `qa/lupa-1440.png` | OK. |

**Rolagem horizontal:** nenhuma em 360, 390, 768 e 1024. Medido com `qa/tmp/probe/sonda.html`: `scrollWidth` menor que `innerWidth` em todas as larguras. A única caixa que passa da tela é a marca decorativa (ver nota acima).

**Limitação:** o menu aberto foi verificado numa cópia de teste (`qa/tmp/menu-aberto/index.html`) com a classe `menu-aberto` aplicada à mão, porque o Edge headless não clica. O clique real, o Escape e o foco pelo teclado não foram testados num navegador de verdade.

---

## HTML

Verificado por `qa/checar.py`:
- tags balanceadas, sem tag aberta ou fechada fora de ordem: OK
- ids únicos: OK
- um único `h1` (hero): OK
- headings sem pulo de nível: OK
- todo `img` com `alt`: OK (o logo e a foto têm texto; a marca decorativa tem `alt=""` e `aria-hidden`)
- âncoras do menu (`#inicio`, `#sobre`, `#areas`, `#como-funciona`, `#duvidas`, `#contato`) têm seção com o mesmo id: OK
- `aria-labelledby` e `aria-controls` apontam para ids existentes: OK
- arquivos referenciados existem (`css/style.css`, `js/main.js`, `assets/*`): OK

## Links

- `wa.me`: número `5583998093166` (55 + DDD 83 + número). Conferido com o briefing. Mensagens codificadas com `encodeURIComponent` (exemplo: `https://wa.me/5583998093166?text=Ol%C3%A1!%20Vim%20pelo%20site...`). Saída completa do script no terminal.
- `mailto:rhayron10@gmail.com`: OK.
- Instagram: `https://www.instagram.com/klaiver.advocacia/`: OK.
- Nenhum link quebrado para arquivos locais.

---

## Acessibilidade

**Contraste (WCAG AA, texto normal = 4,5:1, não texto = 3:1):** todos os pares do CSS passam.

| Par | Razão | Situação |
|---|---|---|
| Texto `#F2EDE4` sobre `#0A0A0A` | 16,98:1 | OK |
| Cinza-claro `#A8A196` sobre `#0A0A0A` | 7,73:1 | OK |
| Ouro `#C0925B` sobre `#0A0A0A` | 7,07:1 | OK |
| Ouro-claro `#D4A977` sobre `#0A0A0A` | 9,18:1 | OK |
| Cinza-claro sobre grafite `#161513` | 7,13:1 | OK |
| Ouro sobre grafite | 6,52:1 | OK |
| Preto sobre ouro (botão) | 7,07:1 | OK |
| Tinta `#141210` sobre marfim `#F4EFE6` | 16,32:1 | OK |
| Cinza-quente `#5C5850` sobre marfim | 6,18:1 | OK |
| Bronze `#7A5628` sobre marfim | 5,75:1 | OK |
| Ícone preto sobre verde WhatsApp (não texto) | 9,98:1 | OK |
| Foco ouro-claro sobre preto (não texto) | 9,18:1 | OK |
| Foco bronze sobre marfim (não texto) | 5,75:1 | OK |

- **Foco visível:** `:focus-visible` definido com contorno de 2px. Há contraste específico para fundo claro e escuro. OK.
- **Link de pular:** `.pular` existe e fica visível no foco. OK.
- **Menu:** `aria-expanded` e `aria-controls` no botão. O `aria-label` muda entre "Abrir menu" e "Fechar menu". Escape fecha e devolve o foco ao botão. OK.
- **Botão flutuante:** tem `aria-label` completo ("Falar com o escritório pelo WhatsApp (abre em nova aba)"). OK.
- **Movimento:** `prefers-reduced-motion` respeitado (transições e animação da FAQ). OK.
- **Links que abrem nova aba:** têm `<span class="sr-only">` avisando. OK.

## SEO

- `<title>` com 58 caracteres: OK.
- `<meta name="description">` com 152 caracteres: OK.
- Open Graph: `og:title`, `og:description`, `og:type` e `og:locale` presentes. Faltam `og:image` (I-3) e `og:url` (A-4).
- JSON-LD: JSON válido, mas só via JS (I-2).
- `<html lang="pt-BR">`: OK.

## Conformidade com a OAB

Verificado por `qa/checar.py` nos textos visíveis, nos atributos e no `main.js`:
- termos proibidos (grátis, gratuito, garant*, o melhor, melhor, especialista, assessor, presidente, CEO, depoimento, preço, R$, desconto, corra, últimas vagas, líder, ex-, cliente, caso de sucesso, sucesso, ganhe, urgente, imperdível): **nenhuma ocorrência**
- nome e OAB visíveis: **sim**, no hero e no rodapé. Mas o número da OAB depende de JS (I-1)
- aviso no rodapé ("não substituem a consulta com um advogado" e a referência ao CED e ao Provimento 205/2021): **presente**
- cargos ou funções: **nenhum**. "Advogado" aparece como profissão, não como cargo
- depoimentos, casos, preços, gratuidade: **nenhum**
- "especialista": **não usado**. O texto diz "atuação em"
- urgência apelativa: **uma frase soft** (A-3)

## Dados inventados

- Nenhum dado de contato ou fato sobre o Rhayron fora do briefing.
- Dados conferidos com o briefing (`qa/checar.py`): WhatsApp, exibição, e-mail, OAB, cidade, horário, atendimento e Instagram estão iguais ao briefing.
- Endereço: `SITE.endereco` está vazio de propósito, e a linha fica oculta. Não é erro. O briefing previa o marcador `[ENDEREÇO]`, que não aparece no site. Registrado só como informação.
- As referências legais da FAQ (CLT arts. 2º, 3º, 11, 477 §6º; CF art. 7º XXIX; Decreto 3.048/1999 art. 305 §1º; Lei 8.742/1993 art. 20) são de conteúdo da Pena. Não verifiquei o texto de cada artigo, só confirmei que não há dado inventado sobre o Rhayron.

---

## Scripts e arquivos desta auditoria

- `qa/checar.py`: HTML, ids, links, âncoras, OAB, termos proibidos, metadados, contraste. Gera `qa/checar-saida.json`. Rodar com `python qa/checar.py`.
- `qa/jsonld.js`: executa `js/main.js` com DOM simulado e valida o JSON-LD. Gera `qa/jsonld-saida.json`. Rodar com `node qa/jsonld.js`.
- `qa/tmp/probe/sonda.html`: mede rolagem horizontal e elementos que passam da largura. Rodar com `--allow-file-access-from-files`.
- `qa/tmp/` tem os temporários (iframes e cópia do menu aberto).
- Capturas: `qa/lupa-360.png`, `qa/lupa-390.png`, `qa/lupa-390-menu-aberto.png`, `qa/lupa-390-dobra-faq.png`, `qa/lupa-768.png`, `qa/lupa-1024.png`, `qa/lupa-1440.png`.

---

## Rodada 1

**Revisor:** Lupa · **Escopo:** checagem final das correções de `docs/correcoes-rodada-1.md` (itens 1 a 21) e busca de regressões. Mesmo critério da auditoria inicial: REPROVADO só com bloqueante.

### Veredito: **APROVADO** (0 bloqueantes, 0 importantes, 3 ajustes novos)

### Itens da lista

| # | Item | Situação | Observação |
|---|---|---|---|
| 1 | Texto de reserva em `data-site`, `href` reais e comentário no SITE | FEITO | Valores conferem com o briefing. wa.me, mailto e Instagram já têm `href` no HTML. Comentário em `js/main.js` linhas 11 a 13. |
| 2 | JSON-LD estático no `<head>` (`id="jsonld"`) | FEITO | JSON válido. `knowsAbout` com Família e Sucessões. Sem endereço. O JS atualiza o mesmo bloco. |
| 3 | `assets/og-image.jpg` 1200×630 e metas OG e Twitter | FEITO | Arquivo tem 1200×630. Fundo preto com textura, logo à esquerda, textos conferem. `og:image` e `twitter:card` com o comentário TROCAR. |
| 4 | `canonical` e `og:url` (ADIADO) | NÃO FEITO (correto) | Só o comentário no `<head>`. |
| 5 | Fallback `addListener` do `matchMedia` | FEITO | `js/main.js` linhas 190 e 191. |
| 6 | Frase da FAQ 1 | FEITO | "Por isso, é importante conhecer esses prazos." |
| 7 | H2 da FAQ | FEITO | "O que você precisa saber". Rótulo mantido. |
| 8 | Rótulo de "Como funciona" | FEITO | "Passo a passo". H2 mantido. |
| 9 | Hero no celular | FEITO | Em 360 e 390, a foto aparece dentro da primeira tela de 844px. O botão flutuante fica abaixo do rosto. |
| 10 | Sobre em grafite, grade 5fr/7fr, monograma | FEITO | Hero continua preto. Sem foto repetida e sem numeral. Marca a 7%. |
| 11 | Valores em lista com filetes | FEITO | No desktop, título à esquerda e frase à direita. |
| 12 | Como funciona sem caixas | FEITO | Numerais de 64px no celular e 72px no desktop. Filete horizontal no desktop, vertical no celular. Colunas 1.2fr 1fr 1fr. Ver R1-3. |
| 13 | Numerar rótulos (REJEITADO) | NÃO FEITO (correto) | Os rótulos não têm número. |
| 14 | Escala das áreas | FEITO | 02 e 03 em 2.25rem. Títulos em 2rem. O 01 continua dominante. |
| 15 | Link de texto em Previdenciário e Civil | FEITO | Abrem o WhatsApp com a mensagem da área (`data-wa`). |
| 16 | `nowrap` em `.hero__id` | FEITO | "OAB/PB 34.764" e "João Pessoa – PB" não quebram. |
| 17 | Logo de 44 a 48px a partir de 1024 | FEITO | 48px em 1024 e 1440. Destaque do link ativo (REJEITADO): NÃO FEITO (correto). |
| 18 | Textura no rodapé | FEITO | Mesmo ruído do hero. |
| 19 | Sinal da FAQ em bronze, 20px, padding de 24px | FEITO | |
| 20 | `padding-block: clamp(72px, 10vw, 128px)` | FEITO | |
| 21 | Botão flutuante a 24px no desktop e espaço no rodapé | FEITO, com ressalva | Em 1024 e 1440, o botão não cobre texto no fim da página. A captura da dobra da FAQ no celular não ficou na FAQ (ver Limitações). |

**Regressões:** nenhuma de sobreposição, rolagem horizontal ou botão cobrindo conteúdo fora do aceito pelo Maestro. A sonda (`qa/tmp/probe/r1-sonda.html`) mede `scrollWidth` igual à largura menos 15px, que é a barra de rolagem do iframe, em 360, 390, 768, 1024 e 1440. A única caixa que passa da tela é `img.contato__marca`, cortada pelo `overflow: hidden` da seção, como já registrado.

### Ajustes novos

Não sei se são regressões, porque o relatório anterior não as registrou. Ficam como ajuste.

- **R1-1. "e-mail" quebra em "e-" / "mail"** no parágrafo de Contato, em 768, 1024 e 1440.
  - **Onde:** `index.html` linha 283.
  - **Como corrigir:** envolver "e-mail" em `<span class="nb">e-mail</span>`. A classe `.nb` já existe no CSS.
- **R1-2. "entendê-los." quebra em "entendê-" / "los."** no H1, em 360.
  - **Onde:** `index.html` linha 77.
  - **Como corrigir:** `<span class="nb">entendê-los.</span>`. Em 390 e acima cabe em uma linha.
- **R1-3. Palavra órfã "etapa"** no título do passo 3 ("Acompanhamos cada / etapa"), em 360, 768, 1024 e 1440.
  - **Onde:** `index.html` linha 213 e `css/style.css` linha 334 (`.passos h3`).
  - **Como corrigir:** `text-wrap: balance` em `.passos h3`, ou `cada&nbsp;etapa` no HTML.

### Conformidade e dados

Sem mudança. `qa/checar.py` não encontrou termo proibido, nome e OAB estão visíveis, e o aviso do rodapé continua. Não há dado inventado.

### Limitações desta checagem

- **Captura da FAQ** (`qa/lupa-r1-390-dobra-faq.png`): o `#duvidas` não rolou no iframe, e a captura mostra "Como funciona". Por isso não consegui confirmar o botão sobre a FAQ nessa dobra, e o item 21 fica com essa verificação pendente. O botão cobrindo o fim de linhas no meio da página é aceito pelo Maestro e não conta como problema.
- O aviso `[ajuste] index.html: há JSON-LD estático` do `qa/checar.py` é falso positivo. A regra antiga acusava a ausência do bloco. Não afeta o veredito. O script precisa de ajuste.
- Menu aberto, clique real, Escape e foco pelo teclado não foram testados de novo. Continua a limitação da auditoria inicial.
- As capturas da Forja (`qa/forja-r1-390.png`, `qa/forja-r1-1440.png`, `qa/forja-r1-390-dobra.png`) existem. Não as avaliei; a minha checagem é a de `qa/lupa-r1-*`.

### Capturas e scripts desta rodada

- `qa/lupa-r1-360.png`, `qa/lupa-r1-390.png`, `qa/lupa-r1-768.png`, `qa/lupa-r1-1024.png`, `qa/lupa-r1-1440.png`, `qa/lupa-r1-390-dobra.png`, `qa/lupa-r1-390-dobra-faq.png`.
- Temporários em `qa/tmp/`: `r1-dobra390.html`, `r1-faq390.html`, `probe/r1-sonda.html`, `probe/r1-dom.html` e os recortes `c360-*.png`, `c390-*.png`, `c768-*.png`, `c1024-*.png`, `c1440-*.png`.
- `qa/checar.py` e `qa/jsonld.js` rodados nesta rodada.
