// Executa js/main.js com um DOM falso só para capturar o JSON-LD que ele monta,
// e confere se é JSON válido. Não altera o site.
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const raiz = path.resolve(__dirname, "..");
const codigo = fs.readFileSync(path.join(raiz, "js", "main.js"), "utf8");

let capturado = null;
const sandbox = {
  document: {
    querySelectorAll: () => [],
    querySelector: () => null,
    getElementById: () => null,
    createElement: () => ({}),
    head: { appendChild: (s) => { capturado = s; } },
  },
  window: {
    scrollY: 0,
    matchMedia: () => ({ addEventListener() {} }),
    addEventListener() {},
  },
  Date,
  encodeURIComponent,
};
try {
  vm.runInNewContext(codigo, sandbox);
} catch (e) {
  // erros depois de montar o JSON-LD (menu, cabeçalho) são esperados neste DOM falso
}

if (!capturado) {
  console.log("FALHA: o JSON-LD não foi criado.");
  process.exit(1);
}
console.log("type =", capturado.type);
let obj;
try {
  obj = JSON.parse(capturado.textContent);
  console.log("JSON válido: sim");
  console.log(JSON.stringify(obj, null, 2));
} catch (e) {
  console.log("JSON válido: NÃO —", e.message);
  process.exit(1);
}
const faltando = ["@context", "@type", "name"].filter((k) => !obj[k]);
if (faltando.length) console.log("Campos faltando:", faltando);
fs.writeFileSync(path.join(raiz, "qa", "jsonld-saida.json"), JSON.stringify(obj, null, 2), "utf8");
