# Site da Rhayron Klaiver Advocacia: como publicar e editar

## O que publicar
Publique **somente a pasta `publicar/`**. Ela contém o site pronto: `index.html`, `css/`, `js/` e `assets/`.
As outras pastas do projeto (`docs/`, `qa/`, `.maestri/`) são material interno de trabalho e **não** devem ir para o ar.

## Publicado
- **No ar em:** https://klaiver-advocacia.vercel.app (Vercel, projeto `klaiver-advocacia`, publicado em 02/12/2026).
- **Código no GitHub:** https://github.com/rhonnyesoaress/klaiver-advocacia (público). A Vercel está ligada ao repositório: **cada envio (push) para a branch `main` publica o site sozinho**. Para atualizar, edite os arquivos da raiz (`index.html`, `css/`, `js/`, `assets/`), faça o commit e o push, ou peça ao Claude.
- O `.vercelignore` impede que `docs/`, `qa/` e os arquivos `.md` sejam publicados. Eles ficam só no GitHub.
- **Endereço de teste** (comparações): https://klaiver-advocacia-v2.vercel.app. É publicado à mão a partir da pasta local `publicar-v2/` (que não vai para o GitHub), com `npx vercel@latest deploy ./publicar-v2 --prod --yes --project klaiver-advocacia-v2`.
- **Atenção:** o plano gratuito da Vercel (Hobby) é para uso pessoal e não comercial. Para um escritório, a regra da Vercel pede o plano Pro.
- O `og:image`, o `canonical`, o `og:url` e o `SITE.url` já apontam para o endereço da Vercel. Se mudar para domínio próprio, troque os quatro.

## Outras opções de publicação gratuita
- **Netlify Drop** (o mais simples): abra https://app.netlify.com/drop e arraste a pasta `publicar/`. O site entra no ar na hora, com um endereço `*.netlify.app`. Depois dá para ligar um domínio próprio.
- **Vercel** ou **GitHub Pages**: também gratuitos, com a mesma pasta.
- **Domínio próprio** (por exemplo, `klaiveradvocacia.com.br`): registre no Registro.br e aponte para o serviço escolhido.

## Se passar para um domínio próprio (peça ao Claude)
Troque o endereço `https://klaiver-advocacia.vercel.app` pelo novo domínio em quatro lugares: `og:image`, `canonical` e `og:url` (no `<head>` do `index.html`) e `SITE.url` (em `js/main.js`). Depois, republique.

## Para mudar algum dado (telefone, e-mail, horário, endereço)
Os dados ficam em dois lugares, que precisam ser iguais:
1. no objeto `SITE`, no topo de `js/main.js`;
2. no texto de reserva do `index.html` (o mesmo valor dentro dos elementos `data-site`) e no bloco JSON-LD do `<head>`.

O endereço (`SITE.endereco` e `SITE.cep`) foi preenchido em 02/12/2026. Se o escritório mudar de endereço, peça ao Claude: ele atualiza o `js/main.js`, o texto de reserva e o JSON-LD do `index.html` e a pasta `publicar/`.

## Regras da OAB
O texto foi escrito e revisado conforme o Código de Ética e Disciplina da OAB e o Provimento 205/2021:
- sem promessa de resultado, preço, gratuidade ou "especialista";
- sem citar cargos;
- com nome e OAB visíveis.

Ao editar textos, mantenha essas regras.
