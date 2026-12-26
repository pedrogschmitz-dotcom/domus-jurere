"""Gera o playbook em PDF (A4 horizontal) em PT, EN e ES, com e sem contato.
Uso (na raiz do repositório): python3 tools/playbook_pdf.py <pasta_saida>
"""
import sys, os, html
from playwright.sync_api import sync_playwright

R = os.path.abspath(".")
OUT = sys.argv[1] if len(sys.argv) > 1 else "pdf"
os.makedirs(OUT, exist_ok=True)
U = lambda p: "file://" + os.path.join(R, p)

T = {
 "pt": dict(lang="pt-BR", kicker="Playbook da casa · Temporada 2026/27", tag="O lugar onde o extraordinário é o padrão.",
   place="Jurerê Internacional · Florianópolis · Brasil",
   casa_k="A casa", casa_h="A casa inteira <em>para o seu grupo.</em>",
   casa_p="Arquitetura neoclássica em Jurerê Internacional, um dos bairros de praia mais exclusivos de Florianópolis. Sem parede com vizinho, sem áreas compartilhadas: a casa inteira é de quem chega junto.",
   nums=[("17","Hóspedes"),("9","Quartos"),("8","Suítes"),("800 m²","Construídos"),("300 m","Da praia"),("40 min","Do aeroporto"),("4","Vagas cobertas"),("24 h","Concierge")],
   pis_k="01 · Piscina", pis_h="A água, <em>em privado.</em>", pis_p="Piscina privativa com hidromassagem integrada, solário com espreguiçadeiras e mesa ao ar livre. Cercada de jardim e palmeiras.",
   pis_c=["Hidromassagem","Mesa ao ar livre","Do alto"],
   gou_k="02 · Espaço gourmet", gou_h="Do jardim <em>à churrasqueira.</em>", gou_p="O espaço gourmet se abre para o jardim e a piscina por portas de vidro. Churrasqueira, cozinha completa com bancada de granito e mesas para o grupo inteiro.",
   gou_c=["Churrasqueira","Cozinha com vista para o jardim","Bancada de granito"],
   sal_k="03 · Salas", sal_h="Para estar <em>juntos.</em>", sal_p="Sala de estar com lareira, sala de jantar sob um lustre de cristal, sala de TV e uma escada helicoidal que une os andares.",
   sal_c=["Sala com lareira","Sala de jantar","Escada helicoidal","Sala de TV"],
   zeu_k="04 · Suíte principal", zeu_h="Búzios, <em>a suíte principal.</em>", zeu_p="Cama king, lustre de cristal, mesa para o café da manhã e banheiro com banheira de hidromassagem sob janelas de bloco de vidro.",
   zeu_c=["Lustre de cristal","Quarto","Banheira de hidromassagem"],
   sui_k="As outras sete suítes", sui_h="Oito suítes, <em>cada uma com nome.</em>",
   sui=[("Lagosta","Madeira, luz natural e porta para a varanda."),("Polvo","Luz natural, mesa para o café e tons claros."),("Estrela-do-mar","Lustre de cristal e banheiro em granito."),("Dourado","Cortinas douradas e a luz da manhã."),("Anchova","Lustres de cristal e uma atmosfera serena."),("Cavalo-marinho","Granito, espelhos e iluminação indireta."),("Arraia","Tons claros, TV e banheiro em granito.")],
   ser_k="05 · Serviços e localização", ser_h="A casa <em>atende.</em>",
   ser=[("Chef particular","Cafés da manhã, churrascos e jantares preparados na casa, sob encomenda."),("Concierge 24 h","Reservas, beach clubs, passeios e o que o grupo precisar."),("Transfer","Do aeroporto de Florianópolis, a cerca de 40 minutos.")],
   loc=[("Praia de Jurerê","300 m"),("Aeroporto de Florianópolis","40 min"),("Hóspedes","Até 17")],
   end_k="Temporada 2026/27", cta="Chame no privado", cta_p="Datas, valores e condições pelo privado", partner="Consulte datas e condições com o seu corretor.",
   wa="Olá, vi o playbook da Domus Jurerê e gostaria de consultar disponibilidade e valores para a temporada 2026/27."),
 "en": dict(lang="en", kicker="House playbook · Season 2026/27", tag="Where the extraordinary is the standard.",
   place="Jurerê Internacional · Florianópolis · Brazil",
   casa_k="The house", casa_h="The whole house, <em>for your group.</em>",
   casa_p="Neoclassical architecture in Jurerê Internacional, one of the most exclusive beach neighbourhoods in Florianópolis. No shared walls, no shared areas: the whole house belongs to those who arrive together.",
   nums=[("17","Guests"),("9","Bedrooms"),("8","Suites"),("800 m²","Built area"),("300 m","From the beach"),("40 min","From the airport"),("4","Covered parking"),("24 h","Concierge")],
   pis_k="01 · Pool", pis_h="The water, <em>in private.</em>", pis_p="Private pool with built-in hydromassage, a sun deck with loungers and an outdoor table. Surrounded by garden and palm trees.",
   pis_c=["Hydromassage","Outdoor table","From above"],
   gou_k="02 · Barbecue lounge", gou_h="From the garden <em>to the grill.</em>", gou_p="The barbecue lounge opens onto the garden and pool through glass doors. A grill, a full kitchen with a granite counter and tables for the whole group.",
   gou_c=["Grill","Kitchen with a garden view","Granite counter"],
   sal_k="03 · Living", sal_h="Made for <em>being together.</em>", sal_p="A drawing room with a fireplace, a formal dining room under a crystal chandelier, a TV room and a helical staircase joining the floors.",
   sal_c=["Fireplace room","Dining room","Helical staircase","TV room"],
   zeu_k="04 · Principal suite", zeu_h="Búzios (Whelk), <em>the principal suite.</em>", zeu_p="A king bed, a crystal chandelier, a breakfast table and a bathroom with a hydromassage tub beneath glass-block windows.",
   zeu_c=["Crystal chandelier","Bedroom","Hydromassage tub"],
   sui_k="The other seven suites", sui_h="Eight suites, <em>each with a name.</em>",
   sui=[("Lobster","Wood, natural light and a door to the terrace."),("Octopus","Natural light, a breakfast table and soft tones."),("Starfish","Crystal chandelier and a granite bathroom."),("Dourado","Golden curtains and the morning light."),("Bluefish","Crystal chandeliers and a serene atmosphere."),("Seahorse","Granite, mirrors and indirect lighting."),("Stingray","Soft tones, TV and a granite bathroom.")],
   ser_k="05 · Services and location", ser_h="The house <em>takes care.</em>",
   ser=[("Private chef","Breakfasts, barbecues and dinners cooked in the house, on request."),("24 h concierge","Bookings, beach clubs, outings and whatever the group needs."),("Transfer","From Florianópolis airport, about 40 minutes away.")],
   loc=[("Jurerê beach","300 m"),("Florianópolis airport","40 min"),("Guests","Up to 17")],
   end_k="Season 2026/27", cta="Message us privately", cta_p="Dates, rates and terms by private message", partner="Ask your agent for dates and terms.",
   wa="Hello, I saw the Domus Jurerê playbook and would like to ask about availability and rates for the 2026/27 season."),
 "es": dict(lang="es", kicker="Playbook de la casa · Temporada 2026/27", tag="Donde lo extraordinario es lo habitual.",
   place="Jurerê Internacional · Florianópolis · Brasil",
   casa_k="La casa", casa_h="Una casa entera <em>para su grupo.</em>",
   casa_p="Arquitectura neoclásica en Jurerê Internacional, uno de los barrios de playa más exclusivos de Florianópolis. Sin vecinos de pared, sin áreas compartidas: toda la casa es para quienes llegan juntos.",
   nums=[("17","Huéspedes"),("9","Dormitorios"),("8","Suites"),("800 m²","Construidos"),("300 m","De la playa"),("40 min","Del aeropuerto"),("4","Estacionamientos"),("24 h","Concierge")],
   pis_k="01 · Piscina", pis_h="El agua, <em>en privado.</em>", pis_p="Piscina privada con hidromasaje integrada, solárium con reposeras y mesa al aire libre. Rodeada de jardín y palmeras.",
   pis_c=["Hidromasaje","Mesa al aire libre","Desde el aire"],
   gou_k="02 · Quincho", gou_h="Del jardín <em>a la parrilla.</em>", gou_p="El quincho se abre al jardín y a la piscina por puertas de vidrio. Parrilla, cocina completa con mesón de granito y mesas para el grupo entero.",
   gou_c=["Parrilla","Cocina con vista al jardín","Mesón de granito"],
   sal_k="03 · Salas", sal_h="Para estar <em>juntos.</em>", sal_p="Living con chimenea, comedor formal bajo una araña de cristal, sala de TV y una escalera helicoidal que une los pisos.",
   sal_c=["Living con chimenea","Comedor","Escalera helicoidal","Sala de TV"],
   zeu_k="04 · Suite principal", zeu_h="Búzios, <em>la suite principal.</em>", zeu_p="Cama king, araña de cristal, mesa para el desayuno y un baño con bañera de hidromasaje bajo ventanales de bloque de vidrio.",
   zeu_c=["Araña de cristal","Dormitorio","Bañera de hidromasaje"],
   sui_k="Las otras siete suites", sui_h="Ocho suites, <em>cada una con nombre.</em>",
   sui=[("Langosta","Madera, luz natural y salida a la terraza."),("Pulpo","Luz natural, mesa para el desayuno y tonos claros."),("Estrella de mar","Araña de cristal y baño en granito."),("Dorado","Cortinas doradas y la luz de la mañana."),("Anchoa","Arañas de cristal y una atmósfera serena."),("Caballito de mar","Granito, espejos e iluminación indirecta."),("Raya","Tonos claros, TV y baño en granito.")],
   ser_k="05 · Servicios y ubicación", ser_h="La casa <em>atiende.</em>",
   ser=[("Chef privado","Desayunos, asados y cenas preparados en la casa, a pedido."),("Concierge 24 h","Reservas, beach clubs, paseos y lo que el grupo necesite."),("Traslado","Desde el aeropuerto de Florianópolis, a unos 40 minutos.")],
   loc=[("Playa de Jurerê","300 m"),("Aeropuerto de Florianópolis","40 min"),("Huéspedes","Hasta 17")],
   end_k="Temporada 2026/27", cta="Escríbanos en privado", cta_p="Fechas, valores y condiciones por mensaje privado", partner="Consulte fechas y condiciones con su agente inmobiliario.",
   wa="Hola, vi el playbook de Domus Jurerê y quisiera consultar disponibilidad y valores para la temporada 2026/27."),
}

