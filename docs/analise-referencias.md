# Análise das referências visuais

Dono: Prisma. Estudo feito em 02/12/2026, sem editar nenhum arquivo do site. Capturas feitas com o Edge headless e salvas em `qa/tmp/refs/` (versões reduzidas `*_s.png`).

**Honestidade sobre o que foi visto:** as galerias pedidas trouxeram pouco material institucional, e vários sites bloquearam o acesso automatizado. Foram vistos de verdade **7 sites/galerias** (abaixo), mais o site do Klaiver no ar em 500 px para comparação. As observações de tipografia vêm da leitura visual das capturas, não do CSS dos sites. Quando digo o nome de uma família, é a mais parecida, não uma confirmação.

## 1. Referências vistas

| Referência | URL | O que faz bem | Captura |
|---|---|---|---|
| **Cravath, Swaine & Moore** (escritório) | cravath.com | Serifa clássica (estilo Garamond) em azul-marinho sobre fundo quase branco. Títulos grandes e leves, entrelinha ~1,5 no texto longo. Rótulos em caixa alta com espaçamento largo (`PRACTICES`, `LEARN MORE`). Seções numeradas (`01 Overview`, `02 Practices`) com recuo do texto em relação ao título. Filetes finos. Nenhuma foto de banco no topo. | `cravath.png`, `cravath_s.png`, `cravath500.png` |
| **Sullivan & Cromwell** (escritório) | sullcrom.com | Fundo creme quente, texto quase preto, serifa nos títulos e sans no apoio. Listas separadas por filetes de 1 px, sem cartões pesados. Títulos de bloco em caixa alta pequena com linha grossa embaixo. Fotos reais de sócios em recorte pequeno, não gigantes. Cartões com borda de 1 px e cantos retos. Topo com muito ar. | `sullcrom.png`, `sullcrom_s.png` |
| **Pinheiro Neto Advogados** (escritório, Brasil) | pinheironeto.com.br | Logo em serifa com caixa alta espaçada ("ADVOGADOS" miúdo). Hero com foto de textura (detalhe de folha, madeira), não de pessoas posando nem de martelo. Texto do hero curto, pequeno e à esquerda embaixo. Bloco "Atuação" com um pequeno marcador vertical colorido ao lado do título. Aviso de cookies sóbrio. | `pinheironeto.png`, `pinheironeto_s.png`, `pinheironeto500.png` |
| **godly.website** (galeria) | godly.website | Vitrine, não um site para copiar. Serviu para ver a tendência: muito preto e branco, tipografia grande, minimalismo. Quase tudo é de tecnologia e criativo, sem institucional. | `godly.png`, `godly_s.png` |
| **landdding.com** (galeria) | landdding.com | Vitrine do dia, tela inicial com poucos sites institucionais. Dá para ver a recorrência de tipografia enorme e fundo escuro com um único verde ou dourado de destaque. Não consegui abrir as categorias Institutional, Corporate e Finance (só a página inicial foi capturada). | `landdding.png`, `landdding_s.png` |
| **fontinlogo.com** (fontes de logos) | fontinlogo.com | Mostra que marcas de peso usam sans geométricas e grotescas (Avant Garde para adidas, Myriad para Adobe, Helvetica, Cereal para Airbnb). Só a home foi capturada, as categorias Serif e Professional Services não. | `fontinlogo.png`, `fontinlogo_s.png` |
| **60fps.design** (microinterações) | 60fps.design | Catálogo de interações de apps. Os vídeos não aparecem; usei só os títulos (ex.: "Intro Card Split", "Swipe Up", "Circle Shuffle"). Nada disso se transfere direto para um site institucional. As ideias aplicáveis estão na seção 3. | `60fps.png`, `60fps_s.png` |
| **Klaiver no ar, 500 px** (comparação) | klaiver-advocacia.vercel.app | Margem lateral de 24 px confirmada. Hero legível, botão grande, foto com boa presença. | `site500.png`, `site500_b.png`, `mobile_cmp.png` (Cravath, Pinheiro Neto e Klaiver lado a lado) |

**Bloqueadas ou vazias (anotado e seguido adiante):**
- land-book.com: página "Executando verificação de segurança" (Cloudflare). `landbook.png`.
- recent.design: a captura não foi gerada (a página não carregou no Edge headless).
- lazard.com: 403. `lazard.png`.
- mattosfilho.com.br: verificação Cloudflare. `mattos.png`.
- machadomeyer.com.br: Access Denied. `machado.png`.

Por isso land-book e recent.design ficam sem análise. Para cobrir o buraco, usei três sites reais de escritórios de advocacia (Cravath, Sullivan & Cromwell, Pinheiro Neto), que valem mais para este caso do que as galerias.

