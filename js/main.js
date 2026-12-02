/* ==========================================================================
   Rhayron Klaiver Advocacia — js/main.js
   ========================================================================== */

/* --------------------------------------------------------------------------
   CONFIGURAÇÃO DO SITE
   Para trocar um dado de contato, edite SOMENTE o valor entre aspas.
   Não apague as aspas, as vírgulas no fim das linhas nem as chaves { }.
   Se deixar um campo vazio (""), a linha correspondente some do site.

   ATENÇÃO: ao mudar um dado aqui, mude também o texto de reserva no index.html
   (o texto que aparece se o JavaScript não rodar, os links de WhatsApp, e-mail e
   Instagram e o bloco de dados estruturados "application/ld+json" no começo do arquivo).
   -------------------------------------------------------------------------- */
const SITE = {
  // Número do WhatsApp só com dígitos: 55 (Brasil) + DDD + número. Sem +, espaços ou traços.
  whatsapp: "5583998093166",

  // Como o número aparece escrito na tela, para leitura.
  whatsappExibicao: "(83) 99809-3166",

  // E-mail de contato. Vira um link que abre o programa de e-mail.
  email: "rklaiver.adv@gmail.com",

  // Número da inscrição na OAB. Aparece no início do site e no rodapé.
  oab: "OAB/PB 34.764",

  // Cidade e estado. Use o formato "Cidade – UF".
  cidade: "João Pessoa – PB",

  // Dias e horas de atendimento, escritos do jeito que devem aparecer.
  horario: "Segunda a sexta, das 8h às 17h",

  // Forma de atendimento (ex.: "Presencial e online").
  atendimento: "Presencial e online",

  // Endereço (rua, número e bairro). A cidade vem do campo "cidade" acima.
  // Se ficar vazio (""), a linha de endereço some do site.
  endereco: "Rua Hildebrando Tourinho, 141 – Miramar",

  // CEP do escritório, no formato 00000-000.
  cep: "58032-080",

  // Endereço do Instagram do escritório (link completo).
  instagram: "https://www.instagram.com/klaiver.advocacia/",

  // Endereço do site publicado, sem barra no fim. Se mudar (domínio próprio), troque também
  // o canonical, o og:url e o og:image no <head> do index.html.
  url: "https://klaiver-advocacia.vercel.app",

  // Mensagens que já aparecem escritas quando a pessoa abre o WhatsApp.
  // Cada chave corresponde a um botão do site. Pode editar o texto entre aspas.
  mensagens: {
    // Botão do início, do contato e botão flutuante.
    geral: "Olá! Vim pelo site da Rhayron Klaiver Advocacia e gostaria de agendar um atendimento.",
    // Botão da área Trabalhista.
    trabalhista: "Olá! Vim pelo site e gostaria de orientação sobre uma questão trabalhista.",
    // Botão da área Previdenciária.
    previdenciario: "Olá! Vim pelo site e gostaria de orientação sobre um benefício do INSS.",
    // Botão da área Civil.
    civil: "Olá! Vim pelo site e gostaria de orientação sobre uma questão na área cível."
  }
};

/* ==========================================================================
   A PARTIR DAQUI É O FUNCIONAMENTO DO SITE. Não é preciso editar.
   ========================================================================== */