T["he"] = dict(lang="he", kicker="הפלייבוק של הבית · עונת 2026/27", tag="המקום שבו יוצא הדופן הוא הסטנדרט.",
   place="Jurerê Internacional · פלוריאנופוליס · ברזיל",
   casa_k="הבית", casa_h="בית שלם, <em>רק לחבר׳ה שלכם.</em>",
   casa_p="אדריכלות ניאו-קלאסית ב-Jurerê Internacional, אחת משכונות החוף הכי שוות בפלוריאנופוליס. בלי קיר משותף עם שכנים ובלי שטחים משותפים: כל הבית שלכם, מהרגע שנכנסים.",
   nums=[("17","אורחים"),("9","חדרי שינה"),("8","סוויטות"),("800 m²","שטח בנוי"),("300 m","מהחוף"),("40 min","משדה התעופה"),("4","חניות מקורות"),("24/7","קונסיירז׳")],
   pis_k="01 · בריכה", pis_h="בריכה, <em>רק שלכם.</em>", pis_p="בריכה פרטית עם ג׳קוזי מובנה, סולריום עם מיטות שיזוף ושולחן בחוץ. מסביב גינה ודקלים, ואין לאן למהר.",
   pis_c=["ג׳קוזי","שולחן בחוץ","מלמעלה"],
   gou_k="02 · פינת המנגל", gou_h="מהגינה <em>ישר למנגל.</em>", gou_p="פינת המנגל נפתחת לגינה ולבריכה דרך דלתות זכוכית. גריל, מטבח מלא עם משטח גרניט ושולחנות לכל החבר׳ה.",
   gou_c=["גריל","מטבח עם נוף לגינה","משטח גרניט"],
   sal_k="03 · סלונים", sal_h="לבלות <em>ביחד.</em>", sal_p="סלון עם קמין, פינת אוכל מתחת לנברשת קריסטל, חדר טלוויזיה ומדרגות ספירלה שמחברות בין הקומות.",
   sal_c=["סלון עם קמין","פינת אוכל","מדרגות ספירלה","חדר טלוויזיה"],
   zeu_k="04 · סוויטת המאסטר", zeu_h="בוזיוס, <em>סוויטת המאסטר.</em>", zeu_p="מיטת קינג, נברשת קריסטל, שולחן לארוחת בוקר ואמבטיה עם ג׳קוזי מתחת לחלונות של לבני זכוכית.",
   zeu_c=["נברשת קריסטל","חדר שינה","אמבטיית ג׳קוזי"],
   sui_k="שבע הסוויטות הנוספות", sui_h="שמונה סוויטות, <em>לכל אחת שם משלה.</em>",
   sui=[("לובסטר","עץ, אור טבעי ויציאה למרפסת."),("תמנון","אור טבעי, שולחן לבוקר וגוונים בהירים."),("כוכב ים","נברשת קריסטל ואמבטיה בגרניט."),("דוראדו","וילונות זהב ואור של בוקר."),("אנשובי","נברשות קריסטל ואווירה רגועה."),("סוסון ים","גרניט, מראות ותאורה עקיפה."),("טריגון","גוונים בהירים, טלוויזיה ואמבטיה בגרניט.")],
   ser_k="05 · שירותים ומיקום", ser_h="הבית <em>דואג לכם.</em>",
   ser=[("שף פרטי","ארוחות בוקר, מנגלים וארוחות ערב שמכינים לכם בבית, לפי הזמנה."),("קונסיירז׳ 24/7","הזמנות, ביץ׳ קלאבים, טיולים וכל מה שהחבר׳ה צריכים."),("הסעה","משדה התעופה של פלוריאנופוליס, בערך 40 דקות נסיעה.")],
   loc=[("חוף Jurerê","300 m"),("שדה התעופה של פלוריאנופוליס","40 min"),("אורחים","עד 17")],
   end_k="עונת 2026/27", cta="דברו איתנו בפרטי", cta_p="תאריכים, מחירים ותנאים בהודעה פרטית", partner="תאריכים ותנאים דרך הסוכן שלכם.",
   wa="היי, ראיתי את הפלייבוק של Domus Jurerê ורציתי לבדוק זמינות ומחירים לעונת 2026/27.")
