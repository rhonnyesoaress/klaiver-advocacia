# Revisão do texto implementado · Tarefa 2

> **Autor:** Pena (Redator Jurídico) · **Data:** 02/12/2026
> **Comparado:** `index.html` (texto visível, `alt`, `aria-label`, meta tags) e `js/main.js` (objeto `SITE`, mensagens de WhatsApp, JSON-LD) × `docs/conteudo.md` × `docs/BRIEFING.md`.
> **Método:** leitura linha a linha e conferência automática de cada frase do `conteudo.md` (seções 2 a 9) contra o texto do HTML.

## Resumo

| Gravidade | Qtd. |
|---|---|
| Alta (violação da OAB, dado errado, `[CONFIRMAR]` publicado) | **0** |
| Média | **1** |
| Baixa | **3** |

- **Violações da OAB:** nenhuma. Não há promessa de resultado, superlativo, "especialista", preço ou gratuidade, depoimento, cargo ou função, nem urgência apelativa. O aviso do rodapé está completo.
- **`[CONFIRMAR]` ou nota interna publicada:** nenhum. O endereço está vazio em `SITE.endereco` e a linha fica escondida, como deve ser.
- **Dados do briefing:** WhatsApp `5583998093166` / `(83) 99809-3166`, e-mail `rhayron10@gmail.com`, `OAB/PB 34.764`, `João Pessoa – PB`, `Segunda a sexta, das 8h às 17h` e `Presencial e online` estão todos corretos.
- **Português:** nenhum erro encontrado.
- **Fidelidade ao `conteudo.md`:** todos os textos das seções Hero, Sobre, Áreas (com Família e Sucessões), Como funciona (com presencial e online), FAQ, Contato e Rodapé batem palavra por palavra. As 4 mensagens de WhatsApp, o title (58 caracteres), a meta description (152) e o Open Graph também batem.

---

## Média

### M1. Nome + OAB dependem do JavaScript para aparecer

- **Onde:** `index.html`, linha 61 (hero) e linha 298 (rodapé). Também a linha 282 (canal "Atendimento").
- **Trecho atual:**
  ```html
  Rhayron Klaiver · Advogado · <span data-site="oab"></span><span data-site-show="cidade"> · <span data-site="cidade"></span></span>
  ```
- **Problema:** os `<span>` estão vazios no HTML e só são preenchidos pelo `main.js`. Se o JS falhar ou não rodar (leitores de prévia de link, alguns buscadores, navegação com JS bloqueado), a linha aparece como **"Rhayron Klaiver · Advogado · "**, sem o número da OAB. A regra do briefing exige nome **e** número da OAB visíveis. Não é uma violação hoje, mas a conformidade fica dependendo do script.
- **Correção exata (linhas 61 e 298):** trocar os spans vazios por spans com o texto de reserva. O `main.js` continua sobrescrevendo, porque `if (v) el.textContent = v;` só troca quando há valor.
  ```html
  Rhayron Klaiver · Advogado · <span data-site="oab">OAB/PB 34.764</span><span data-site-show="cidade"> · <span data-site="cidade">João Pessoa – PB</span></span>
  ```
- **Linha 282, mesma ideia:**
  ```html
  <dd><span data-site="atendimento">Presencial e online</span><span data-site-show="cidade"> · <span data-site="cidade">João Pessoa – PB</span></span></dd>
  ```
- **Dono:** Forja.

---

## Baixa

### B1. Linha de identificação do hero tem a cidade, e o `conteudo.md` não tinha

- **Onde:** `index.html`, linha 61.
- **Atual:** `Rhayron Klaiver · Advogado · OAB/PB 34.764 · João Pessoa – PB`
- **`conteudo.md` (seção 3):** `Rhayron Klaiver · Advogado · {SITE.oab}`
- **Decisão:** **manter como está no site.** A cidade é um dado confirmado no briefing e deixa o hero igual ao rodapé. O `conteudo.md` foi atualizado para: `Rhayron Klaiver · Advogado · {SITE.oab} · {SITE.cidade}`.
- **Dono:** nenhuma ação da Forja.

### B2. Canal "Atendimento" no contato não estava no `conteudo.md`

