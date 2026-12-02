# Correções, rodada 1 (decididas pelo Maestro em 02/12)

> Lista consolidada das três revisões: `qa/relatorio.md` (Lupa), `qa/revisao-visual.md` (Prisma) e `qa/revisao-texto.md` (Pena).
> **Só faça o que está nesta lista.** Os detalhes de cada item (linhas e valores sugeridos) estão no relatório de origem, indicado entre parênteses.
> Itens marcados como REJEITADO ou ADIADO **não** devem ser feitos.

## A. Robustez, SEO e dados
1. **Texto de reserva no HTML** (Lupa I-1, Pena M1). Escreva os valores reais do SITE dentro de cada elemento `data-site`: OAB, cidade, WhatsApp exibido, e-mail, horário e atendimento.
   - Os links também ganham `href` reais no HTML: wa.me com a mensagem codificada, mailto e o Instagram.
   - O JS continua preenchendo a partir do SITE.
   - No comentário do SITE, avise: "ao mudar um dado aqui, mude também o texto de reserva no index.html".
2. **JSON-LD estático no `<head>`** (Lupa I-2), com os mesmos dados. O JS atualiza esse bloco a partir do SITE em vez de criá-lo.
   - Inclua "Direito de Família" e "Direito das Sucessões" no `knowsAbout` (Pena B3).
   - Sem endereço enquanto ele estiver vazio.
3. **Imagem de compartilhamento** (Lupa I-3). Crie `assets/og-image.jpg` em 1200×630:
   - fundo `#0A0A0A` com a textura sutil;
   - `logo.svg` centralizado à esquerda;
   - abaixo, em Urbanist, "Advocacia Trabalhista, Previdenciária e Civil" e "OAB/PB 34.764 · João Pessoa – PB".

   Adicione as metas `og:image` (caminho relativo, por enquanto), `og:image:width`, `og:image:height` e `twitter:card`, com o comentário `<!-- TROCAR por URL absoluta quando houver domínio -->`.
4. **ADIADO:** `canonical` e `og:url` (Lupa A-4) dependem do domínio. Deixe só um comentário no `<head>` dizendo onde entram.
5. **Fallback do `matchMedia`** (Lupa A-5): use `addListener` quando `addEventListener` não existir.

## B. Texto (já atualizado no `docs/conteudo.md`)
6. **FAQ 1** (Lupa A-3): troque "Como o tempo corre contra o trabalhador, vale buscar orientação assim que possível." por **"Por isso, é importante conhecer esses prazos."**
7. **Título da FAQ** (Lupa A-2): o rótulo continua "Dúvidas frequentes" e o H2 passa a ser **"O que você precisa saber"**.
8. **Rótulo de "Como funciona":** passa a ser **"Passo a passo"**. O H2 continua "Como funciona o atendimento".

## C. Visual
9. **Hero no celular** (Prisma P1-1): a foto precisa aparecer na primeira tela de 390×844. Reduza a foto (por exemplo `width: min(62%, 280px)`), encurte as margens de `.hero__sub` e `.hero__id` e evite que o botão flutuante fique sobre o rosto.
10. **Sobre** (Prisma P1-2, P3-10): fundo Grafite `#161513` (o hero continua `#0A0A0A`), grade assimétrica 5fr/7fr e o monograma RK grande como marca d'água a 6–8%. **Não** repita a foto e **não** use numeral.
11. **Valores do Sobre** (Prisma P3-11): troque as 3 colunas iguais por uma lista vertical com filetes, com o título à esquerda e a frase à direita no desktop.
12. **Como funciona** (Prisma P1-3): sem caixas. Numerais de 64–72px em ouro, um filete horizontal ligando os passos no desktop (vertical no celular) e colunas 1.2fr 1fr 1fr.
13. **REJEITADO:** numerar os rótulos das seções (Prisma P2-4). Isso colidiria com os numerais 01/02/03 das áreas.
14. **Escala das áreas** (Prisma P2-5): os numerais de 02 e 03 sobem para cerca de 2.25rem e os títulos para cerca de 2rem. O 01 continua dominante.
15. **Botões das áreas** (Prisma P2-6): o botão continua só em Trabalhista. Previdenciário e Civil ganham um link de texto com seta, que também abre o WhatsApp com a mensagem da área.
16. **Quebra órfã** (Prisma P2-7): em `.hero__id`, cada trecho em `white-space: nowrap` ("OAB/PB 34.764" e "João Pessoa – PB").
17. **Header no desktop** (Prisma P2-8): logo com 44–48px de altura a partir de 1024px. **REJEITADO:** destaque do link ativo.
18. **Textura no rodapé** (Prisma P3-9): o mesmo ruído do hero.
19. **FAQ** (Prisma P3-12): sinal `+` e `–` em Bronze `#7A5628` com 20px, e `padding-block` de 24px nas perguntas.
20. **Espaço das seções** (Prisma P3-13): `padding-block: clamp(72px, 10vw, 128px)`.
21. **Botão flutuante** (Lupa A-1, Prisma P3-14): `right: 24px; bottom: 24px` no desktop. Dê ao rodapé e ao fim da última seção um espaço inferior extra do tamanho do botão, para ele não cobrir texto nem links. Confirme na captura `qa/lupa-390-dobra-faq.png`, refeita.

## D. Publicação (só anotar, não precisa fazer nada)
- A pasta `qa/` e o `docs/` **não** devem ser publicados. O Maestro cuida disso na entrega.

## Verificação
Refaça as capturas com o Edge headless em `qa/forja-r1-390.png` (via iframe, veja `qa/tmp/frame390.html`) e `qa/forja-r1-1440.png`, e faça também um recorte da primeira tela de 390×844 em `qa/forja-r1-390-dobra.png`. Olhe as imagens antes de reportar.
