# Rhayron Klaiver Advocacia

Site institucional da **Rhayron Klaiver Advocacia**. Trabalhista, Previdenciário (INSS) e Civil em João Pessoa – PB.

**No ar:** https://klaiver-advocacia.vercel.app

---

## Sobre o projeto

Site de uma página, sóbrio e direto. Foi feito para que o trabalhador entenda os seus direitos e fale com o escritório pelo WhatsApp em poucos toques.

- **Seções:** início, sobre o escritório, áreas de atuação, como funciona o atendimento, dúvidas frequentes e contato.
- **Identidade visual:** preto e dourado, tirados do logo do escritório. Títulos em Urbanist e textos em Inter.
- **Contato:** WhatsApp fixo na tela, com mensagem pronta para cada área, além de e-mail, endereço e horário.
- **Celular primeiro:** testado de 320 px (celular pequeno) a 1440 px (tela grande).
- **Acessibilidade:** navegação por teclado, contraste conferido e animações desligadas para quem ativou "reduzir movimento".
- **SEO:** dados estruturados `LegalService` (JSON-LD), Open Graph com imagem própria para a prévia no WhatsApp e endereço canônico.

## Conformidade com a OAB

O texto segue o **Código de Ética e Disciplina da OAB (arts. 39 a 47)** e o **Provimento 205/2021**:

- tom informativo, sem promessa de resultado, superlativos, preços ou "consulta grátis";
- sem depoimentos de clientes nem menção a casos;
- sem "especialista" e sem citar cargos;
- nome e número da OAB visíveis.

### Verificação jurídica

Todas as leis, artigos, prazos e requisitos citados no site (48 afirmações) foram conferidos **em fontes oficiais**: Planalto, gov.br/INSS, TST e OAB. O relatório completo, com links e trechos de lei, está em [`qa/verificacao-juridica.md`](qa/verificacao-juridica.md).

## Estrutura

```
index.html            o site (página única)
css/style.css         estilos
js/main.js            dados de contato (objeto SITE), menu, WhatsApp e animações
assets/               logo, foto, favicons e imagem de compartilhamento
docs/                 briefing, textos, identidade visual e estudos de referência
qa/                   relatórios de qualidade, revisão de texto e verificação jurídica
COMO-PUBLICAR.md      guia de edição e publicação
```

Não há etapa de build nem dependências: é HTML, CSS e JavaScript puros.

## Como editar

**Dados de contato** (telefone, e-mail, horário, endereço): edite o objeto `SITE` no topo de [`js/main.js`](js/main.js). Altere também o mesmo dado no `index.html`, em dois lugares:
- o texto de reserva, dentro dos elementos `data-site`;
- o bloco JSON-LD do `<head>`.

**Textos:** a versão de referência fica em [`docs/conteudo.md`](docs/conteudo.md). Toda mudança deve manter as regras da OAB acima.

**Para ver no computador:** abra o `index.html` no navegador. Não precisa de servidor.

## Publicação

O site é hospedado na **Vercel**. Cada atualização na branch `main` publica o site automaticamente.

O arquivo [`.vercelignore`](.vercelignore) garante que `docs/`, `qa/` e os arquivos `.md` fiquem só no GitHub e não sejam publicados no site.

Mais detalhes em [`COMO-PUBLICAR.md`](COMO-PUBLICAR.md).

---

© Rhayron Klaiver Advocacia · OAB/PB 34.764 · João Pessoa – PB
