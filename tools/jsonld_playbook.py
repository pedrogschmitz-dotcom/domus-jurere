"""Põe os dados estruturados (JSON-LD) nos playbooks. Uso, na raiz: python3 tools/jsonld_playbook.py
Rode DEPOIS de qualquer gerador de playbook (playbook_gen.py, playbook_he.py, playbook_3e_gen.py): eles reescrevem a página.
Pode rodar várias vezes: o bloco antigo é trocado. Título e descrição vêm da própria página.
Cada item só entra se o texto-prova estiver visível na página; se sumir, o script para.
Regra do Pedro: sem capacidade, distância, endereço com rua ou preço."""
import html, json, re
B = "https://domusjurere.com"
P = {  # idioma: (arquivo, home, nome do início, [(item, texto-prova na página)])
 "pt-BR": ("playbook/", "/", "Início", [("Piscina com hidromassagem", "hidromassagem integrada"), ("Churrasqueira a carvão", "churrasqueira"), ("Cozinha completa", "cozinha completa"), ("Lareira", "lareira"), ("Sala de TV", "sala de tv"), ("Chef particular, sob encomenda", "sob encomenda"), ("Concierge 24 h", "concierge 24 h"), ("Transfer do aeroporto", "aeroporto de florianópolis")]),
 "en": ("en/playbook/", "/en/", "Home", [("Pool with hydromassage", "built-in hydromassage"), ("Charcoal grill", "charcoal grill"), ("Full kitchen", "full kitchen"), ("Fireplace", "fireplace"), ("TV room", "tv room"), ("Private chef, on request", "on request"), ("24 h concierge", "24 h concierge"), ("Airport transfer", "florianópolis airport")]),
 "es": ("es/playbook/", "/es/", "Inicio", [("Piscina con hidromasaje", "hidromasaje integrada"), ("Parrilla a carbón", "parrilla a carbón"), ("Cocina completa", "cocina completa"), ("Chimenea", "chimenea"), ("Sala de TV", "sala de tv"), ("Chef privado, a pedido", "a pedido"), ("Concierge 24 h", "concierge 24 h"), ("Traslado desde el aeropuerto", "aeropuerto de florianópolis")]),
 "he": ("he/playbook/", "/", "Domus Jurerê", [("בריכה פרטית עם ג׳קוזי", "בריכה פרטית עם ג׳קוזי"), ("גריל על פחמים", "גריל על פחמים"), ("מטבח מלא", "מטבח מלא"), ("סלון עם קמין", "סלון עם קמין"), ("חדר טלוויזיה", "חדר טלוויזיה"), ("שף פרטי", "שף פרטי"), ("הסעה משדה התעופה", "הסעה משדה התעופה")]),
}
INI, FIM = "<!-- jsonld:inicio -->", "<!-- jsonld:fim -->"
PROIBIDO = re.compile(r"\d+\s*(m²|m\b|metros|meters|מטר|מ׳|min|hóspedes|guests|huéspedes|אורחים|su[ií]tes)|R\$|streetAddress|telephone|priceRange", re.I)

def visivel(t):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).lower()

for lang, (pasta, home, inicio, itens) in P.items():
    f = pasta + "index.html"
    t = open(f, encoding="utf-8").read()
    t = re.sub(re.escape(INI) + r".*?" + re.escape(FIM) + r"\n?", "", t, flags=re.S)
    v, url = visivel(t), f"{B}/{pasta}"
    for nome, prova in itens:
        assert prova in v, (f, nome, "não está na página")
    titulo = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S)[1])
    desc = html.unescape(re.search(r'name="description" content="([^"]*)"', t)[1])
    desc = " ".join(s for s in re.split(r"(?<=\.)\s+", desc) if not PROIBIDO.search(s))
    d = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": titulo, "description": desc, "inLanguage": lang,
         "isPartOf": {"@type": "WebSite", "@id": B + "/#website", "name": "DOMUS.JURERE", "url": B + "/"},
         "about": {"@id": B + "/#casa"}, "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "LodgingBusiness", "@id": B + "/#casa", "name": "DOMUS.JURERE", "url": B + "/",
         "image": B + "/img/casa/fachada-piscina-drone.jpg", "logo": B + "/img/logo-domus-azulejos.svg",
         "address": {"@type": "PostalAddress", "addressLocality": "Florianópolis", "addressRegion": "SC", "addressCountry": "BR"},
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n, _ in itens]},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": inicio, "item": B + home},
            {"@type": "ListItem", "position": 2, "name": titulo, "item": url}]}]}
    js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    ruim = PROIBIDO.search(js)
    assert not ruim, (f, ruim and ruim[0])
    t = t.replace("</head>", f'{INI}<script type="application/ld+json">{js}</script>{FIM}\n</head>', 1)
    open(f, "w", encoding="utf-8").write(t)
    print(f, len(itens), "itens")