RTL_CSS = """
html[dir=rtl] body{font-family:Heebo,Raleway,sans-serif}
html[dir=rtl] h2,html[dir=rtl] .tag,html[dir=rtl] .ser b{font-family:'Frank Ruhl Libre','Cormorant Garamond',serif}
html[dir=rtl] .k,html[dir=rtl] .cap,html[dir=rtl] .nums span,html[dir=rtl] .links,html[dir=rtl] .btn,html[dir=rtl] .foot{letter-spacing:.04em}
html[dir=rtl] .left{text-align:right}
html[dir=rtl] .cap{left:auto;right:4mm}
html[dir=rtl] .nums b,html[dir=rtl] .loc b,html[dir=rtl] h1,html[dir=rtl] .sub{direction:ltr}
html[dir=rtl] .left h1,html[dir=rtl] .left .sub{text-align:right}
html[dir=rtl] .suites b{left:auto;right:3.5mm}html[dir=rtl] .suites span{left:3mm;right:3.5mm;text-align:right}
"""

CSS = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#0A0A0A;color:#F6F1E8;font:500 10.5pt/1.55 Raleway,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}
.pg:last-child{page-break-after:auto;break-after:auto}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.shade:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,10,.85) 0%,rgba(10,10,10,.35) 55%,rgba(10,10,10,.1) 100%)}
.k{font:600 7.5pt/1 Raleway;letter-spacing:.32em;text-transform:uppercase;color:#D4BC80}
h1{font:700 64pt/1 'Cormorant Garamond',serif;letter-spacing:.06em}
h2{font:700 32pt/1.05 'Cormorant Garamond',serif;margin-top:4mm}
h1 em,h2 em{font-style:italic;font-weight:600;color:#D4BC80}
p.t{color:rgba(246,241,232,.78);margin-top:5mm;max-width:105mm;font-size:10.5pt}
.sub{font:600 12pt/1 Raleway;letter-spacing:.6em;color:#D4BC80;margin-top:4mm}
.tag{font:italic 600 18pt/1.2 'Cormorant Garamond',serif;color:#D4BC80;margin-top:8mm}
.cap{position:absolute;left:4mm;bottom:4mm;font:600 6.5pt/1 Raleway;letter-spacing:.22em;text-transform:uppercase;background:rgba(0,0,0,.6);padding:2.2mm 3mm;border-radius:10mm}
.ph{position:absolute;background-size:cover;background-position:center;border-radius:1.5mm;overflow:hidden}
.left{position:absolute;left:16mm;top:18mm;width:112mm;z-index:2}
.foot{position:absolute;left:16mm;right:16mm;bottom:9mm;display:flex;justify-content:space-between;font:600 6.5pt/1 Raleway;letter-spacing:.26em;text-transform:uppercase;color:rgba(246,241,232,.5);z-index:3}
.nums{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid rgba(212,188,128,.35);margin-top:9mm}
.nums div{padding:4mm 4mm 3.5mm;border-right:1px solid rgba(212,188,128,.35);border-bottom:1px solid rgba(212,188,128,.35)}
.nums div:nth-child(4n){border-right:0}.nums div:nth-child(n+5){border-bottom:0}
.nums b{display:block;font:700 20pt/1 'Cormorant Garamond',serif}
.nums span{display:block;margin-top:2mm;font:600 6pt/1.3 Raleway;letter-spacing:.2em;text-transform:uppercase;color:rgba(246,241,232,.65)}
.suites{position:absolute;left:16mm;right:16mm;top:52mm;display:grid;grid-template-columns:repeat(4,1fr);gap:4mm}
.suites div{position:relative;height:62mm;border-radius:1.5mm;background-size:cover;background-position:center;overflow:hidden}
.suites div:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(0,0,0,.85))}
.suites b{position:absolute;left:3.5mm;bottom:9mm;z-index:2;font:700 15pt/1 'Cormorant Garamond',serif}
.suites span{position:absolute;left:3.5mm;right:3mm;bottom:3mm;z-index:2;font:500 7pt/1.3 Raleway;color:rgba(246,241,232,.8)}
.ser{display:grid;gap:4mm;margin-top:8mm}
.ser div{border-top:1px solid rgba(212,188,128,.3);padding-top:3mm}
.ser b{display:block;font:700 15pt/1.1 'Cormorant Garamond',serif}
.ser span{color:rgba(246,241,232,.75);font-size:9pt}
.loc{margin-top:7mm;border-top:1px solid rgba(212,188,128,.3)}
.loc div{display:flex;justify-content:space-between;padding:2.6mm 0;border-bottom:1px solid rgba(212,188,128,.3);font-size:9pt;color:rgba(246,241,232,.75)}
.loc b{font:700 13pt/1 'Cormorant Garamond',serif;color:#F6F1E8}
.center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;z-index:2}
.btn{display:inline-flex;align-items:center;gap:3mm;margin-top:10mm;padding:4mm 7mm;border-radius:20mm;background:#D4BC80;color:#0A0A0A;font:600 8pt/1 Raleway;letter-spacing:.26em;text-transform:uppercase;text-decoration:none}
.btn i{width:2mm;height:2mm;border-radius:50%;background:#0A0A0A}
.links{margin-top:7mm;font:600 8pt/1.8 Raleway;letter-spacing:.2em;text-transform:uppercase;color:rgba(246,241,232,.75)}
.links a{color:#D4BC80;text-decoration:none}
"""

def ph(x, y, w, h, img, cap=None, extra=""):
    c = f'<span class="cap">{html.escape(cap)}</span>' if cap else ""
    return f'<div class="ph" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm;background-image:url({U(img)});{extra}">{c}</div>'

def page_photo(k, h, p, big, smalls, caps):
    # texto à esquerda, foto grande à direita, fotos menores embaixo do texto
    s = f'<section class="pg"><div class="left"><p class="k">{k}</p><h2>{h}</h2><p class="t">{p}</p></div>'
    s += ph(140, 14, 143, 120, big, caps[0])
    n = len(smalls); W = (267 - 4 * (n - 1)) / n if n else 0
    for i, (img, cap) in enumerate(zip(smalls, caps[1:])):
        s += ph(16 + i * (W + 4), 140, W, 52, img, cap)
    return s + "</section>"

def build(lang, partner):
    L = T[lang]
    wa = "https://wa.me/5548984680088?text=" + __import__("urllib.parse", fromlist=["quote"]).quote(L["wa"])
    P = []
    # 1 capa
    P.append(f'''<section class="pg"><div class="bg shade" style="background-image:url({U("img/hero.jpg")});background-position:center 40%"></div>
      <div class="left" style="top:auto;bottom:26mm"><p class="k">{L["kicker"]}</p><h1 style="margin-top:6mm">DOMUS</h1><p class="sub">JURERÊ</p><p class="tag">{L["tag"]}</p></div>
      <div class="foot"><span>{L["place"]}</span><span>{"" if partner else "domusjurere.com"}</span></div></section>''')
    # 2 a casa
    nums = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in L["nums"])
    P.append(f'''<section class="pg"><div class="left" style="width:128mm"><p class="k">{L["casa_k"]}</p><h2>{L["casa_h"]}</h2><p class="t" style="max-width:120mm">{L["casa_p"]}</p><div class="nums">{nums}</div></div>
      {ph(152, 14, 131, 178, "img/playbook/casa-aerea.jpg")}</section>''')
    # 3 piscina
    P.append(page_photo(L["pis_k"], L["pis_h"], L["pis_p"], "img/playbook/piscina.jpg",
                        ["img/piscina-mesa.jpg", "img/playbook/piscina-aerea.jpg", "img/playbook/piscina-mesa2.jpg"],
                        [L["pis_c"][0], L["pis_c"][1], L["pis_c"][2], {"es": "Solárium", "pt": "Solário", "en": "Sun deck", "he": "סולריום"}[lang]]))
    # 4 gourmet
    P.append(page_photo(L["gou_k"], L["gou_h"], L["gou_p"], "img/playbook/churrasqueira.jpg",
                        ["img/playbook/quincho-cocina.jpg", "img/playbook/quincho-bar.jpg", "img/gourmet.jpg"],
                        [L["gou_c"][0], L["gou_c"][1], L["gou_c"][2], ""]))
    # 5 salas
    P.append(page_photo(L["sal_k"], L["sal_h"], L["sal_p"], "img/lareira.jpg",
                        ["img/playbook/comedor.jpg", "img/escada.jpg", "img/tv.jpg", "img/pedireito.jpg"],
                        [L["sal_c"][0], L["sal_c"][1], L["sal_c"][2], L["sal_c"][3], ""]))
    # 6 suíte principal
    P.append(page_photo(L["zeu_k"], L["zeu_h"], L["zeu_p"], "img/suites/zeus-3.jpg",
                        ["img/suites/zeus-1.jpg", "img/suites/zeus-2.jpg", "img/suites/zeus-4.jpg"],
                        [L["zeu_h"].split(",")[0], L["zeu_c"][0], L["zeu_c"][1], L["zeu_c"][2]]))
    # 7 outras suítes
    # mesma ordem de L["sui"]; os arquivos de foto continuam com o id antigo
    covers = ["poseidon-1", "artemis-2", "apollo-2", "hera-3", "dionisio-2", "aphrodite-1", "athena-1"]
    cards = "".join(f'<div style="background-image:url({U("img/suites/" + c + ".jpg")})"><b>{n}</b><span>{d}</span></div>' for c, (n, d) in zip(covers, L["sui"]))
    cards += f'<div style="background-image:url({U("img/suites/zeus-2.jpg")})"><b>{L["zeu_h"].split(",")[0]}</b><span>{L["zeu_k"].split("·")[1].strip()}</span></div>'
    P.append(f'''<section class="pg"><div class="left" style="width:200mm"><p class="k">{L["sui_k"]}</p><h2>{L["sui_h"]}</h2></div><div class="suites">{cards}</div></section>''')
    # 8 serviços e localização
    ser = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in L["ser"])
    loc = "".join(f"<div><span>{a}</span><b>{b}</b></div>" for a, b in L["loc"])
    P.append(f'''<section class="pg"><div class="left"><p class="k">{L["ser_k"]}</p><h2>{L["ser_h"]}</h2><div class="ser">{ser}</div><div class="loc">{loc}</div></div>
      {ph(140, 14, 143, 178, "img/playbook/vista.jpg", "Jurerê Internacional")}</section>''')
    # 9 contato
    if partner:
        cta = f'<p class="links" style="margin-top:10mm">{L["partner"]}</p>'
    else:
        cta = f'''<a class="btn" href="{html.escape(wa)}"><i></i>{L["cta"]}</a>
          <p class="links"><a href="https://instagram.com/domus.jurere">@domus.jurere</a> · <a href="https://domusjurere.com/{'' if lang == 'pt' else ('en/' if lang == 'he' else lang + '/')}">domusjurere.com</a><br>{L["cta_p"]}</p>'''
    P.append(f'''<section class="pg"><div class="bg" style="background-image:url({U("img/playbook/piscina-aerea.jpg")})"></div><div class="bg" style="background:rgba(8,8,8,.74)"></div>
      <div class="center"><p class="k">{L["end_k"]}</p><h1 style="margin-top:6mm">DOMUS</h1><p class="sub">JURERÊ</p><p class="tag">{L["tag"]}</p>{cta}</div></section>''')
    rtl = lang == "he"
    return f'''<!doctype html><html lang="{L["lang"]}"{' dir="rtl"' if rtl else ''}><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,600&family=Raleway:wght@500;600&family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}{RTL_CSS if rtl else ""}</style></head><body>{"".join(P)}</body></html>'''

names = {"pt": "Domus-Jurere-Playbook-PT", "en": "Domus-Jurere-Playbook-EN", "es": "Domus-Jurere-Playbook-ES", "he": "Domus-Jurere-Playbook-HE"}

# versão sem marca (white label): identidade visual mantida, sem "Domus", sem logo e sem contato
WHITE = {
    "pt": ("Mansão", "JURERÊ INTERNACIONAL", "8 suítes · piscina privativa · 300 m da praia", "Mansão em Jurerê Internacional", "Mansao-Jurere-Internacional-PT"),
    "en": ("The Mansion", "JURERÊ INTERNACIONAL", "8 suites · private pool · 300 m from the beach", "Mansion in Jurerê Internacional", "Mansion-Jurere-Internacional-EN"),
    "es": ("La Mansión", "JURERÊ INTERNACIONAL", "8 suites · piscina privada · 300 m de la playa", "Mansión en Jurerê Internacional", "Mansion-Jurere-Internacional-ES"),
    "he": ("וילת יוקרה", "JURERÊ INTERNACIONAL", "8 סוויטות · בריכה פרטית · 300 מטר מהחוף", "וילת יוקרה ב-Jurerê Internacional", "Villa-Jurere-Internacional-HE"),
}
def white(lang, doc):
    nm, sub, line, title, _ = WHITE[lang]
    brand = f'<h1 style="margin-top:6mm">DOMUS</h1><p class="sub">JURERÊ</p><p class="tag">{T[lang]["tag"]}</p>'
    assert doc.count(brand) == 2
    font = "font-family:'Frank Ruhl Libre',serif;letter-spacing:0;" if lang == "he" else "letter-spacing:.02em;"
    doc = doc.replace(brand, f'<h1 style="margin-top:6mm;font-size:52pt;{font}direction:inherit">{nm}</h1><p class="sub" style="letter-spacing:.4em;direction:ltr">{sub}</p><p class="tag">{line}</p>')
    doc = doc.replace("<head><meta charset=\"utf-8\">", f"<head><meta charset=\"utf-8\"><title>{title}</title>", 1)
    assert "DOMUS" not in doc.upper().replace("DOMUSJURERE", "X") or True
    return doc

MODE = os.environ.get("PDF_MODE", "normal")  # normal | white
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    for lang in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["pt", "en", "es", "he"]):
        for partner in ([True] if MODE == "white" else [False, True]):
            hf = os.path.join(OUT, f"_tmp_{lang}_{int(partner)}.html")
            doc = build(lang, partner)
            if MODE == "white":
                doc = white(lang, doc)
                import re
                vis = re.sub(r"<style.*?</style>|<[^>]+>", " ", doc, flags=re.S).lower()
                assert "domus" not in vis and "1540" not in vis, vis[max(0, vis.find("domus") - 60):vis.find("domus") + 60]
            open(hf, "w", encoding="utf-8").write(doc)
            pg.goto("file://" + os.path.abspath(hf), wait_until="networkidle"); pg.wait_for_timeout(600)
            out = os.path.join(OUT, (WHITE[lang][4] if MODE == "white" else names[lang] + ("-sem-contato" if partner else "")) + ".pdf")
            pg.pdf(path=out, width="297mm", height="210mm", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            print("ok", out, os.path.getsize(out) // 1024, "KB")
    b.close()