## 2. Comparação com o celular atual

Pelo `mobile_cmp.png` (500 px):
- **Margens.** 24 px funcionam: o Klaiver tem a mesma respiração lateral do Cravath (~20–24 px) e mais do que o Pinheiro Neto. A queixa de "apertado" não se confirma na margem; vem mais do **ritmo vertical dentro das seções escuras** (blocos de texto contínuos, listas com pouco espaço entre itens, texto cinza sobre grafite o tempo todo).
- **Hero.** O H1 em Urbanist 800 com "direitos." em dourado é forte e legível. O Cravath e o Pinheiro Neto usam títulos bem menores e mais leves; aqui o peso 800 é coerente com o logo, então mantém.
- **Texto corrido.** Cravath usa serifa com entrelinha larga; o Klaiver usa Inter 17 px com 1,65, que está bom. O que falta é variar o fundo: a página fica escura por muitas telas seguidas no celular (hero, sobre, valores), e a alternância só chega nas áreas.
- **WhatsApp flutuante.** Em 500 px o botão verde cobre o canto direito do conteúdo (visto sobre a linha dourada em "Como podemos ajudar"). Não é erro, mas pode tapar o fim de textos e botões.

## 3. O que se aplica ao site do Klaiver (10 propostas)

| # | Prio | Problema ou oportunidade | Mudança concreta | Esforço | Onde |
|---|---|---|---|---|---|
| 1 | **P1** | Seções escuras em sequência no celular (hero, sobre) cansam e dão sensação de apertado. Cravath e Sullivan alternam fundos suaves e usam filetes para separar. | Fazer a seção "Sobre" (ou ao menos o bloco dos três valores) em fundo claro `#F4EFE6` no celular e desktop, mantendo o hero escuro. Se o Maestro preferir manter o escuro, subir o respiro entre itens de valores: `padding-block: 32px` (hoje 24px) e `gap: 12px`. | Médio | Celular e desktop |
| 2 | **P1** | Texto de apoio cinza (`#A8A196`) sobre grafite em parágrafos longos fica sem hierarquia. | Primeiro parágrafo de cada seção escura em `#F2EDE4` (corpo principal), os seguintes em `#A8A196`. Limitar largura: `max-width: 34em` no mobile não é necessário, mas `max-width: 60ch` no desktop. | Pequeno | Ambos |
| 3 | **P1** | Botão flutuante do WhatsApp cobre conteúdo no fim de blocos e rodapé. | Reservar espaço: `main { padding-bottom: 88px }` no mobile e rodapé com `padding-bottom: 96px`. Opcional: esconder o botão enquanto o hero (com o botão grande) estiver na tela. | Pequeno | Celular |
| 4 | **P2** | Seções com pouca amarração de ritmo. Cravath numera as seções e recua o texto em relação ao título, criando uma coluna editorial. | Manter a numeração 01–03 já existente nas áreas e aplicar a mesma lógica a "Como funciona": numeral grande dourado (`font: 800 2.25rem Urbanist; color: #C0925B`) com um filete `1px solid #2E2A24` acima de cada passo. No desktop, texto recuado `margin-left: 96px` em relação ao título. | Médio | Desktop mais, celular menos |
| 5 | **P2** | Rótulos (eyebrows) no celular ficam pequenos (12 px) e muito espaçados, o que lembra muito o padrão genérico. Cravath e S&C usam caixa alta também, mas com 11–12 px e cor sóbria. | Manter 12 px, mas reduzir `letter-spacing` de `.3em` para `.22em` no celular (menos quebra de linha) e limitar a um rótulo por seção. Nada de rótulo em dourado e filete ao mesmo tempo se a seção já tem filete. | Pequeno | Celular |
| 6 | **P2** | Faltam sinais discretos de "documento real" (S&C mostra fotos pequenas e recortadas, listas com filetes). A foto do Rhayron ocupa a largura toda no celular. | Limitar a foto no celular: `aspect-ratio: 4/5; max-height: 70svh; object-fit: cover; object-position: center top`. Isso encurta o scroll e deixa o botão de contato mais perto. | Pequeno | Celular |
| 7 | **P2** | Microinteração do menu e da FAQ: já existem, mas as demais seções são estáticas e o 60fps sugere detalhes pequenos que dão acabamento sem chamar atenção. | (a) **Filete que cresce no hover** dos links "Ver áreas": `background-size: 0 1px → 100% 1px; transition: .25s` (já há algo parecido em `css/style.css:501`, replicar no link do rodapé e no menu). (b) **Revelação suave de 8 px** em cada bloco ao entrar na tela com `IntersectionObserver`, uma vez só, `opacity 0→1; translateY(8px→0); .4s`. Tudo dentro de `@media (prefers-reduced-motion: no-preference)`. | Pequeno a médio | Ambos |
| 8 | **P3** | Título do hero é bom, mas todos os H2 são Urbanist 800 e a página fica "dura". Cravath mostra o contraste de uma serifa leve. Atenção: o logo é sans geométrica. | **Não trocar a fonte.** Alternativa: manter Urbanist, mas usar peso **700 nos H2** e deixar o **800 só no H1 e nos numerais**. Ganha leveza sem criar segunda voz. | Pequeno | Ambos |
| 9 | **P3** | Foto de textura como no hero do Pinheiro Neto (folha, madeira) poderia dar profundidade a faixas escuras sem usar foto de banco com pessoas. | Só se o Rhayron tiver fotos próprias. Por enquanto, usar a marca d'água do "RK" que já existe (visível em `site500_b.png`) como textura única. **Não buscar foto de banco.** | Grande (depende de material) | Ambos |
| 10 | **P3** | Rodapé: S&C e Cravath fecham com filete, rótulos pequenos em caixa alta e links em lista simples. | Rodapé em duas colunas no desktop, uma no celular, com `border-top: 1px solid #2E2A24`, OAB e endereço em `#A8A196` 14 px, links `min-height: 44px` para toque. | Pequeno | Ambos |