(function () {
  "use strict";

  var NOME = "Rhayron Klaiver Advocacia";

  /* Valores derivados do SITE */
  var instagramUsuario = "";
  if (SITE.instagram) {
    var m = SITE.instagram.replace(/\/+$/, "").split("/").pop();
    instagramUsuario = m ? "@" + m : "";
  }
  // Duas linhas: rua e bairro / cidade e CEP (os espaços "duros" evitam quebras feias)
  var enderecoCompleto = [
    (SITE.endereco || "").replace(/ – /g, " – "),
    [SITE.cidade, SITE.cep ? "CEP " + SITE.cep : ""].filter(Boolean).join(" · ")
  ].join("\n");
  if (!SITE.endereco) enderecoCompleto = ""; // sem endereço, a linha inteira some

  var valores = {
    whatsapp: SITE.whatsapp,
    whatsappExibicao: SITE.whatsappExibicao,
    email: SITE.email,
    oab: SITE.oab,
    cidade: SITE.cidade,
    horario: SITE.horario,
    atendimento: SITE.atendimento,
    endereco: SITE.endereco,
    enderecoCompleto: enderecoCompleto,
    instagram: SITE.instagram,
    instagramUsuario: instagramUsuario
  };

  /* Texto: <span data-site="oab"></span> */
  document.querySelectorAll("[data-site]").forEach(function (el) {
    var v = valores[el.getAttribute("data-site")];
    if (v) el.textContent = v;
  });

  /* Esconde linhas cujo dado está vazio: <li data-site-show="enderecoCompleto"> */
  document.querySelectorAll("[data-site-show]").forEach(function (el) {
    if (!valores[el.getAttribute("data-site-show")]) el.hidden = true;
  });

  /* Links do WhatsApp: <a data-wa="trabalhista"> */
  function linkWhatsApp(chave) {
    var texto = SITE.mensagens[chave] || SITE.mensagens.geral;
    return "https://wa.me/" + SITE.whatsapp + "?text=" + encodeURIComponent(texto);
  }
  document.querySelectorAll("[data-wa]").forEach(function (el) {
    el.href = linkWhatsApp(el.getAttribute("data-wa"));
  });

  /* E-mail: <a data-mailto> */
  document.querySelectorAll("[data-mailto]").forEach(function (el) {
    if (SITE.email) el.href = "mailto:" + SITE.email;
  });

  /* Instagram: <a data-instagram> */
  document.querySelectorAll("[data-instagram]").forEach(function (el) {
    if (SITE.instagram) el.href = SITE.instagram;
    else el.hidden = true;
  });

  /* Google Maps: <a data-maps> abre o endereço do escritório */
  var linkMapa = SITE.endereco
    ? "https://www.google.com/maps/search/?api=1&query=" +
      encodeURIComponent([SITE.endereco.replace(/ – /g, " - "), SITE.cidade.replace(/ – /g, " - "), SITE.cep].filter(Boolean).join(", "))
    : "";
  document.querySelectorAll("[data-maps]").forEach(function (el) {
    if (linkMapa) el.href = linkMapa;
    else el.hidden = true;
  });

  /* Ano do rodapé */
  document.querySelectorAll("[data-ano]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* JSON-LD (LegalService), montado a partir do SITE; campos vazios ficam de fora */
  (function montarJsonLd() {
    var partes = (SITE.cidade || "").split(/\s*[–-]\s*/);
    var ld = {
      "@context": "https://schema.org",
      "@type": "LegalService",
      name: NOME,
      description:
        "Advocacia na Paraíba com atuação em Direito Trabalhista, Previdenciário (INSS) e Civil.",
      areaServed: "Paraíba, Brasil",
      knowsAbout: [
        "Direito Trabalhista", "Direito Previdenciário", "Direito Civil",
        "Direito de Família", "Direito das Sucessões"
      ]
    };
    if (SITE.whatsapp) ld.telephone = "+" + SITE.whatsapp;
    if (SITE.email) ld.email = SITE.email;
    if (SITE.instagram) ld.sameAs = [SITE.instagram];
    if (linkMapa) ld.hasMap = linkMapa;
    if (SITE.url) {
      ld.url = SITE.url + "/";
      ld.image = SITE.url + "/assets/og-image.jpg";
    }
    var end = { "@type": "PostalAddress", addressCountry: "BR" };
    if (SITE.endereco) end.streetAddress = SITE.endereco;
    if (SITE.cep) end.postalCode = SITE.cep;
    if (partes[0]) end.addressLocality = partes[0];
    if (partes[1]) end.addressRegion = partes[1];
    if (end.addressLocality || end.streetAddress) ld.address = end;
    var s = document.getElementById("jsonld");
    if (!s) {
      s = document.createElement("script");
      s.type = "application/ld+json";
      s.id = "jsonld";
      document.head.appendChild(s);
    }
    s.textContent = JSON.stringify(ld);
  })();

  /* Menu mobile */
  var botao = document.getElementById("menu-botao");
  var menu = document.getElementById("menu");
  var header = document.querySelector(".topo");

  function menuAberto() {
    return botao.getAttribute("aria-expanded") === "true";
  }
  function definirMenu(abrir) {
    botao.setAttribute("aria-expanded", String(abrir));
    botao.setAttribute("aria-label", abrir ? "Fechar menu" : "Abrir menu");
    header.classList.toggle("menu-aberto", abrir);
  }
  if (botao && menu) {
    botao.addEventListener("click", function () {
      definirMenu(!menuAberto());
    });
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        definirMenu(false);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menuAberto()) {
        definirMenu(false);
        botao.focus();
      }
    });
    var mq = window.matchMedia("(min-width: 900px)");
    var aoMudarTela = function (e) {
      if (e.matches) definirMenu(false);
    };
    if (mq.addEventListener) mq.addEventListener("change", aoMudarTela);
    else if (mq.addListener) mq.addListener(aoMudarTela); // Safari antigo
  }

  /* Sombra de linha no cabeçalho depois de rolar */
  function aoRolar() {
    header.classList.toggle("rolou", window.scrollY > 8);
  }
  window.addEventListener("scroll", aoRolar, { passive: true });
  aoRolar();

  if ("IntersectionObserver" in window) {
    /* Revelação suave dos blocos ao rolar, uma vez só; desligada com "reduzir movimento" */
    var calmo = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!calmo) {
      var blocos = document.querySelectorAll(
        ".secao__cab, .sobre__corpo, .valores li, .area, .passos li, .faq details, .contato__texto, .canais > div"
      );
      var revelador = new IntersectionObserver(function (entradas) {
        entradas.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("visivel");
            revelador.unobserve(e.target);
          }
        });
      }, { rootMargin: "0px 0px -6% 0px" });
      blocos.forEach(function (el) {
        el.classList.add("revelar");
        revelador.observe(el);
      });
    }
  }
})();
