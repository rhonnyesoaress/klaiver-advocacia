#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoria automatizada do site (Lupa, QA).
Uso: python qa/checar.py   (rodar a partir da raiz do projeto ou de qualquer lugar)
Não altera nada do site: só lê index.html, css/style.css e js/main.js.
"""
import os, re, sys, json
from html.parser import HTMLParser
from urllib.parse import quote

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(RAIZ)
sys.stdout.reconfigure(encoding="utf-8")

def ler(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

HTML = ler("index.html")
CSS = ler("css/style.css")
JS = ler("js/main.js")

problemas = []  # (severidade, onde, texto)
def achar(sev, onde, txt):
    problemas.append((sev, onde, txt))

# ---------------------------------------------------------------- 1. HTML
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}

class Auditor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha = []
        self.ids = []
        self.headings = []
        self.imgs_sem_alt = []
        self.hrefs_ancora = []
        self.refs_arquivo = []
        self.aria_refs = []  # (attr, valor, linha)
        self.erros_pilha = []
        self.textos = []    # texto visível estático
        self.linha = 1
        self.em_script = False
        self.em_style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        pos = self.getpos()[0]
        if tag == "script": self.em_script = True
        if tag == "style": self.em_style = True
        if "id" in a: self.ids.append((a["id"], pos))
        if tag in ("h1","h2","h3","h4","h5","h6"):
            self.headings.append((int(tag[1]), pos))
        if tag == "img" and "alt" not in a:
            self.imgs_sem_alt.append(pos)
        if tag in ("a",) and a.get("href","").startswith("#") and a["href"] != "#":
            self.hrefs_ancora.append((a["href"][1:], pos, a.get("class","")))
        for atr in ("src", "href"):
            v = a.get(atr)
            if v and tag in ("link","img","script","source","a") and not re.match(r"^(https?:|mailto:|#|data:|tel:)", v):
                if not (tag == "link" and "fonts.googleapis" in v):
                    self.refs_arquivo.append((v, pos))
        for atr in ("aria-labelledby", "aria-controls"):
            if atr in a: self.aria_refs.append((atr, a[atr], pos))
        if tag not in VOID:
            self.pilha.append((tag, pos))

    def handle_endtag(self, tag):
        if tag == "script": self.em_script = False
        if tag == "style": self.em_style = False
        if tag in VOID: return
        pos = self.getpos()[0]
        if self.pilha and self.pilha[-1][0] == tag:
            self.pilha.pop()
        else:
            # procura o mais recente aberto
            achou = False
            for i in range(len(self.pilha)-1, -1, -1):
                if self.pilha[i][0] == tag:
                    self.erros_pilha.append(f"</{tag}> na linha {pos} fecha <{self.pilha[i][0]}> aberto na linha {self.pilha[i][1]} (tags abertas no meio: {[t for t,_ in self.pilha[i+1:]]})")
                    del self.pilha[i:]
                    achou = True
                    break
            if not achou:
                self.erros_pilha.append(f"</{tag}> sem abertura, linha {pos}")

    def handle_data(self, data):
        if not self.em_script and not self.em_style and data.strip():
            self.textos.append(data.strip())

au = Auditor()
au.feed(HTML)
for t, p in au.pilha:
    au.erros_pilha.append(f"<{t}> aberto na linha {p} nunca fechado")

for e in au.erros_pilha:
    achar("bloqueante", "index.html", "HTML: " + e)

# ids únicos
vistos = {}
for i, p in au.ids:
    vistos.setdefault(i, []).append(p)
for i, ps in vistos.items():
    if len(ps) > 1:
        achar("bloqueante", "index.html", f"id duplicado '{i}' nas linhas {ps}")
ids_set = set(vistos)

# h1 único e ordem dos headings
h1s = [p for l, p in au.headings if l == 1]
if len(h1s) != 1:
    achar("bloqueante", "index.html", f"deve haver um único h1; há {len(h1s)}")
anterior = 0
for nivel, p in au.headings:
    if anterior and nivel > anterior + 1:
        achar("importante", f"index.html linha {p}", f"heading pula de h{anterior} para h{nivel}")
    anterior = nivel

# imagens sem alt
for p in au.imgs_sem_alt:
    achar("bloqueante", f"index.html linha {p}", "img sem atributo alt")

# âncoras e aria
for alvo, p, cls in au.hrefs_ancora:
    if alvo not in ids_set:
        achar("bloqueante", f"index.html linha {p}", f"âncora #{alvo} sem elemento com esse id")
for atr, val, p in au.aria_refs:
    for v in val.split():
        if v not in ids_set:
            achar("importante", f"index.html linha {p}", f"{atr}=\"{v}\" aponta para id inexistente")

# arquivos referenciados
for ref, p in au.refs_arquivo:
    caminho = ref.split("?")[0]
    if not os.path.exists(caminho):
        achar("bloqueante", f"index.html linha {p}", f"arquivo não encontrado: {ref}")

# ---------------------------------------------------------------- 2. LINKS (menu e wa.me gerados pelo JS)
menu_ids = re.findall(r'<a href="#([a-z-]+)">', HTML)
print("Âncoras do menu:", menu_ids)
for m in menu_ids:
    if m not in ids_set:
        achar("bloqueante", "index.html menu", f"âncora do menu #{m} sem seção")

SITE_BLOCO = JS[JS.index("const SITE"):JS.index("};", JS.index("const SITE")) + 2]
def campo(nome):
    m = re.search(rf'^\s*{nome}:\s*"([^"]*)"', SITE_BLOCO, re.M)
    return m.group(1) if m else None
wa_num = campo("whatsapp")
wa_exib = campo("whatsappExibicao")
email = campo("email")
oab = campo("oab")
cidade = campo("cidade")
horario = campo("horario")
atend = campo("atendimento")
insta = campo("instagram")
print("Dados em main.js:", dict(whatsapp=wa_num, exibicao=wa_exib, email=email, oab=oab, cidade=cidade, horario=horario, atendimento=atend, instagram=insta))

# conferência com o briefing (valores reais do docs/BRIEFING.md)
BRIEF = dict(whatsapp="5583998093166", whatsappExibicao="(83) 99809-3166", email="rhayron10@gmail.com",
             oab="OAB/PB 34.764", cidade="João Pessoa – PB", horario="Segunda a sexta, das 8h às 17h",
             atendimento="Presencial e online", instagram="https://www.instagram.com/klaiver.advocacia/")
mapa = dict(whatsapp=wa_num, whatsappExibicao=wa_exib, email=email, oab=oab, cidade=cidade,
            horario=horario, atendimento=atend, instagram=insta)
for k, v in BRIEF.items():
    if mapa[k] != v:
        achar("bloqueante", "js/main.js SITE", f"{k} = '{mapa[k]}' difere do briefing '{v}'")

# mensagens e links wa.me (como o JS monta)
msgs = dict(re.findall(r'^\s*(geral|trabalhista|previdenciario|civil):\s*"([^"]*)"', SITE_BLOCO, re.M))
wa_links = {}
for chave, txt in msgs.items():
    wa_links[chave] = f"https://wa.me/{wa_num}?text={quote(txt, safe=chr(45)+'_.!~*()'+chr(39))}"
    print(f"wa.me [{chave}]:", wa_links[chave])
if not re.fullmatch(r"55\d{10,11}", wa_num or ""):
    achar("bloqueante", "js/main.js", f"número do WhatsApp com formato inválido: {wa_num}")
usados = set(re.findall(r'data-wa="([a-z]+)"', HTML))
print("Chaves data-wa usadas no HTML:", sorted(usados))
for u in usados:
    if u not in msgs:
        achar("importante", "index.html", f"data-wa='{u}' sem mensagem em SITE.mensagens (cai na 'geral')")

# ---------------------------------------------------------------- 3. Conteúdo que só aparece com JS
vazios_estatico = re.findall(r'data-site="([a-zA-Z]+)"></span>|data-site="([a-zA-Z]+)"></dd>', HTML)
campos_js = sorted({a or b for a, b in vazios_estatico})
print("Campos preenchidos só por JS (vazios no HTML estático):", campos_js)
if "oab" in campos_js:
    achar("importante", "index.html hero (linha ~61) e rodapé (linha ~298)",
          "OAB/PB 34.764 não está no HTML estático: é preenchida só pelo JS. Sem JS (e para bots que não executam JS) o número da OAB, o WhatsApp, o e-mail e o horário somem.")

# ---------------------------------------------------------------- 4. Termos proibidos pela OAB
texto_visivel = " ".join(au.textos)
termos = [r"gr[aá]tis", r"gratuit", r"garant", r"o melhor", r"\bmelhor\b", r"especialista", r"\bassessor",
          r"presidente", r"\bCEO\b", r"depoimento", r"pre[cç]os?\b", r"R\$", r"desconto", r"\bcorra\b",
          r"[uú]ltimas vagas", r"\bl[ií]der\b", r"\bex-", r"\bcliente", r"caso de sucesso", r"\bsucesso",
          r"ganhe", r"ganhar", r"urgente", r"imperd[ií]vel"]
for fonte, txt in (("index.html (texto)", texto_visivel), ("index.html (atributos)", HTML), ("js/main.js", JS)):
    for t in termos:
        for m in re.finditer(t, txt, re.I):
            ctx = txt[max(0, m.start()-50): m.end()+50].replace("\n", " ")
            achar("bloqueante", fonte, f"termo proibido/sensível '{m.group(0)}': …{ctx}…")

# ---------------------------------------------------------------- 5. SEO e metadados
def meta(nome):
    m = re.search(rf'<meta (?:name|property)="{re.escape(nome)}" content="([^"]*)"', HTML)
    return m.group(1) if m else None
for nome in ("description", "og:title", "og:description", "og:type", "og:locale"):
    if meta(nome) is None:
        achar("importante", "index.html <head>", f"falta meta {nome}")
if meta("og:image") is None:
    achar("importante", "index.html <head>", "falta og:image: link compartilhado no WhatsApp/Instagram sai sem imagem")
if meta("og:url") is None:
    achar("ajuste", "index.html <head>", "falta og:url")
if not re.search(r'rel="canonical"', HTML):
    achar("ajuste", "index.html <head>", "falta link rel=canonical")
tit = re.search(r"<title>(.*?)</title>", HTML)
print("Title:", tit.group(1) if tit else None, "| tamanho:", len(tit.group(1)) if tit else 0)
desc = meta("description") or ""
print("Description tamanho:", len(desc))
if tit and len(tit.group(1)) > 60:
    achar("ajuste", "index.html <title>", f"title com {len(tit.group(1))} caracteres (ideal até ~60)")

# JSON-LD: é montado pelo JS. Verificado depois com node (qa/jsonld.js), gravado em qa/jsonld-saida.json
if '"application/ld+json"' in HTML:
    achar("ajuste", "index.html", "há JSON-LD estático")
else:
    achar("importante", "index.html <head>", "JSON-LD (LegalService) só é criado pelo js/main.js. Bots que não executam JS não o veem. Recomendo colocar um <script type=\"application/ld+json\"> estático no <head>.")

# ---------------------------------------------------------------- 6. Contraste (WCAG)
def lum(hexc):
    hexc = hexc.lstrip("#")
    r, g, b = [int(hexc[i:i+2], 16)/255 for i in (0, 2, 4)]
    def c(x): return x/12.92 if x <= 0.03928 else ((x+0.055)/1.055)**2.4
    return 0.2126*c(r) + 0.7152*c(g) + 0.0722*c(b)
def razao(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi+0.05)/(lo+0.05)

VARS = dict(re.findall(r"--([a-z-]+):\s*(#[0-9A-Fa-f]{6})", CSS))
V = lambda n: VARS[n]
pares = [
    # (descrição, texto, fundo, limite)
    ("Texto principal sobre preto (hero, contato, rodapé)", V("texto-escuro"), V("preto"), 4.5),
    ("Subtítulos e apoio cinza-claro sobre preto (hero__sub, rodapé aviso)", V("cinza-claro"), V("preto"), 4.5),
    ("Rótulo/ouro sobre preto (rotulo, hero__id, canais dt, passo__num)", V("ouro"), V("preto"), 4.5),
    ("Botão escuro (texto ouro-claro sobre preto)", V("ouro-claro"), V("preto"), 4.5),
    ("Texto cinza-claro sobre grafite (sobre__corpo, valores p)", V("cinza-claro"), V("grafite"), 4.5),
    ("Ouro sobre grafite (valores h3)", V("ouro"), V("grafite"), 4.5),
    ("Texto principal sobre grafite", V("texto-escuro"), V("grafite"), 4.5),
    ("Botão principal: preto sobre ouro (.botao)", V("preto"), V("ouro"), 4.5),
    ("Botão principal hover: preto sobre ouro-claro", V("preto"), V("ouro-claro"), 4.5),
    ("Botão escuro hover: branco sobre grafite", "#FFFFFF", V("grafite"), 4.5),
    ("Texto tinta sobre marfim (áreas, itens)", V("tinta"), V("marfim"), 4.5),
    ("Apoio cinza-quente sobre marfim (secao__apoio, area__cab p, faq__resp)", V("cinza-quente"), V("marfim"), 4.5),
    ("Rótulo bronze sobre marfim (rotulo, area__num, faq summary::after)", V("bronze"), V("marfim"), 4.5),
    ("Selo bronze sobre marfim (area__selo)", V("bronze"), V("marfim"), 4.5),
    ("Pular para conteúdo: preto sobre ouro", V("preto"), V("ouro"), 4.5),
    ("Ícone WhatsApp preto sobre verde (não é texto)", V("preto"), V("whats"), 3.0),
    ("Foco visível em fundo escuro: ouro-claro sobre preto (não é texto)", V("ouro-claro"), V("preto"), 3.0),
    ("Foco visível em fundo claro: bronze sobre marfim (não é texto)", V("bronze"), V("marfim"), 3.0),
    ("Borda do botão flutuante preto/25% — decorativa, ignorada", V("preto"), V("whats"), 3.0),
]
print("\nContraste:")
for desc_, t, f, lim in pares:
    r = razao(t, f)
    ok = r >= lim
    print(f"  {'OK ' if ok else 'FALHA'} {r:5.2f}:1 (mín {lim})  {desc_}  [{t} / {f}]")
    if not ok:
        sev = "importante" if lim == 4.5 else "ajuste"
        achar(sev, "css/style.css", f"contraste {r:.2f}:1 abaixo de {lim}:1 — {desc_} ({t} sobre {f})")

# ---------------------------------------------------------------- 7. Menu e flutuante (ARIA)
if 'aria-expanded="false"' not in HTML or 'aria-controls="menu"' not in HTML:
    achar("importante", "index.html botão do menu", "faltam aria-expanded/aria-controls no botão do menu")
if 'aria-label="Falar com o escritório pelo WhatsApp' not in HTML:
    achar("ajuste", "index.html flutuante", "botão flutuante sem aria-label claro")

# ---------------------------------------------------------------- saída
ordem = {"bloqueante": 0, "importante": 1, "ajuste": 2}
problemas.sort(key=lambda x: ordem[x[0]])
cont = {k: sum(1 for p in problemas if p[0] == k) for k in ordem}
print("\n=== PROBLEMAS ===")
for sev, onde, txt in problemas:
    print(f"[{sev}] {onde}: {txt}")
print("\nContagem:", cont)
with open(os.path.join("qa", "checar-saida.json"), "w", encoding="utf-8") as f:
    json.dump([{"severidade": s, "onde": o, "texto": t} for s, o, t in problemas], f, ensure_ascii=False, indent=1)
