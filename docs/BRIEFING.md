# Briefing: site da Rhayron Klaiver Advocacia

> **Este arquivo é a fonte única de verdade do projeto.** Depois de cada `/clear`, leia este arquivo antes de qualquer coisa.
> Só o Maestro edita este briefing. Se você descobrir algo que mude uma decisão, avise o Maestro.

**Pasta do projeto:** `C:\Users\rhonn\Projetos\site-klaiver-advocacia`

## Cliente
- **Rhayron Klaiver**, advogado na Paraíba (PB). Escritório: **Rhayron Klaiver Advocacia**.
- Instagram do escritório (é a **fonte da identidade visual**): https://www.instagram.com/klaiver.advocacia/
  - Bio: "Trabalhista | Civil | Previdenciário" · "Defesa dos seus direitos com compromisso" · "Fale conosco"
  - Destaques: Trabalho, Quem somos, Contato, Funcionamento, Localização
- Instagram pessoal: https://www.instagram.com/rhayron_klaiver/ (bio: "Você trabalhador" · "Rhayron Klaiver | Advogado")
  - Use só como referência de tom e para a foto. Veja a regra sobre cargos abaixo.

## Decisões do projeto (já aprovadas pelo usuário)
1. **Site de página única**, em HTML, CSS e JS puros, estático, sem framework e sem build. Pensado primeiro para o celular.
2. **Áreas de atuação:** Trabalhista (em destaque, porque o público principal é o trabalhador), Previdenciário (INSS) e Civil. **Civil inclui Família e Sucessões** (confirmado pelo usuário).
3. **Identidade visual:** seguir a do logo e do Instagram @klaiver.advocacia.
   - **A marca é PRETO e DOURADO metálico.**
   - **Tipografia principal: sans geométrica bold** (a do "Rhayron Klaiver" no logo), com "ADVOCACIA" em caixa alta espaçada.
   - Isso substitui a base antiga (azul-marinho e serifa). Os detalhes, como hex e fontes, ficam em `docs/identidade-visual.md`, escrito pelo Prisma.
   - **Arquivos originais do usuário: NUNCA sobrescrever.**
     - `assets/logo-original.png`: monograma RK e texto em dourado sobre fundo preto texturizado.
     - `assets/foto-original.png`: foto profissional, 652×842, terno azul-marinho sobre fundo escuro.
4. **Contato:** botão flutuante de WhatsApp em todas as telas. Na seção de contato, também e-mail e endereço.
5. **Seções:** Início (hero) · Sobre · Áreas de atuação · Como funciona o atendimento · Dúvidas frequentes · Contato · Rodapé.
6. **Dados de contato:** todos ficam num único objeto de configuração no topo do JS (`const SITE = {...}`).
   - **Já informados pelo usuário (são REAIS, use exatamente assim):**
     - WhatsApp: `5583998093166`, exibido como `(83) 99809-3166`
     - e-mail: `rklaiver.adv@gmail.com`
     - horário: `Segunda a sexta, das 8h às 17h`
     - atendimento: **presencial e online**
     - OAB: `OAB/PB 34.764`
     - cidade: `João Pessoa – PB`
   - **Endereço** (recebido em 02/12): `Rua Hildebrando Tourinho, 141 – Miramar, João Pessoa – PB, CEP 58032-080` (campos `SITE.endereco` e `SITE.cep`).
   - **Nunca invente dados reais.**

7. **Fugir do visual genérico de site feito por IA** (pedido do usuário, 02/12).
   - **Evitar:**
     - hero centralizado seguido de três cards idênticos com ícone;
     - gradientes roxos ou azuis e manchas desfocadas;
     - glassmorphism e sombras grandes e difusas em tudo;
     - emojis ou ícones genéricos em todo bloco;
     - fotos de banco de imagem (martelo, balança, aperto de mãos);
     - cantos muito arredondados e botões em pílula para tudo;
     - animações em todo elemento ao rolar.
   - **Preferir:**
     - tipografia editorial (serifa grande nos títulos, hierarquia forte e espaço em branco generoso);
     - grade assimétrica (texto e imagem com pesos diferentes, alinhamento à esquerda);
     - linhas finas e numeração de seções (01, 02, 03) como ornamento;
     - foto real do Rhayron, nunca foto de banco;
     - poucos ícones, e quando houver, finos e consistentes;
     - movimento contido, com uma microinteração por componente no máximo (hover dos botões, abrir a FAQ, o menu) e respeito a `prefers-reduced-motion`.
   - **Referências enviadas pelo usuário** (galerias de design, para ver com navegador):
     - land-book.com
     - landdding.com (categorias Institutional, Corporate e Finance)
     - recent.design (filtro Web)
     - godly.website
     - fontinlogo.com (categoria Serif e setor Professional Services)
     - 60fps.design (só para microinterações)

## Regras da OAB (obrigatórias)
O texto segue o Código de Ética e Disciplina da OAB (arts. 39 a 47) e o Provimento 205/2021.
- Tom **informativo, sóbrio e discreto**. O **nome e o número da OAB** ficam visíveis (hero ou rodapé).
- **Proibido:**
  - prometer resultados ("ganhe sua causa", "garantido");
  - superlativos ("o melhor", "líder");
  - usar "especialista" sem título de especialização (diga "atuação em");
  - preços, gratuidade, "consulta grátis" ou descontos;
  - depoimentos e menção a clientes ou casos;
  - ostentação;
  - urgência apelativa ("corra", "últimas vagas").
- **Proibido mencionar cargos ou funções, atuais ou passados** (art. 44, §2º do CED). Nada de "Assessor Jurídico do Governo da Paraíba", "Ex-Presidente do NAE OAB/PB", "CEO".
- **Não invente fatos** sobre o Rhayron (formação, anos de experiência, número de casos). O que não estiver neste briefing vira o marcador `[CONFIRMAR: ...]`.
- O rodapé leva um aviso: o conteúdo é informativo e não substitui uma consulta, em conformidade com o CED e o Provimento 205/2021.

## Arquivos e quem é dono de cada um
| Arquivo | Dono | Conteúdo |
|---|---|---|
| `docs/BRIEFING.md` | Maestro | este briefing |
| `docs/identidade-visual.md` | Prisma | paleta (hex), fontes (Google Fonts), estilo, uso do logo, referências |
| `assets/` | Prisma (logo e foto) e Forja (ícones) | logo (de preferência SVG ou PNG transparente), foto, favicon |
| `docs/conteudo.md` | Pena | todo o texto do site, seção por seção, pronto para colar |
| `index.html`, `css/style.css`, `js/main.js` | Forja | o site |
| `qa/relatorio.md` e `qa/*.png` | Lupa | relatório de QA e capturas de tela |

## Regras operacionais (para não travar com o usuário fora)
- Arquivos temporários, renders e testes: **sempre dentro do projeto**, em `qa/tmp/`. Ler ou gravar fora das pastas de trabalho (por exemplo `%TEMP%`) abre um pedido de permissão e o agente fica parado.
- Para ver uma imagem que você gerou, salve em `qa/` ou `qa/tmp/` e leia de lá.

## Status
O status ao vivo fica na nota **"Quadro do Projeto"** no canvas do Maestri, mantida pelo Maestro.