### Sobre a tipografia (item pedido da fontinlogo)
- As marcas grandes que a galeria mostra usam **sans geométricas e grotescas** (Avant Garde, Myriad, Helvetica, Cereal), o que reforça a escolha **Urbanist + Inter**. Sites de escritórios (Cravath, S&C, Pinheiro Neto) usam serifa nos títulos, mas as logos deles também são serifadas.
- **Recomendação: manter Urbanist 800/700 nos títulos e Inter 400/500 no texto.** O logo do Klaiver é sans geométrica; uma serifa de título brigaria com ele. Se o cliente pedir um tom mais "tradicional", a única troca defensável seria Inter por **Source Serif 4** só em parágrafos longos de "Sobre", e mesmo assim não recomendo na primeira versão.
- Não consegui abrir as categorias Serif e Professional Services da fontinlogo; essa conclusão vem da home e da leitura dos escritórios.

### Microinterações (60fps.design) que servem
- Servem: filete que cresce no hover, seta que desliza 4 px no link, revelação de 8 px ao rolar, abertura suave da FAQ (altura com `grid-template-rows: 0fr → 1fr`), rotação de 45° do "+" da FAQ. Todas em CSS ou com JS mínimo e dentro de `prefers-reduced-motion: no-preference`.
- Não servem: carrossel de cartões, flip, shuffle, partículas, números contando, paralaxe, qualquer coisa de app com toque.

## 4. O que NÃO adotar

- **Fundo claro azul-marinho como o Cravath.** A identidade é **preta e dourada** (logo). Só copiamos a estrutura (filetes, numeração, recuo), nunca as cores.
- **Serifa nos títulos.** Conflita com o logo sans geométrico.
- **Carrossel de destaques e notícias** (Cravath, Pinheiro Neto). Site de uma página, sem publicações; e pede movimento automático.
- **Foto de fundo de página inteira** com cena de banco de imagem (folha, prédios, céu). Se houver textura, tem que ser do próprio escritório.
- **Fotos de sócios em grupo, cases, valores de operações, rankings**: violam as regras da OAB (promessa, comparação, captação) e não existem aqui.
- **Banner de cookies grande** (S&C, Pinheiro Neto): o site não usa cookies de rastreio; só criar se o Maestro/Verbo definir analytics.
- **Visual de galeria "de IA"**: gradientes roxos, brilho, vidro fosco, cartões flutuantes, ícones em todo bloco, tipografia gigante sem hierarquia (tendência forte em godly e landdding). Nada disso combina com um escritório trabalhista sóbrio.
- **Animações em toda a página** e qualquer movimento automático. Uma revelação suave por bloco, uma vez, basta.

## 5. Ordem sugerida
1. P1 (itens 1, 2, 3) numa rodada só: são mudanças de CSS, resolvem a queixa de "apertado" no celular.
2. P2 (4 a 7) em seguida.
3. P3 (8 a 10) só se sobrar tempo; o 9 depende de foto do cliente.

Nenhum arquivo do site foi alterado nesta tarefa. Arquivos novos: `docs/analise-referencias.md` e as capturas em `qa/tmp/refs/`.
