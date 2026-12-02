# Revisão visual — Prisma

Base: `qa/forja-1440.png`, `qa/forja-390.png`, recortes novos em `qa/tmp/r_hero.png` (1440×900) e `qa/tmp/r_mhero.png` (iframe 390×844), `css/style.css` e `docs/identidade-visual.md`.
Limite: as capturas de página inteira chegam reduzidas (480px e 87px de largura). Hero 1440 e hero 390 foram vistos em tamanho real. As demais seções foram avaliadas na visão geral reduzida e pelo CSS; os valores abaixo precisam de conferência final em tamanho real.

**Nota geral: 7,5 / 10.** Paleta, tipografia, filetes e o hero estão fiéis e fora do genérico. Perde pontos porque a identidade previa foto no Sobre, numeração em todas as seções e timeline no "Como funciona", e isso não foi entregue; o resultado fica mais plano e mais repetitivo do que o planejado.

## O que está fiel (manter)
- **Paleta:** preto `#0A0A0A`, ouro `#C0925B` e marfim `#F4EFE6` aplicados como definido. Ouro como texto só em fundo escuro, Bronze em fundo claro. Nenhuma cor fora da paleta, exceto o WhatsApp, que é a exceção prevista.
- **Tipografia:** Urbanist 800 no H1 e nos H2, Inter no corpo, eyebrow em caixa alta com `.3em` e filete de 32px. Fica fiel ao logo.
- **Hero 1440:** grade assimétrica, H1 grande com "direitos." em ouro, foto real com máscara de fade que emerge do preto, textura de ruído discreta e filete dourado na base. Sem banco de imagem, sem pílulas, sem sombras. Atende à decisão 7.
- **Áreas:** lista editorial com filetes, não cards. O "01" gigante em Bronze funciona.
- **Contato:** monograma RK em marca d'água, lista com filetes. Rodapé com logo, OAB e aviso.
- **Alternância:** escuro, escuro, claro, escuro, claro, escuro, preto. Nunca duas claras seguidas.

## Ajustes por prioridade

### P1 — Alto impacto

1. **Hero mobile (390): a foto some da primeira tela.** Elemento: `.hero__foto` (css/style.css:251) e `.hero__id`. Na primeira dobra só aparece a cabeça do Rhayron cortada pelo botão flutuante, e o hero perde o rosto, que é o principal diferencial.
   - No celular, mostrar a foto **antes** do texto ou ao lado do H1, ou reduzir o espaço acima.
   - Sugestão: reduzir `.hero__id` `margin-top` de 40px para 24px e `.hero__sub` `margin-top` para 16px.
   - Colocar `.hero__foto` com `width: min(62%, 280px)` e `margin-top: -8px`, de modo que ao menos o rosto e os ombros apareçam em 844px de altura. A alternativa é recortar a foto em `object-fit: cover; object-position: top; height: 340px`.
   - Mover o `.botao` flutuante para `bottom: 16px; right: 16px`, com 52px de lado, para não cobrir o rosto.
2. **Sobre (seção 02): falta a foto e a numeração prevista.** Elemento: `#sobre` (`.sobre__grade`). A direção pedia foto grande à esquerda com filete dourado deslocado e numeral "01". Hoje a seção é só texto, e o escuro do Sobre colado no escuro do hero vira um bloco único e longo.
   - Foto 2 (retrato de ambiente, diferente da do hero) vem do Rhayron `[CONFIRMAR: outra foto]`. Se não houver, **recolher** o Sobre e deixar o texto na coluna direita (grid `5fr 7fr`), com o monograma RK a `opacity: .07` à esquerda.
   - Alternativa: tornar o Sobre **Marfim** e as Áreas **Areia** (`#EDE6D8`), trocando o ritmo para escuro, claro, claro. Isso quebra a regra "nunca duas claras seguidas"; só faça se o Maestro aprovar. Prefiro a primeira opção.
3. **"Como funciona": timeline e hierarquia.** Elemento: `.passos` e `.passo__num` (css/style.css:321). Hoje são três colunas iguais com numerais pequenos em caixas de 1px. É a parte mais próxima do layout "três cards iguais" da decisão 7.
   - Remover as caixas e usar numerais em Urbanist 800 de 64–72px em ouro (`#C0925B`, `opacity: 1`).
   - Ligar os três com um filete horizontal de 1px `#9A7440` passando pela linha do numeral (desktop).
   - Dar largura desigual: `grid-template-columns: 1.2fr 1fr 1fr`, e alinhar o primeiro passo mais à esquerda.
   - No celular, usar timeline vertical com filete à esquerda a 20px.

### P2 — Médio

