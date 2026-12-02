# Identidade visual — Rhayron Klaiver Advocacia

Dono: Prisma (Designer de Identidade Visual). Segue as decisões 3 e 7 do `docs/BRIEFING.md`.

**Base desta identidade:** só o `assets/logo-original.png` e a `assets/foto-original.png`, que foram analisados pixel a pixel e abertos para observação.
**Não foi possível** analisar o Instagram nem os sites de referência por captura (veja "Limites" no fim). Onde a decisão veio de conhecimento de design e não de observação, está dito.

---

## 1. Paleta

Dourado amostrado do logo (mediana dos pixels dourados `#C0925B`; faixa p5–p95: `#A17F4A` a `#CFA270`). Fundo do logo: quase preto neutro (~`#090908`, com textura de papel).

| Papel | Nome | Hex | Observação |
|---|---|---|---|
| Fundo escuro principal | Preto | `#0A0A0A` | fundo do logo; seções escuras, header, rodapé |
| Fundo escuro elevado | Grafite | `#161513` | cartões, FAQ aberta, faixas sobre o preto |
| Borda/linha em fundo escuro | Linha grafite | `#2E2A24` | filetes de 1px |
| Dourado médio (marca) | Ouro | `#C0925B` | cor do logo; títulos de destaque, numeração, filetes, ícones |
| Dourado claro | Ouro claro | `#D4A977` | hover, realces, texto dourado pequeno sobre preto |
| Dourado escuro | Ouro escuro | `#9A7440` | só decorativo (linhas, ornamentos); não usar em texto |
| Fundo claro | Marfim | `#F4EFE6` | seções claras (alterna com o preto) |
| Fundo claro alternativo | Areia | `#EDE6D8` | faixa sutil dentro de seção clara |
| Texto sobre claro | Tinta | `#141210` | corpo e títulos em fundo claro |
| Texto secundário sobre claro | Cinza quente | `#5C5850` | legendas, apoio |
| Dourado para texto sobre claro | Bronze | `#7A5628` | rótulos, numeração e links em fundo claro |
| Texto sobre escuro | Marfim texto | `#F2EDE4` | corpo e títulos em fundo escuro |
| Texto secundário sobre escuro | Cinza claro quente | `#A8A196` | apoio em fundo escuro |
| Botão primário | Fundo `#C0925B`, texto `#0A0A0A` | — | hover: fundo `#D4A977` |
| WhatsApp flutuante | `#25D366` com ícone `#0A0A0A` | — | único elemento fora da paleta; justificado por reconhecimento |

### Contraste WCAG AA (razão calculada)
Mínimo AA: 4,5:1 texto normal; 3:1 texto grande (≥24px ou ≥19px bold) e elementos de interface.

| Texto | Fundo | Razão | Resultado |
|---|---|---|---|
| `#F2EDE4` | `#0A0A0A` | 16,98 | AA/AAA |
| `#F2EDE4` | `#161513` | 15,65 | AA/AAA |
| `#A8A196` | `#0A0A0A` | 7,73 | AA/AAA |
| `#A8A196` | `#161513` | 7,13 | AA/AAA |
| `#C0925B` | `#0A0A0A` | 7,07 | AA/AAA (serve para texto) |
| `#D4A977` | `#0A0A0A` | 9,18 | AA/AAA |
| `#C0925B` | `#161513` | 6,52 | AA |
| `#0A0A0A` | `#C0925B` (botão) | 7,07 | AA/AAA |
| `#0A0A0A` | `#D4A977` (botão hover) | 9,18 | AA/AAA |
| `#0A0A0A` | `#25D366` (WhatsApp) | 9,98 | AA/AAA |
| `#141210` | `#F4EFE6` | 16,32 | AA/AAA |
| `#141210` | `#EDE6D8` | 15,05 | AA/AAA |
| `#5C5850` | `#F4EFE6` | 6,18 | AA |
| `#5C5850` | `#EDE6D8` | 5,70 | AA |
| `#7A5628` | `#F4EFE6` | 5,75 | AA |
| `#7A5628` | `#EDE6D8` | 5,30 | AA |

**Reprovados — não usar:**
- `#C0925B` sobre `#F4EFE6`: **2,44** (falha). O dourado de marca **nunca** vira texto em fundo claro; use o Bronze `#7A5628`.
- `#9A7440` sobre `#0A0A0A`: 4,66 (passa raspando; só para ornamento, não para texto).
- `#C0925B` como linha/borda decorativa em fundo claro: tolerável (não é texto), mas prefira `#9A7440`.