- **Onde:** `index.html`, linhas 280 a 283.
- **Atual:** `Atendimento` → `Presencial e online · João Pessoa – PB`
- **Decisão:** **manter.** O texto é fiel ao briefing (decisão 6) e é sóbrio. O `conteudo.md` (seção 8) foi atualizado com o rótulo **Atendimento** → `{SITE.atendimento} · {SITE.cidade}`.
- **Dono:** nenhuma ação da Forja.

### B3. JSON-LD não cita Família e Sucessões

- **Onde:** `js/main.js`, linha 131.
- **Atual:**
  ```js
  knowsAbout: ["Direito Trabalhista", "Direito Previdenciário", "Direito Civil"]
  ```
- **Problema:** o card Civil agora inclui Família e Sucessões (briefing, decisão 2), mas os dados estruturados não mostram isso para os buscadores. Não aparece na tela, por isso a gravidade é baixa.
- **Correção exata:**
  ```js
  knowsAbout: ["Direito Trabalhista", "Direito Previdenciário", "Direito Civil", "Direito de Família", "Direito das Sucessões"]
  ```
- **Dono:** Forja.

> O `description` do JSON-LD ("Advocacia na Paraíba com atuação em Direito Trabalhista, Previdenciário (INSS) e Civil.") está correto e pode ficar como está. A meta description e o `og:description` também ficam como estão: Família e Sucessões estão dentro de "Civil", e incluir os termos estouraria o limite de 155 caracteres.

---

## Fora do escopo de texto (só para registro, sem contar na tabela)

Não são problemas de redação. Ficam anotados para a Forja e a Lupa decidirem:

1. **Links de WhatsApp sem JS:** todos usam `href="#contato"` com `target="_blank"`. Sem JS, o clique abre uma nova aba da própria página. Uma reserva seria `href="https://wa.me/5583998093166"`. O mesmo vale para o Instagram (`https://www.instagram.com/klaiver.advocacia/`) e o e-mail (`mailto:rhayron10@gmail.com`).
2. **Open Graph:** não há `og:image` nem `og:url`. Sem eles, a prévia do link no WhatsApp sai sem imagem.
3. **Publicação:** a pasta `qa/`, que inclui `qa/tmp/` com HTMLs de teste e fontes, não deve ir para o servidor junto com o site.

---

## Verificação de conformidade com a OAB (texto implementado)

- [x] Tom informativo, sóbrio e discreto.
- [x] Nome e OAB visíveis no hero e no rodapé (com JS; veja M1 para a versão sem JS).
- [x] Sem promessa de resultado. A FAQ usa "em regra", "pode ter", "podem ser devidos" e "depende".
- [x] Sem superlativos e sem "especialista" (busca por termos proibidos: zero ocorrências).
- [x] Sem preço, gratuidade ou desconto. Honorários aparecem só como "combinados em contrato escrito".
- [x] Sem depoimentos, clientes ou casos.
- [x] Sem cargos ou funções (CED, art. 44, §2º).
- [x] Sem urgência apelativa.
- [x] Nenhum fato inventado. Formação e ano de inscrição não foram publicados.
- [x] Aviso do rodapé completo (caráter informativo, não substitui consulta, CED e Provimento nº 205/2021).
- [x] Mensagens de WhatsApp neutras, iguais ao `conteudo.md`.
- [x] Nenhum `[CONFIRMAR]`, `[ENDEREÇO]` ou valor provisório (`00.000`, `90000`, `exemplo`) no HTML ou no JS.
- [x] Base legal da FAQ conferida: CF, art. 7º, XXIX; CLT, arts. 2º, 3º, 11 e 477, §6º; Decreto nº 3.048/1999, art. 305, §1º; Lei nº 8.742/1993, art. 20.

## Alterações feitas no `docs/conteudo.md` (arquivo do Pena)

Só para refletir o que já foi decidido, sem mudar texto aprovado:
- Hero: linha de identificação com `{SITE.cidade}` (B1).
- Contato: rótulo **Atendimento** acrescentado (B2). Exemplo do WhatsApp trocado para `(83) 99809-3166`.
- Notas desatualizadas corrigidas: valores provisórios do topo, cidade e foto já confirmadas, e o checklist (item 11 e item "Pendente de revisão", agora marcado).