4. **Numeração das seções ausente.** Elementos: todos os `.rotulo`. A identidade prevê `01 / 02 / 03…` em ouro como ornamento. Hoje só aparecem os numerais das áreas.
   - Trocar o texto do rótulo para `02 — SOBRE O ESCRITÓRIO`, `03 — ÁREAS DE ATUAÇÃO`, `04 — COMO FUNCIONA`, `05 — DÚVIDAS`, `06 — CONTATO`.
   - O número deve estar em Urbanist 700 e o texto continua a `.3em`.
   - Cuidado para não conflitar com o "01/02/03" das áreas: ao numerar as seções, renomear os numerais das áreas para "I / II / III" ou tirar o numeral gigante só do foco.
5. **Áreas: salto de escala grande demais entre 01 e 02/03.** Elementos: `.area--foco .area__num` (4,5rem) contra `.area__num` (.875rem). Trabalhista deve ter peso maior, mas 02 e 03 viram quase legenda e parecem outra lista.
   - Subir `.area__num` das demais para `2.25rem`, peso 800, cor Bronze a 70%.
   - Subir o `h3` das demais de 1.625rem para `2rem`, `font-weight: 800`.
   - Manter o 01 em 4.5rem → 5.5rem no desktop.
6. **Botões das áreas.** Elemento: `.area__cab .botao` (pretos, `width: 100%` no celular). Três botões pretos idênticos repetem o padrão. Manter só em Trabalhista (`.botao--escuro`) e transformar os de Previdenciário e Civil em `.link-seta` com o filete `#9A7440`, pois o botão cheio fica reservado ao principal.
7. **Hero 1440 e 390: linha de identificação com quebra órfã.** Elemento: `.hero__id`. O texto "Rhayron Klaiver · Advogado · OAB/PB 34.764 · João Pessoa – PB" quebra deixando "– PB" sozinho em duas telas.
   - Aplicar `white-space: nowrap` em "OAB/PB 34.764" e "João Pessoa – PB" (spans), ou separar em duas linhas: nome e OAB na primeira, cidade na segunda.
   - Aumentar `letter-spacing` de `.04em` para `.08em`, cor `#D4A977` (contraste 9,18).
8. **Menu do header no desktop.** Elemento: `.topo` nav em 1440. Os links estão em marfim sem destaque de página ativa e o logo (36px) fica pequeno para 1440.
   - Subir o logo para `height: 44px` a partir de 1024px (a identidade diz 48–56px no desktop).
   - Adicionar sublinhado de 1px `#C0925B` a 6px abaixo do item ativo (scrollspy), sem animação extra.

### P3 — Refino

9. **Textura.** Elemento: `.hero` (ruído a 5%). Está discreta demais para ser percebida; a identidade pede ruído no hero e no rodapé. O hero tem; conferir o rodapé (`.rodape`) e aplicar a mesma textura.
   - Subir o `.05` da `feColorMatrix` para `.07` e repetir no rodapé.
10. **Contraste entre Sobre e Hero.** Elemento: `#sobre` `background`. Usar `#0A0A0A` no hero e `#161513` (Grafite) no Sobre, para separar os dois blocos escuros além do filete. Isso respeita a regra de alternância e dá ritmo.
11. **Valores do Sobre (Clareza, Proximidade, Compromisso).** Elemento: `.valores`. São três colunas iguais com título em ouro; é a segunda aparição do padrão "três blocos iguais". Transformar em lista vertical com filetes, numerais pequenos e texto à direita, no mesmo formato das áreas, ou reduzir para um parágrafo.
12. **FAQ.** Elemento: sinal `+`. Hoje cinza/escuro; usar Bronze `#7A5628` e 20px, e `–` quando aberto (conforme a direção). Aumentar o `padding-block` das perguntas para 24px.
13. **Espaço em branco.** Elemento: `.secao` (`padding-block: 72px`). Em desktop está curto para o ar editorial; usar `padding-block: clamp(72px, 10vw, 128px)`. O contato e o FAQ são os que mais ganham.
14. **Botão flutuante.** Elemento: `.flutuante`. Verde `#25D366` com 4px de raio: ok. Em 1440 fica sobre a foto do hero e sobre o rodapé; recuar para `right: 24px; bottom: 24px` e conferir que não cobre links do rodapé em 390.

## Itens que dependem de conteúdo (não são de código)
- `[CONFIRMAR: segunda foto do Rhayron]` para o Sobre (ajuste 2).
- `[ENDEREÇO]` continua pendente no contato (briefing).

## Pontos que atendem à decisão 7 (resumo)
Sem hero centralizado, sem cards com ícone, sem gradientes coloridos, sem sombras difusas, sem pílulas, sem foto de banco, sem animação ao rolar. Os riscos remanescentes de "cara de template" são os três blocos iguais do Sobre (ajuste 11) e dos passos (ajuste 3).