## 2. Tipografia

Comparadas, renderizadas em ouro sobre preto ao lado do logo: Sora, Outfit, Urbanist, Lexend, Poppins, Plus Jakarta Sans, Figtree. O logo tem "a" de dois andares, "y" de cauda reta, espaçamento justo e largura generosa. Resultado:

- **Mais próxima: Urbanist ExtraBold (800).** Letras e proporção quase idênticas às do logo. Sora e Lexend ficaram largas demais; Outfit tem "a" de um andar (não bate); Poppins é próxima, porém mais pesada e aberta.
- **Títulos:** Urbanist, pesos 700 e 800. "ADVOCACIA" e rótulos em caixa alta: Urbanist 500–600, `letter-spacing: .3em`.
- **Corpo:** **Inter** 400 e 500 (neutra, legível em celular, combina com geometria do Urbanist). Alternativa se quiser uma só família: Urbanist 500 no corpo.
- **Serifa:** **não usar.** A marca é sans geométrica (decisão 3); serifa criaria uma segunda voz sem justificativa. O ar "editorial" da decisão 7 vem de escala grande, peso 800 em títulos, espaço em branco e numeração, não de serifa.

```html
<link href="https://fonts.googleapis.com/css2?family=Urbanist:wght@500;600;700;800&family=Inter:wght@400;500&display=swap" rel="stylesheet">
```

**Escala (mobile → desktop):**
| Uso | Fonte/peso | Tamanho | Entrelinha |
|---|---|---|---|
| H1 hero | Urbanist 800 | 40px → 80px (`clamp(2.5rem, 8vw, 5rem)`) | 1,05; `letter-spacing: -.02em` |
| H2 seção | Urbanist 800 | 30px → 52px | 1,1; `-.015em` |
| H3 | Urbanist 700 | 20px → 26px | 1,25 |
| Rótulo/eyebrow | Urbanist 600, caixa alta | 12–13px | `letter-spacing: .3em` |
| Numeração 01, 02… | Urbanist 700 | 14px (ouro) ou 96px+ decorativo | — |
| Corpo | Inter 400 | 17px → 18px | 1,65 |
| Botão | Urbanist 700 | 15–16px | — |

## 3. Estilo

- **Cantos:** quase retos. `border-radius: 2px` em botões e cartões; foto com cantos retos. **Sem pílulas** (decisão 7).
- **Linhas:** filetes de 1px (`#2E2A24` no escuro, `#9A7440` a 40% no claro) separando seções e itens de lista. A linha fina é o ornamento principal.
- **Sombras:** nenhuma sombra grande. No máximo `0 1px 0` de linha. Profundidade vem de contraste preto/grafite.
- **Textura:** o preto do logo é texturizado (papel/couro fino). Reproduzir com um ruído sutil sobre `#0A0A0A` (PNG/SVG de ruído de 3–5% de opacidade, `background-blend`), **só** no hero e no rodapé. Sem gradientes coloridos, sem manchas desfocadas.
- **Dourado metálico:** em elementos grandes (monograma decorativo, numerais gigantes) pode-se usar um gradiente linear **sutil** de `#A17F4A` → `#C0925B` → `#CFA270`, imitando o metal do logo. Em texto corrente e botões: cor chapada.
- **Foto:** a foto real do Rhayron (terno azul-marinho sobre fundo escuro, 652×842) já tem fundo quase preto: integra direto ao fundo `#0A0A0A`. Aplicar máscara de fade nas bordas ou alinhar à borda da seção para a foto parecer emergir do fundo. Sem bordas arredondadas, sem moldura. Filete dourado de 1px deslocado (offset 12–16px) atrás/ao lado é opcional.
- **Ícones:** poucos. Linha fina de 1,5px, dourado, estilo único (ex.: Lucide/Phosphor Thin). Nada de ícone em todo bloco; numeração (01, 02, 03) substitui ícone nas áreas e nos passos.
- **Monograma RK:** pode aparecer grande e recortado, em ouro a 6–10% de opacidade, como marca d'água em seções escuras.
- **Alternância:** Hero (escuro) → Sobre (escuro, foto) → Áreas (claro, marfim) → Como funciona (escuro) → FAQ (claro) → Contato (escuro) → Rodapé (preto). Nunca duas seções claras seguidas.
- **Movimento:** hover do botão (fundo ouro → ouro claro), abertura da FAQ e menu. Uma microinteração por componente; respeitar `prefers-reduced-motion`.

## 4. Logo

Arquivos (todos recriados em vetor a partir do original, sem inventar nada):
- `assets/logo.svg` — monograma + "Rhayron Klaiver" + "ADVOCACIA", ouro `#C0925B`, sem fundo; texto convertido em paths (Urbanist 800 / 500), então renderiza igual sem a fonte instalada. viewBox `20 10 780 160` (proporção ≈ 4,9:1).
- `assets/logo-mono.svg` — só o monograma RK, ouro, sem fundo. viewBox `22 12 204 152`.
- Originais intactos: `assets/logo-original.png` (828×183), `assets/foto-original.png`.

**Uso:**
| Onde | Arquivo | Tamanho |
|---|---|---|
| Header (fundo preto) | `logo.svg` | altura 36–44px no mobile (largura ≈ 180–215px); 48–56px no desktop |
| Header comprimido ao rolar | `logo-mono.svg` | altura 32px |
| Hero | `logo.svg` pequeno ou nenhum (o H1 já carrega o nome) | — |
| Rodapé | `logo.svg` | altura 56–64px |
| Favicon | `logo-mono.svg` (gerar também PNG 32/180/512 sobre `#0A0A0A`, pois o ouro sem fundo some em abas claras) | 32×32 mínimo |
| Marca d'água | `logo-mono.svg` | grande, 6–10% de opacidade |

- **Fundo escuro (padrão):** ouro `#C0925B`.
- **Fundo claro:** o ouro de marca falha contraste (2,44:1). Usar o SVG com `fill="#7A5628"` (Bronze) ou `#141210`. Evite o logo em fundo claro no header; mantenha o header sempre escuro.
- Área de respiro: no mínimo a altura do "R" do monograma / 2 em todos os lados. Não esticar, não girar, não aplicar sombra.
- Tamanho mínimo do logo completo: 150px de largura (abaixo disso "ADVOCACIA" perde leitura; use só o monograma).

**Fidelidade do SVG:** renderizado no Edge e sobreposto ao original por diferença (`mix-blend-mode: difference`), o monograma coincide quase por inteiro (diferença só em fio de 1px nas bordas, já que as curvas do R foram aproximadas por bézier). O texto usa Urbanist 800, ajustado para ocupar exatamente a mesma largura/altura do original; as letras são muito parecidas, com traço ligeiramente mais grosso no SVG. "ADVOCACIA" usa Urbanist 500 com espaçamento ajustado à largura original. O dourado do SVG é chapado (o original tem textura metálica), por escolha: fica limpo em qualquer tamanho.

## 5. Direção de cada seção (alinhada à decisão 7)

Princípios: alinhamento à esquerda, grade assimétrica (colunas 7/5 ou 8/4), muito espaço em branco, numeração `01 / 02 / 03…` em ouro como ornamento, filetes finos. Nada de hero centralizado + 3 cards iguais.

1. **Hero (escuro, ruído sutil).** Grade assimétrica: texto à esquerda (≈ 60%), foto do Rhayron à direita (≈ 40%), recortada para emergir do preto. H1 gigante em Urbanist 800 marfim, com uma palavra-chave em ouro. Linha fina dourada e eyebrow "ADVOCACIA · JOÃO PESSOA – PB" em caixa alta espaçada. Nome e **OAB/PB 34.764** visíveis. Um botão primário (ouro, cantos 2px) "Falar no WhatsApp" e um link de texto com seta. Sem promessa de resultado.
2. **Sobre (escuro).** Foto grande à esquerda com filete dourado deslocado; texto à direita, mais estreito. Numeral "01" em ouro. Parágrafo curto, sem cargos e sem números inventados (`[CONFIRMAR: formação]` se o texto pedir).
3. **Áreas de atuação (claro, marfim).** Lista editorial, **não cards**: três linhas largas separadas por filetes, cada uma com numeral grande (01 Trabalhista, 02 Previdenciário, 03 Civil), título em Urbanist 800, descrição curta e "Família e Sucessões" listados dentro de Civil. Trabalhista com mais peso (maior, primeiro, ocupa mais largura). Numerais em Bronze `#7A5628`. Sem ícones.
4. **Como funciona o atendimento (escuro).** Passos numerados na horizontal (desktop) com linha dourada fina ligando-os (timeline), vertical no celular. Numerais grandes em ouro; atendimento presencial e online; horário seg–sex, 8h às 17h.
5. **Dúvidas frequentes (claro).** Título à esquerda fixo, acordeão à direita. Linhas de 1px entre perguntas, sinal `+`/`–` em Bronze, abertura suave (única animação), sem caixas nem sombras.
6. **Contato (escuro).** Duas colunas: à esquerda, H2 e botão grande de WhatsApp (`(83) 99809-3166`); à direita, lista em linhas com filete: e-mail `rklaiver.adv@gmail.com`, horário, endereço `[ENDEREÇO]`, "João Pessoa – PB", presencial e online. Monograma RK gigante a 6–10% ao fundo.
7. **Rodapé (preto `#0A0A0A`, textura).** `logo.svg`, nome + **OAB/PB 34.764**, links de seção, contato, filete dourado no topo. Aviso OAB em cinza claro `#A8A196`, 13–14px: conteúdo informativo, não substitui consulta, conforme CED e Provimento 205/2021.

Botão flutuante de WhatsApp: círculo/quadrado de cantos 2–4px no canto inferior direito, `#25D366`, ícone `#0A0A0A`, presente em todas as telas.

## 6. Referências de execução

**Honestidade sobre o que foi visto.** Pelo portal só foi possível **ver, como miniatura, uma captura da galeria Landdding (tag `institutional`)**; capturas adicionais e navegação nos sites completos foram vetadas pelo Maestro. As listas de `corporate` e `finance` foram lidas só em texto (nomes), sem imagem. Portanto abaixo: o que é **[visto]** (miniatura) e o que é **[conhecimento de design, não verificado]**. Lupa/Maestro: conferir os sites antes de usar como régua.

1. **Old Tom Capital — https://oldtomcapital.com** (via Landdding: https://landdding.com/l/oldtomcapital-com-3bf0564e)
   - **[visto, miniatura]** foto monocromática de grande formato com título em sans leve sobreposto no canto, quadro pequeno claro com texto de apoio.
   - **Aproveitar:** foto grande como protagonista, título sobre a foto, poucos elementos, tom institucional sóbrio.
   - **Evitar:** título leve/fino demais (nossa marca é bold) e foto de paisagem; usar a foto real do Rhayron.
2. **TitanGate Equity — https://titangatequity.com** (via Landdding: https://landdding.com/l/titangatequity-com-205f5776)
   - **[visto, miniatura]** fundo escuro com formas diagonais em tom azul, título centralizado pequeno, muito vazio.
   - **Aproveitar:** fundo escuro dominante e vazio generoso (confere com o preto da marca); as diagonais lembram as diagonais do monograma RK, que podem inspirar um ornamento de linhas diagonais finas em ouro.
   - **Evitar:** título centralizado e o azul-elétrico (genérico, fora da marca).
3. **Cravath, Swaine & Moore — https://www.cravath.com** **[conhecimento de design, não verificado; não foi aberto]**
   - Escolhido por memória como exemplo de site de advocacia sóbrio, com hierarquia tipográfica e muito espaço em branco.
   - **Aproveitar (a confirmar):** hierarquia editorial, listas por linhas com filetes, ausência de imagens de banco.
   - **Evitar:** tom frio e corporativo de grande banca; o nosso é de atendimento ao trabalhador, mais próximo.
   - **Substituir** por outro site se a conferência visual não confirmar.

## 7. Limites e pendências
- Instagram @klaiver.advocacia e @rhayron_klaiver **não foram abertos**; nenhuma decisão aqui se apoia neles. A foto usada é a `foto-original.png` do usuário (`assets/foto-rhayron.jpg` não foi criado). Se Forja precisar de JPG otimizado, converter da original sem sobrescrevê-la.
- O dourado e o preto vêm da amostragem do `logo-original.png`; os tons claros (Marfim, Areia, Bronze) e os de apoio são **derivados** por mim para fundos claros e foram validados por contraste.
- Fontes: Urbanist foi escolhida por comparação visual lado a lado com o logo; Inter para corpo é escolha de design, não vem do logo.
- Uma captura do portal foi copiada de %TEMP% para `qa/tmp/` antes da instrução contrária; já foi apagada. `qa/tmp/` contém apenas arquivos de trabalho (fontes baixadas, scripts, comparações) e pode ser removida.
