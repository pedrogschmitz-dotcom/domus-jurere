#!/usr/bin/env python3
"""Gera a home da DOMUS em PT (/index.html), EN (/en/index.html) e ES (/es/index.html).

Brandbook 3E (azul piscina), logo Azulejos e preloader. CSS em /css/domus-3e.css, JS em /js/domus-3e.js.
Regras da casa: nunca informar capacidade de hóspedes, distância da praia nem endereço (rua/número).
O "priceRange" do JSON-LD é atualizado depois por tools/sync_airbnb.py (não mexer no formato).
Uso: python3 tools/home_gen.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TILES = json.loads((Path(__file__).parent / 'home_logo_tiles.json').read_text())

WA = 'https://wa.me/5548984680088'

S = {
'pt': dict(
  lang='pt-BR', og_locale='pt_BR', locale='pt-BR', path='/', canonical='https://domusjurere.com/',
  title='DOMUS.JURERE · Mansão de temporada em Jurerê Internacional',
  desc='DOMUS.JURERE: mansão de temporada em Jurerê Internacional, Florianópolis. 8 suítes, piscina com jacuzzi, chef privativo e concierge. Veja datas e valores.',
  og_title='DOMUS.JURERE · Jurerê Internacional',
  og_desc='Uma obra à parte. Oito suítes, piscina com jacuzzi e 800 m² de arquitetura neoclássica em Jurerê Internacional. Veja datas e valores.',
  og_alt='DOMUS Jurerê Internacional: casa, piscina com jacuzzi e jardim vistos do alto',
  ld_desc='Mansão de temporada em Jurerê Internacional, Florianópolis. 9 quartos, 8 suítes, 800 m², piscina com jacuzzi, chef privativo e concierge 24h.',
  ld_pets='Sob consulta',
  skip='Pular', nav_aria='Seções', lang_aria='Idioma', menu='Menu',
  nv_mansao='A mansão', nv_suites='Suítes', nv_piscina='Piscina', nv_galeria='Galeria', nv_datas='Datas e valores', nv_faq='Perguntas', nv_cont='Contato',
  cta='Chame no privado', cta2='Reservas pelo privado',
  badge='Disponível para locação · temporada 2026/27', hero_k='Mansão de temporada · Jurerê',
  hero_h1='Uma obra <span>à parte.</span>', hero_p='Arquitetura neoclássica, oito suítes e uma piscina azul com jacuzzi. A casa inteira, só para o seu grupo.',
  hero_cta2='Ver datas e valores',
  alt_h1='DOMUS vista do alto: casa, piscina com jacuzzi e jardim', alt_h2='Piscina azul com jacuzzi', alt_h3='Fachada da DOMUS', alt_h4='Salão com lareira',
  chips=['<b>8</b>suítes com banheiro', 'Piscina com jacuzzi', 'Escadaria helicoidal', 'Chef privativo', 'Concierge 24h', 'Carnaval', 'Celebrações', 'Retiros de empresa', 'Datas e valores'],
  carta_k='A mansão', carta_h='Não é uma casa de praia. É um estado de espírito.',
  carta_p='Torre circular, colunas, arcos e uma <b>escadaria helicoidal</b>. Pé-direito duplo, lustres de cristal e um salão com lareira. Lá fora, palmeiras, jardim e uma <b>piscina azul com jacuzzi</b>.',
  carta_cta='Conhecer os ambientes', cap_fachada='A fachada', cap_escada='Escadaria helicoidal',
  n_suites='Suítes', n_quartos='Quartos', n_area='Área construída', n_terreno='Terreno', n_vagas='Vagas cobertas', n_aero='Do aeroporto',
  amb_k='Ambientes', amb_h='Cada espaço, uma pausa', prev='Anterior', next='Próximo',
  a=[('Salão com lareira', 'Sofás capitonê, quadros e a lareira acesa nas noites de inverno.'),
     ('Pé-direito duplo', 'A entrada se abre em altura, com colunas e luz natural.'),
     ('Sala de jantar', 'Mesa para o grupo inteiro, sob lustre de cristal.'),
     ('Sala de estar', 'Luz pelas janelas curvas e conversa sem pressa.'),
     ('Cozinha', 'Ampla, equipada e pronta para um chef privativo.'),
     ('Bar e churrasqueira', 'De frente para a piscina, para as tardes que viram noite.'),
     ('Jardim', 'Gramado, oliveiras e palmeiras em volta da casa.')],
  film_k='A casa em 22 segundos', film_h='Entre sem pressa.', film_p='Da piscina ao closet, da sala à varanda. Imagens reais, gravadas na casa.',
  film_li=['Casa inteira, de uso exclusivo', 'Atendimento direto, sem intermediários', 'Check-in personalizado'],
  su_k='As suítes', su_h='Oito suítes, oito universos', su_p='Todas com banheiro privativo. Cada uma leva o nome de um morador do nosso mar.',
  pool_k='Lá fora', pool_h='Azul piscina, com jacuzzi.', pool_p='Piscina privativa, deck de sol e um jardim tropical com palmeiras. Tudo de uso exclusivo.',
  pb=[('Piscina com jacuzzi', 'Água azul e espreguiçadeiras ao sol da tarde.'), ('Jardim tropical', 'Palmeiras, gramado e caminhos em pedra.'), ('Privacidade', 'Casa inteira para o seu grupo. Quatro vagas cobertas.')],
  pool_alt='Piscina com jacuzzi vista do alto',
  gal_k='Galeria', gal_h='Fotos reais da casa',
  gal_alt=['Piscina e área externa', 'Porta de entrada', 'Área externa', 'Lustre de cristal', 'Sala de jantar', 'Escadaria', 'Jardim e piscina', 'Mesa à beira da piscina', 'Sala e escada'],
  sv_k='Serviços', sv_h='Tudo pronto antes de você chegar',
  sv=[('Chef privativo', 'Cardápio sob medida, do café da manhã ao jantar.'), ('Concierge 24h', 'Uma pessoa dedicada durante toda a estadia.'), ('Transfer', 'Motorista e carro mediante agendamento, do aeroporto à casa.')],
  oc_k='Ocasiões', oc_h='Para os dias que ficam',
  oc=[('Carnaval 2027 · reservado', 'Carnaval', 'Este ano já está reservado. Chame no privado para os próximos.'),
      ('Celebrações', 'Aniversários e bodas', 'Jantar com chef privativo, mesa para todos e quartos para a família.'),
      ('Empresas', 'Retiros e encontros', 'Oito suítes, salas amplas e privacidade para reuniões de liderança.'),
      ('Réveillon 2026/27 · disponível', 'Réveillon em Jurerê', 'A casa inteira para a sua virada. Datas até 05/01, mínimo de 5 noites.')],
  cl_k='Datas e valores', cl_h='Escolha as suas datas', cl_p='Toque no dia da entrada e depois no dia da saída. O valor estimado aparece ao lado.',
  lg=['Baixa temporada', 'Feriado', 'Alta temporada', 'Réveillon e Carnaval', 'Reservado'],
  cal_prev='Mês anterior', cal_next='Próximo mês',
  sm_k='Sua estadia', sm_go='Pedir estas datas no privado', sm_clr='Limpar datas',
  sm_note='Valores por noite para a casa inteira, iguais aos do Airbnb. Estimativa sujeita a confirmação. Caução e serviços extras à parte.',
  rs_k='Como funciona', rs_h='Da conversa ao check-in',
  rs=[('Chame no privado', 'Uma mensagem basta. Atendimento direto, sem intermediários.'), ('Datas e perfil da estadia', 'Período e o que você imagina para esses dias.'),
      ('Disponibilidade e condições', 'Retornamos com a proposta e os serviços que fazem sentido.'), ('Contrato e reserva', 'Contrato de temporada e confirmação das datas.'),
      ('Check-in personalizado', 'Recepção na casa e apresentação de cada ambiente.')],
  lc_k='Localização', lc_h='Jurerê Internacional, o endereço certo.',
  lc_p='O bairro mais desejado da Ilha de Santa Catarina: restaurantes, beach clubs e a vida de Jurerê. O endereço exato é enviado na confirmação da reserva.',
  lc=[('40 min', 'Aeroporto de Florianópolis'), ('24h', 'Concierge'), ('Privado', 'Casa inteira'), ('Direto', 'Sem intermediários')],
  lc_alt='Jardim e piscina da DOMUS', lc_map='Ver Jurerê Internacional no mapa',
  fq_k='Perguntas frequentes', fq_h='Informações essenciais', fq_p='Não achou a sua dúvida? Chame no privado.',
  faq=[('Como funciona a reserva?', 'As reservas são feitas exclusivamente por contato direto. Chame no privado para verificar disponibilidade e receber todas as informações.'),
       ('Qual o período mínimo de locação?', 'O período mínimo varia conforme a época do ano. O calendário mostra o mínimo de cada data; na dúvida, chame no privado.'),
       ('Há serviços inclusos na locação?', 'A casa inclui limpeza regular durante a estadia e suporte. Chef privativo, concierge 24h e transfer estão disponíveis mediante solicitação.'),
       ('Pets são aceitos?', 'Cada solicitação é avaliada individualmente. Entre em contato para verificar as condições.'),
       ('Como é o check-in?', 'Check-in personalizado, com apresentação completa da casa e das instruções de uso. Horários combinados no momento da reserva.'),
       ('A casa está disponível para eventos?', 'Mediante análise e aprovação. Comemorações privadas e encontros corporativos são avaliados caso a caso.')],
  ct_k='Contato', ct_h='Converse em sigilo.', ct_p='Informe o período e o perfil da estadia. A resposta chega pelo WhatsApp, com disponibilidade e condições.',
  f_nome='Nome', f_hosp='Hóspedes', f_per='Período desejado', f_per_ph='Ex.: 12/02 a 17/02', f_msg='Mensagem', f_msg_ph='Celebração, família, empresa...',
  f_send='Enviar pelo WhatsApp', f_err='Preencha nome e período.',
  fn_k='Temporada 2026/27', fn_p='O lugar onde o extraordinário é o padrão. Não é para todo mundo, e está tudo bem assim.',
  ft_about='Mansão de temporada em Jurerê Internacional · Florianópolis · SC', ft_rights='© 2026 DOMUS Jurerê · Todos os direitos reservados.', ft_credit='Fotos e vídeo reais da casa.',
  ft_wa='WhatsApp · reservas pelo privado', lb_close='Fechar', lb_prev='Anterior', lb_next='Próxima', lb_aria='Galeria da suíte',
  js=dict(wa_hi='Olá, quero saber mais sobre a Domus Jurerê.', wa_form='Olá, vim pelo site da DOMUS Jurerê.', wa_nome='Nome', wa_per='Período', wa_hosp='Hóspedes', wa_msg='Mensagem',
          wa_datas='Olá, vim pelo site da DOMUS Jurerê e quero estas datas:', wa_entrada='Entrada', wa_saida='Saída', wa_est='Valor estimado no site', wa_oc='Interesse:',
          su_alt='Suíte', su_fotos='fotos', su_ver='Ver fotos', su_master='suíte master',
          su_names=dict(zeus='Búzios', poseidon='Lagosta', hera='Dourado', dionisio='Anchova', athena='Arraia', artemis='Polvo', apollo='Estrela-do-mar', aphrodite='Cavalo-marinho'),
          s_zeus='A suíte master. Lustre de cristal e banheira de hidromassagem.', s_poseidon='Madeira, luz natural e porta para a varanda.',
          s_artemis='Luz natural, mesa para o café e tons claros.', s_apollo='Lustre de cristal e banheiro em granito.', s_hera='Cortinas douradas e a luz da manhã.',
          s_dionisio='Lustres de cristal e uma atmosfera serena.', s_aphrodite='Granito, espelhos e iluminação indireta.', s_athena='Tons claros, TV e banheiro em granito.',
          sm_empty='Escolha a entrada', sm_out='Agora, a saída', sm_noites='noites', sm_noite='noite', sm_media='média por noite', sm_tot='estimado',
          sm_min='Este período pede no mínimo {n} noites.', sm_res='Há noites reservadas no intervalo. Escolha outras datas.',
          cal_upd='Disponibilidade atualizada em {d}, igual ao Airbnb.', cal_err='Calendário indisponível no momento. Chame no privado para datas e valores.',
          cal_resv='Reservado', cal_resv_short='reservado',
          months=['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'], dows=['D', 'S', 'T', 'Q', 'Q', 'S', 'S']),
),
'en': dict(
  lang='en', og_locale='en_US', locale='en-US', path='/en/', canonical='https://domusjurere.com/en/',
  title='DOMUS.JURERE · Luxury vacation mansion in Jurerê, Brazil',
  desc='DOMUS.JURERE: luxury vacation mansion in Jurerê Internacional, Florianópolis, Brazil. 8 suites, a pool with jacuzzi, private chef and concierge. See dates and rates.',
  og_title='DOMUS.JURERE · Jurerê Internacional, Brazil',
  og_desc='A work apart. Eight suites, a pool with jacuzzi and 800 m² of neoclassical architecture in Jurerê Internacional. See dates and rates.',
  og_alt='DOMUS Jurerê Internacional: the house, pool with jacuzzi and garden from above',
  ld_desc='Luxury vacation mansion in Jurerê Internacional, Florianópolis, Brazil. 9 bedrooms, 8 suites, 800 m², pool with jacuzzi, private chef and 24h concierge.',
  ld_pets='On request',
  skip='Skip', nav_aria='Sections', lang_aria='Language', menu='Menu',
  nv_mansao='The mansion', nv_suites='Suites', nv_piscina='Pool', nv_galeria='Gallery', nv_datas='Dates & rates', nv_faq='FAQ', nv_cont='Contact',
  cta='Message us privately', cta2='Book privately',
  badge='Available for rent · 2026/27 season', hero_k='Vacation mansion · Jurerê',
  hero_h1='A work <span>apart.</span>', hero_p='Neoclassical architecture, eight suites and a blue pool with jacuzzi. The whole house, just for your group.',
  hero_cta2='See dates and rates',
  alt_h1='DOMUS from above: the house, pool with jacuzzi and garden', alt_h2='Blue pool with jacuzzi', alt_h3='DOMUS façade', alt_h4='Drawing room with fireplace',
  chips=['<b>8</b>suites with bathroom', 'Pool with jacuzzi', 'Helical staircase', 'Private chef', '24h concierge', 'Carnival', 'Celebrations', 'Company retreats', 'Dates & rates'],
  carta_k='The mansion', carta_h='Not a beach house. A state of mind.',
  carta_p='A circular tower, columns, arches and a <b>helical staircase</b>. Double-height ceilings, crystal chandeliers and a drawing room with a fireplace. Outside, palm trees, a garden and a <b>blue pool with jacuzzi</b>.',
  carta_cta='See the spaces', cap_fachada='The façade', cap_escada='Helical staircase',
  n_suites='Suites', n_quartos='Bedrooms', n_area='Built area', n_terreno='Land area', n_vagas='Covered parking', n_aero='From the airport',
  amb_k='Spaces', amb_h='Every room, a pause', prev='Previous', next='Next',
  a=[('Drawing room', 'Tufted sofas, paintings and a fireplace for winter nights.'),
     ('Double height', 'The entrance opens up, with columns and natural light.'),
     ('Dining room', 'A table for the whole group, under a crystal chandelier.'),
     ('Living room', 'Light through curved windows and unhurried conversation.'),
     ('Kitchen', 'Spacious, equipped and ready for a private chef.'),
     ('Bar and barbecue', 'Facing the pool, for afternoons that turn into night.'),
     ('Garden', 'Lawn, olive trees and palms around the house.')],
  film_k='The house in 22 seconds', film_h='Come in, slowly.', film_p='From the pool to the closet, from the living room to the terrace. Real footage, filmed at the house.',
  film_li=['The whole house, for your exclusive use', 'Direct service, no intermediaries', 'Personal check-in'],
  su_k='The suites', su_h='Eight suites, eight worlds', su_p='All with private bathroom. Each one is named after a creature of our sea.',
  pool_k='Outside', pool_h='Pool blue, with jacuzzi.', pool_p='A private pool, a sun deck and a tropical garden with palm trees. All for your exclusive use.',
  pb=[('Pool with jacuzzi', 'Blue water and sun loungers in the afternoon sun.'), ('Tropical garden', 'Palm trees, lawn and stone paths.'), ('Privacy', 'The whole house for your group. Four covered parking spaces.')],
  pool_alt='Pool with jacuzzi from above',
  gal_k='Gallery', gal_h='Real photos of the house',
  gal_alt=['Pool and outdoor area', 'Front door', 'Outdoor area', 'Crystal chandelier', 'Dining room', 'Staircase', 'Garden and pool', 'Table by the pool', 'Living room and staircase'],
  sv_k='Services', sv_h='Everything ready before you arrive',
  sv=[('Private chef', 'A tailored menu, from breakfast to dinner.'), ('24h concierge', 'A dedicated person throughout your stay.'), ('Transfer', 'Driver and car on request, from the airport to the house.')],
  oc_k='Occasions', oc_h='For the days that stay with you',
  oc=[('Carnival 2027 · booked', 'Carnival', 'This year is already booked. Message us privately for the next ones.'),
      ('Celebrations', 'Birthdays and anniversaries', 'Dinner by a private chef, a table for everyone and rooms for the whole family.'),
      ('Companies', 'Retreats and gatherings', 'Eight suites, generous rooms and privacy for leadership meetings.'),
      ('New Year 2026/27 · available', 'New Year in Jurerê', 'The whole house for your New Year. Dates through January 5, 5-night minimum.')],
  cl_k='Dates & rates', cl_h='Choose your dates', cl_p='Tap your arrival day, then your departure day. The estimated rate appears alongside.',
  lg=['Low season', 'Holiday', 'High season', 'New Year and Carnival', 'Booked'],
  cal_prev='Previous month', cal_next='Next month',
  sm_k='Your stay', sm_go='Request these dates privately', sm_clr='Clear dates',
  sm_note='Nightly rates for the whole house, in Brazilian reais, the same as on Airbnb. Estimate subject to confirmation. Security deposit and extra services not included.',
  rs_k='How it works', rs_h='From the first message to check-in',
  rs=[('Message us privately', 'One message is enough. Direct service, no intermediaries.'), ('Dates and type of stay', 'Your dates and what you have in mind for those days.'),
      ('Availability and terms', 'We reply with a proposal and the services that suit your group.'), ('Contract and booking', 'A seasonal rental contract and confirmation of your dates.'),
      ('Personal check-in', 'Welcome at the house and a tour of every space.')],
  lc_k='Location', lc_h='Jurerê Internacional, the right address.',
  lc_p='The most sought-after neighbourhood on Santa Catarina Island: restaurants, beach clubs and the Jurerê lifestyle. The exact address is sent once your booking is confirmed.',
  lc=[('40 min', 'Florianópolis airport'), ('24h', 'Concierge'), ('Private', 'The whole house'), ('Direct', 'No intermediaries')],
  lc_alt='DOMUS garden and pool', lc_map='See Jurerê Internacional on the map',
  fq_k='Frequently asked', fq_h='Essential information', fq_p='Didn’t find your question? Message us privately.',
  faq=[('How does booking work?', 'All bookings are made through direct contact only. Message us privately to check availability and receive full details.'),
       ('What is the minimum stay?', 'The minimum stay varies by season. The calendar shows the minimum for each date; if in doubt, message us privately.'),
       ('Are services included?', 'Regular housekeeping and support are included during your stay. Private chef, 24h concierge and transfer are available on request.'),
       ('Are pets allowed?', 'Each request is assessed individually. Contact us to discuss the conditions.'),
       ('How is check-in?', 'A personal check-in with a full tour of the house and instructions. Times agreed at booking.'),
       ('Is the house available for events?', 'Subject to review and approval. Private celebrations and corporate gatherings are assessed case by case.')],
  ct_k='Contact', ct_h='Talk to us in confidence.', ct_p='Tell us your dates and the kind of stay. The reply comes by WhatsApp, with availability and terms.',
  f_nome='Name', f_hosp='Guests', f_per='Preferred dates', f_per_ph='E.g. Feb 12 to 17', f_msg='Message', f_msg_ph='Celebration, family, company...',
  f_send='Send via WhatsApp', f_err='Please fill in your name and dates.',
  fn_k='Season 2026/27', fn_p='Where the extraordinary is the standard. Not for everyone, and that is perfectly fine.',
  ft_about='Vacation mansion in Jurerê Internacional · Florianópolis · Brazil', ft_rights='© 2026 DOMUS Jurerê · All rights reserved.', ft_credit='Real photos and video of the house.',
  ft_wa='WhatsApp · private bookings', lb_close='Close', lb_prev='Previous', lb_next='Next', lb_aria='Suite gallery',
  js=dict(wa_hi='Hello, I would like to know more about Domus Jurerê.', wa_form='Hello, I came from the DOMUS Jurerê website.', wa_nome='Name', wa_per='Dates', wa_hosp='Guests', wa_msg='Message',
          wa_datas='Hello, I came from the DOMUS Jurerê website and would like these dates:', wa_entrada='Arrival', wa_saida='Departure', wa_est='Estimate on the website', wa_oc='Interested in:',
          su_alt='Suite', su_fotos='photos', su_ver='See photos', su_master='master suite',
          su_names=dict(zeus='Búzios (Whelk)', poseidon='Lobster', hera='Dourado', dionisio='Bluefish', athena='Stingray', artemis='Octopus', apollo='Starfish', aphrodite='Seahorse'),
          s_zeus='The master suite. Crystal chandelier and a hydromassage tub.', s_poseidon='Wood, natural light and a door to the terrace.',
          s_artemis='Natural light, a breakfast table and soft tones.', s_apollo='Crystal chandelier and a granite bathroom.', s_hera='Golden curtains and the morning light.',
          s_dionisio='Crystal chandeliers and a serene atmosphere.', s_aphrodite='Granite, mirrors and indirect lighting.', s_athena='Soft tones, TV and a granite bathroom.',
          sm_empty='Choose arrival', sm_out='Now, departure', sm_noites='nights', sm_noite='night', sm_media='average per night', sm_tot='estimated',
          sm_min='This period requires a minimum of {n} nights.', sm_res='Some nights in this range are booked. Please choose other dates.',
          cal_upd='Availability updated on {d}, the same as on Airbnb.', cal_err='Calendar unavailable right now. Message us privately for dates and rates.',
          cal_resv='Booked', cal_resv_short='booked',
          months=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], dows=['S', 'M', 'T', 'W', 'T', 'F', 'S']),
),
'es': dict(
  lang='es', og_locale='es_ES', locale='es-AR', path='/es/', canonical='https://domusjurere.com/es/',
  title='DOMUS · Mansión de alquiler temporario, Jurerê Internacional',
  desc='DOMUS.JURERE: mansión de alquiler temporario en Jurerê Internacional, Florianópolis, Brasil. 8 suites, piscina con jacuzzi, chef privado y concierge. Vea fechas y valores.',
  og_title='DOMUS.JURERE · Jurerê Internacional, Brasil',
  og_desc='Una obra aparte. Ocho suites, piscina con jacuzzi y 800 m² de arquitectura neoclásica en Jurerê Internacional. Vea fechas y valores.',
  og_alt='DOMUS Jurerê Internacional: la casa, la piscina con jacuzzi y el jardín desde arriba',
  ld_desc='Mansión de alquiler temporario en Jurerê Internacional, Florianópolis, Brasil. 9 dormitorios, 8 suites, 800 m², piscina con jacuzzi, chef privado y concierge 24h.',
  ld_pets='A consultar',
  skip='Saltar', nav_aria='Secciones', lang_aria='Idioma', menu='Menú',
  nv_mansao='La mansión', nv_suites='Suites', nv_piscina='Piscina', nv_galeria='Galería', nv_datas='Fechas y valores', nv_faq='Preguntas', nv_cont='Contacto',
  cta='Escríbanos en privado', cta2='Reservas en privado',
  badge='Disponible para alquiler · temporada 2026/27', hero_k='Mansión de temporada · Jurerê',
  hero_h1='Una obra <span>aparte.</span>', hero_p='Arquitectura neoclásica, ocho suites y una piscina azul con jacuzzi. La casa entera, solo para su grupo.',
  hero_cta2='Ver fechas y valores',
  alt_h1='DOMUS desde arriba: casa, piscina con jacuzzi y jardín', alt_h2='Piscina azul con jacuzzi', alt_h3='Fachada de la DOMUS', alt_h4='Salón con chimenea',
  chips=['<b>8</b>suites con baño', 'Piscina con jacuzzi', 'Escalera helicoidal', 'Chef privado', 'Concierge 24h', 'Carnaval', 'Celebraciones', 'Retiros de empresa', 'Fechas y valores'],
  carta_k='La mansión', carta_h='No es una casa de playa. Es un estado de ánimo.',
  carta_p='Torre circular, columnas, arcos y una <b>escalera helicoidal</b>. Doble altura, arañas de cristal y un salón con chimenea. Afuera, palmeras, jardín y una <b>piscina azul con jacuzzi</b>.',
  carta_cta='Conocer los ambientes', cap_fachada='La fachada', cap_escada='Escalera helicoidal',
  n_suites='Suites', n_quartos='Dormitorios', n_area='Área construida', n_terreno='Terreno', n_vagas='Cocheras cubiertas', n_aero='Del aeropuerto',
  amb_k='Ambientes', amb_h='Cada espacio, una pausa', prev='Anterior', next='Siguiente',
  a=[('Salón con chimenea', 'Sofás capitoné, cuadros y la chimenea para las noches de invierno.'),
     ('Doble altura', 'La entrada se abre en altura, con columnas y luz natural.'),
     ('Comedor', 'Una mesa para todo el grupo, bajo una araña de cristal.'),
     ('Sala de estar', 'Luz por las ventanas curvas y charlas sin prisa.'),
     ('Cocina', 'Amplia, equipada y lista para un chef privado.'),
     ('Bar y parrilla', 'Frente a la piscina, para las tardes que se vuelven noche.'),
     ('Jardín', 'Césped, olivos y palmeras alrededor de la casa.')],
  film_k='La casa en 22 segundos', film_h='Entre sin prisa.', film_p='De la piscina al vestidor, de la sala a la terraza. Imágenes reales, grabadas en la casa.',
  film_li=['La casa entera, de uso exclusivo', 'Atención directa, sin intermediarios', 'Check-in personalizado'],
  su_k='Las suites', su_h='Ocho suites, ocho universos', su_p='Todas con baño privado. Cada una lleva el nombre de un habitante de nuestro mar.',
  pool_k='Afuera', pool_h='Azul piscina, con jacuzzi.', pool_p='Piscina privada, solárium y un jardín tropical con palmeras. Todo de uso exclusivo.',
  pb=[('Piscina con jacuzzi', 'Agua azul y reposeras al sol de la tarde.'), ('Jardín tropical', 'Palmeras, césped y senderos de piedra.'), ('Privacidad', 'La casa entera para su grupo. Cuatro cocheras cubiertas.')],
  pool_alt='Piscina con jacuzzi desde arriba',
  gal_k='Galería', gal_h='Fotos reales de la casa',
  gal_alt=['Piscina y área exterior', 'Puerta de entrada', 'Área exterior', 'Araña de cristal', 'Comedor', 'Escalera', 'Jardín y piscina', 'Mesa junto a la piscina', 'Sala y escalera'],
  sv_k='Servicios', sv_h='Todo listo antes de su llegada',
  sv=[('Chef privado', 'Menú a medida, del desayuno a la cena.'), ('Concierge 24h', 'Una persona dedicada durante toda la estadía.'), ('Transfer', 'Chofer y auto con reserva previa, del aeropuerto a la casa.')],
  oc_k='Ocasiones', oc_h='Para los días que quedan',
  oc=[('Carnaval 2027 · reservado', 'Carnaval', 'Este año ya está reservado. Escríbanos en privado para los próximos.'),
      ('Celebraciones', 'Cumpleaños y aniversarios', 'Cena con chef privado, una mesa para todos y habitaciones para la familia.'),
      ('Empresas', 'Retiros y encuentros', 'Ocho suites, salas amplias y privacidad para reuniones de liderazgo.'),
      ('Año Nuevo 2026/27 · disponible', 'Año Nuevo en Jurerê', 'La casa entera para su Año Nuevo. Fechas hasta el 05/01, mínimo de 5 noches.')],
  cl_k='Fechas y valores', cl_h='Elija sus fechas', cl_p='Toque el día de llegada y luego el de salida. El valor estimado aparece al lado.',
  lg=['Temporada baja', 'Feriado', 'Temporada alta', 'Año Nuevo y Carnaval', 'Reservado'],
  cal_prev='Mes anterior', cal_next='Mes siguiente',
  sm_k='Su estadía', sm_go='Pedir estas fechas en privado', sm_clr='Borrar fechas',
  sm_note='Valores por noche para la casa entera, en reales, iguales a los de Airbnb. Estimación sujeta a confirmación. Depósito de garantía y servicios extra aparte.',
  rs_k='Cómo funciona', rs_h='Del primer mensaje al check-in',
  rs=[('Escríbanos en privado', 'Un mensaje alcanza. Atención directa, sin intermediarios.'), ('Fechas y perfil de la estadía', 'Período y lo que imagina para esos días.'),
      ('Disponibilidad y condiciones', 'Respondemos con la propuesta y los servicios adecuados.'), ('Contrato y reserva', 'Contrato de alquiler temporario y confirmación de las fechas.'),
      ('Check-in personalizado', 'Recepción en la casa y recorrido por cada ambiente.')],
  lc_k='Ubicación', lc_h='Jurerê Internacional, la dirección correcta.',
  lc_p='El barrio más buscado de la Isla de Santa Catarina: restaurantes, beach clubs y la vida de Jurerê. La dirección exacta se envía al confirmar la reserva.',
  lc=[('40 min', 'Aeropuerto de Florianópolis'), ('24h', 'Concierge'), ('Privada', 'La casa entera'), ('Directo', 'Sin intermediarios')],
  lc_alt='Jardín y piscina de la DOMUS', lc_map='Ver Jurerê Internacional en el mapa',
  fq_k='Preguntas frecuentes', fq_h='Información esencial', fq_p='¿No encontró su pregunta? Escríbanos en privado.',
  faq=[('¿Cómo funciona la reserva?', 'Las reservas se realizan exclusivamente por contacto directo. Escríbanos en privado para verificar disponibilidad y recibir toda la información.'),
       ('¿Cuál es la estadía mínima?', 'La estadía mínima varía según la época del año. El calendario muestra el mínimo de cada fecha; ante la duda, escríbanos en privado.'),
       ('¿Hay servicios incluidos?', 'La casa incluye limpieza regular durante la estadía y asistencia. Chef privado, concierge 24h y transfer están disponibles a pedido.'),
       ('¿Se aceptan mascotas?', 'Cada solicitud se evalúa de forma individual. Consúltenos las condiciones.'),
       ('¿Cómo es el check-in?', 'Check-in personalizado, con recorrido completo de la casa e instrucciones de uso. Horarios acordados al reservar.'),
       ('¿La casa está disponible para eventos?', 'Previa evaluación y aprobación. Celebraciones privadas y encuentros corporativos se analizan caso por caso.')],
  ct_k='Contacto', ct_h='Hable con nosotros en reserva.', ct_p='Indíquenos el período y el perfil de la estadía. La respuesta llega por WhatsApp, con disponibilidad y condiciones.',
  f_nome='Nombre', f_hosp='Huéspedes', f_per='Período deseado', f_per_ph='Ej.: 12/02 al 17/02', f_msg='Mensaje', f_msg_ph='Celebración, familia, empresa...',
  f_send='Enviar por WhatsApp', f_err='Complete nombre y período.',
  fn_k='Temporada 2026/27', fn_p='El lugar donde lo extraordinario es el estándar. No es para cualquiera, y así está bien.',
  ft_about='Mansión de temporada en Jurerê Internacional · Florianópolis · Brasil', ft_rights='© 2026 DOMUS Jurerê · Todos los derechos reservados.', ft_credit='Fotos y video reales de la casa.',
  ft_wa='WhatsApp · reservas en privado', lb_close='Cerrar', lb_prev='Anterior', lb_next='Siguiente', lb_aria='Galería de la suite',
  js=dict(wa_hi='Hola, quiero saber más sobre la Domus Jurerê.', wa_form='Hola, llegué por el sitio de DOMUS Jurerê.', wa_nome='Nombre', wa_per='Período', wa_hosp='Huéspedes', wa_msg='Mensaje',
          wa_datas='Hola, llegué por el sitio de DOMUS Jurerê y quiero estas fechas:', wa_entrada='Llegada', wa_saida='Salida', wa_est='Valor estimado en el sitio', wa_oc='Interés:',
          su_alt='Suite', su_fotos='fotos', su_ver='Ver fotos', su_master='suite master',
          su_names=dict(zeus='Búzios', poseidon='Langosta', hera='Dorado', dionisio='Anchoa', athena='Raya', artemis='Pulpo', apollo='Estrella de mar', aphrodite='Caballito de mar'),
          s_zeus='La suite master. Araña de cristal y bañera de hidromasaje.', s_poseidon='Madera, luz natural y salida a la terraza.',
          s_artemis='Luz natural, mesa para el desayuno y tonos claros.', s_apollo='Araña de cristal y baño en granito.', s_hera='Cortinas doradas y la luz de la mañana.',
          s_dionisio='Arañas de cristal y una atmósfera serena.', s_aphrodite='Granito, espejos e iluminación indirecta.', s_athena='Tonos claros, TV y baño en granito.',
          sm_empty='Elija la llegada', sm_out='Ahora, la salida', sm_noites='noches', sm_noite='noche', sm_media='promedio por noche', sm_tot='estimado',
          sm_min='Este período requiere un mínimo de {n} noches.', sm_res='Hay noches reservadas en el intervalo. Elija otras fechas.',
          cal_upd='Disponibilidad actualizada el {d}, igual que en Airbnb.', cal_err='Calendario no disponible en este momento. Escríbanos en privado para fechas y valores.',
          cal_resv='Reservado', cal_resv_short='reservado',
          months=['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'], dows=['D', 'L', 'M', 'M', 'J', 'V', 'S']),
),
}

AREA_IMG = ['casa/sala-lareira.jpg', 'pedireito.jpg', 'casa/jantar-b.jpg', 'casa/sala-estar.jpg', 'casa/cozinha.jpg', 'casa/area-gourmet.jpg', 'jardim.jpg']
GAL_IMG = [('casa/piscina-b.jpg', ''), ('casa/porta-entrada.jpg', ' t'), ('casa/area-externa.jpg', ''), ('lustre.jpg', ' t'), ('casa/jantar.jpg', ''),
           ('casa/escada-hall.jpg', ' t'), ('casa/jardim-piscina.jpg', ''), ('piscina-mesa.jpg', ' t'), ('casa/sala-escada.jpg', '')]
OC_IMG = ['casa/piscina.jpg', 'casa/jantar.jpg', 'casa/sala-lareira.jpg', 'externa.jpg']
CHIP_HREF = ['#suites', '#piscina', '#mansao', '#servicos', '#servicos', '#ocasioes', '#ocasioes', '#ocasioes', '#datas']
ICONS = ['<svg viewBox="0 0 24 24" fill="none" stroke="#0B3D6B" stroke-width="1.8" stroke-linecap="round"><path d="M6 13a6 6 0 1 1 12 0v4H6z"/><path d="M4 20h16M12 4v3"/></svg>',
         '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>',
         '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 16v-4l2-5h14l2 5v4z"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/></svg>']
LEG = ['#fff', '#D6EAF7', '#FFF0A3', '#FFD400', 'repeating-linear-gradient(135deg,#C4DCEE 0 3px,#EEF6FC 3px 7px)']


CUR = ' aria-current="page"'
MES = ' data-mes="1"'


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def page(k):
    t = S[k]
    wa = f'href="{WA}" target="_blank" rel="noopener"'
    nav = ''.join(f'<a href="#{h}">{t[n]}</a>' for h, n in [('mansao', 'nv_mansao'), ('suites', 'nv_suites'), ('piscina', 'nv_piscina'), ('galeria', 'nv_galeria'), ('datas', 'nv_datas'), ('faq', 'nv_faq')])
    langs = ''.join(f'<a href="{S[x]["path"]}" hreflang="{S[x]["lang"]}" lang="{S[x]["lang"]}"{CUR if x == k else ""}>{x.upper()}</a>' for x in ('pt', 'en', 'es'))
    langs = f'<nav class="langs" aria-label="{t["lang_aria"]}">{langs}</nav>'
    arrows = lambda r: f'<div class="arrows" data-for="{r}"><button type="button" aria-label="{t["prev"]}">←</button><button type="button" aria-label="{t["next"]}">→</button></div>'
    pre_tiles = ''.join(f'<div class="pt" style="--i:{i};--g:{tl["w"]}"><svg viewBox="0 0 {tl["w"]} {tl["h"]}" aria-hidden="true">{tl["inner"]}</svg></div>' for i, tl in enumerate(TILES))
    ld = {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "DOMUS.JURERE", "description": t['ld_desc'], "url": t['canonical'],
          "image": "https://domusjurere.com/img/casa/fachada-piscina-drone.jpg", "logo": "https://domusjurere.com/img/logo-domus-azulejos.svg",
          "numberOfRooms": 9, "priceRange": "R$ 4.500 – R$ 11.000 por noite", "petsAllowed": t['ld_pets'], "checkinTime": "15:00",
          "hasMap": "https://maps.google.com/?q=Jurer%C3%AA+Internacional,+Florian%C3%B3polis,+SC",
          "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in (t['pb'][0][0], t['sv'][0][0], t['sv'][1][0])],
          "address": {"@type": "PostalAddress", "addressLocality": "Florianópolis", "addressRegion": "SC", "addressCountry": "BR"},
          "sameAs": ["https://www.instagram.com/domus.jurere"]}
    ld_s = json.dumps(ld, ensure_ascii=False, separators=(',', ':'))
    # nome do site para o Google: só na home da raiz (PT)
    site_ld = ('<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "@id": "https://domusjurere.com/#website",
               "url": "https://domusjurere.com/", "name": "Domus Jurerê", "alternateName": ["DOMUS.JURERE", "domusjurere.com"],
               "inLanguage": ["pt-BR", "en", "es"]}, ensure_ascii=False, separators=(',', ':')) + '\n</script>\n') if k == 'pt' else ''
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t['lang'],
                         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]}, ensure_ascii=False)
    js = dict(t['js']); js['locale'] = t['locale']
    alt = ''.join(f'<link rel="alternate" hreflang="{h}" href="https://domusjurere.com{S[x]["path"]}">' for x, h in (('pt', 'pt-BR'), ('en', 'en'), ('es', 'es'))) + \
          '<link rel="alternate" hreflang="x-default" href="https://domusjurere.com/">'
    og_alts = ''.join(f'<meta property="og:locale:alternate" content="{S[x]["og_locale"]}">' for x in S if x != k)
    return f'''<!doctype html>
<html lang="{t['lang']}" data-lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{esc(t['desc'])}">
<link rel="canonical" href="{t['canonical']}">
{alt}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#1B6CA8">
<meta property="og:type" content="website">
<meta property="og:url" content="{t['canonical']}">
<meta property="og:site_name" content="Domus Jurerê">
<meta property="og:locale" content="{t['og_locale']}">
{og_alts}
<meta property="og:title" content="{esc(t['og_title'])}">
<meta property="og:description" content="{esc(t['og_desc'])}">
<meta property="og:image" content="https://domusjurere.com/img/og-domus-3e.jpg">
<meta property="og:image:secure_url" content="https://domusjurere.com/img/og-domus-3e.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t['og_alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(t['og_title'])}">
<meta name="twitter:description" content="{esc(t['og_desc'])}">
<meta name="twitter:image" content="https://domusjurere.com/img/og-domus-3e.jpg">
{site_ld}<script type="application/ld+json">
{ld_s}
</script>
<script type="application/ld+json">
{faq_ld}
</script>
<script>try{{if(sessionStorage.getItem('domus_pre')||matchMedia('(prefers-reduced-motion:reduce)').matches)document.documentElement.classList.add('no-pre')}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Work+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="/img/casa/fachada-piscina-drone.jpg" fetchpriority="high">
<link rel="stylesheet" href="/css/domus-3e.css?v=3">
<script type="speculationrules">{{"prerender":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":["/*.pdf","/*.zip","/video/*","/audio/*","/parceiros/videos/*"]}}}},{{"not":{{"selector_matches":"[target=_blank], [download]"}}}}]}},"eagerness":"moderate"}}]}}</script>
<script defer src="/js/medicao.js"></script>
</head>
<body>
<div id="pre" role="presentation" title="{t['skip']}"><div class="lk">{pre_tiles}</div><div class="tg">JURERÊ INTERNACIONAL</div></div>
<header id="hd">
 <a class="logo" href="#top" aria-label="DOMUS Jurerê Internacional"><img src="/img/logo-domus-azulejos.svg" alt="DOMUS Jurerê Internacional" width="408" height="57"></a>
 <nav aria-label="{t['nav_aria']}">{nav}</nav>
 <div class="hd-r">{langs}<a class="btn sol wa-link" {wa}>{t['cta']} <span class="ar">→</span></a></div>
 <button class="burger" id="burger" type="button" aria-label="{t['menu']}" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
</header>
<div class="mnav" id="mnav">{nav}<a href="#contato">{t['nv_cont']}</a><a class="btn sol wa-link" {wa}>{t['cta']} →</a>{langs}</div>

<main id="top">
<section class="hero" id="hero">
 <div class="sl on"><img src="/img/casa/fachada-piscina-drone.jpg" alt="{esc(t['alt_h1'])}" fetchpriority="high" style="object-position:50% 60%"></div>
 <div class="sl"><img src="/img/casa/piscina.jpg" alt="{esc(t['alt_h2'])}" loading="lazy"></div>
 <div class="sl"><img src="/img/casa/fachada-frente-drone.jpg" alt="{esc(t['alt_h3'])}" loading="lazy" style="object-position:50% 45%"></div>
 <div class="sl"><img src="/img/casa/sala-lareira.jpg" alt="{esc(t['alt_h4'])}" loading="lazy"></div>
 <div class="sun" aria-hidden="true"></div><div class="tile" aria-hidden="true"></div>
 <div class="tx">
  <div class="badge"><i></i>{t['badge']}</div><br>
  <span class="kick">{t['hero_k']}</span>
  <h1>{t['hero_h1']}</h1>
  <p>{t['hero_p']}</p>
  <div class="ctas"><a class="btn sol wa-link" {wa}>{t['cta']} <span class="ar">→</span></a><a class="btn gl" href="#datas">{t['hero_cta2']}</a></div>
 </div>
 <div class="hbar" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>
</section>

<div class="chips"><div class="rail">
 {''.join(f'<a href="{h}">{c}</a>' for h, c in zip(CHIP_HREF, t['chips']))}
</div></div>

<section class="bg-l band" id="mansao">
 <div class="wrap">
  <div class="man">
   <div class="rv">
    <span class="kick">{t['carta_k']}</span>
    <h2 class="h2">{t['carta_h']}</h2>
    <p class="big">{t['carta_p']}</p>
    <div class="ctas" style="margin-top:28px"><a class="btn az" href="#ambientes">{t['carta_cta']} <span class="ar">→</span></a></div>
   </div>
   <div class="pics rv">
    <div class="ph"><img src="/img/casa/fachada-frente-drone.jpg" alt="{esc(t['cap_fachada'])}" loading="lazy" style="object-position:40% 50%"><span class="cap">{t['cap_fachada']}</span></div>
    <div class="ph"><img src="/img/casa/lustre-escada.jpg" alt="{esc(t['cap_escada'])}" loading="lazy"><span class="cap">{t['cap_escada']}</span></div>
   </div>
  </div>
  <div class="nums">
   <div class="rv"><b>8</b><span>{t['n_suites']}</span></div>
   <div class="rv"><b>9</b><span>{t['n_quartos']}</span></div>
   <div class="rv"><b>800<em>m²</em></b><span>{t['n_area']}</span></div>
   <div class="rv"><b>600<em>m²</em></b><span>{t['n_terreno']}</span></div>
   <div class="rv"><b>4</b><span>{t['n_vagas']}</span></div>
   <div class="rv"><b>40<em>min</em></b><span>{t['n_aero']}</span></div>
  </div>
 </div>
</section>

<section id="ambientes">
 <div class="wrap head rv"><div><span class="kick">{t['amb_k']}</span><h2>{t['amb_h']}</h2></div>{arrows('r-amb')}</div>
 <div class="rail" id="r-amb">
  {''.join(f'<a class="area" href="#galeria"><img src="/img/{im}" alt="" loading="lazy"><span class="n">{i+1:02d}</span><div><h3>{a}</h3><p>{b}</p></div></a>' for i, (im, (a, b)) in enumerate(zip(AREA_IMG, t['a'])))}
 </div>
</section>

<section class="dk deep band" id="filme">
 <div class="wrap film">
  <div class="rv">
   <span class="kick">{t['film_k']}</span>
   <h2 class="h2">{t['film_h']}</h2>
   <p class="lead">{t['film_p']}</p>
   <ul>{''.join(f'<li>{x}</li>' for x in t['film_li'])}</ul>
   <div class="ctas" style="margin-top:30px"><a class="btn sol wa-link" {wa}>{t['cta2']} <span class="ar">→</span></a></div>
  </div>
  <div class="vw rv"><div class="vb"><video src="/video/domus-reel.mp4" poster="/video/poster.jpg" autoplay muted loop playsinline preload="none"></video></div></div>
 </div>
</section>

<section id="suites" style="padding-block:clamp(10px,1.2vw,16px) 0">
 <div class="dk band monst" style="padding-block:clamp(64px,8vw,112px)">
  <div class="wrap head rv"><div><span class="kick">{t['su_k']}</span><h2>{t['su_h']}</h2><p class="lead">{t['su_p']}</p></div>{arrows('r-su')}</div>
  <div class="rail" id="r-su"></div>
 </div>
</section>

<section class="pool" id="piscina">
 <div class="wrap">
  <div class="ph rv"><img src="/img/piscina-cima.jpg" alt="{esc(t['pool_alt'])}" loading="lazy" style="object-position:40% 55%"></div>
  <div class="card rv">
   <span class="kick">{t['pool_k']}</span>
   <h2>{t['pool_h']}</h2>
   <p>{t['pool_p']}</p>
   <div class="ben">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['pb'])}</div>
  </div>
 </div>
</section>

<section id="galeria" style="padding-top:clamp(110px,12vw,170px)">
 <div class="wrap head rv"><div><span class="kick">{t['gal_k']}</span><h2>{t['gal_h']}</h2></div>{arrows('r-gal')}</div>
 <div class="rail" id="r-gal">
  {''.join(f'<div class="gal{c}"><img src="/img/{im}" alt="{esc(a)}" loading="lazy"></div>' for (im, c), a in zip(GAL_IMG, t['gal_alt']))}
 </div>
</section>

<section class="bg-l band palm" id="servicos">
 <div class="wrap">
  <div class="head rv"><div><span class="kick">{t['sv_k']}</span><h2>{t['sv_h']}</h2></div></div>
  <div class="steps">
   {''.join(f'<div class="step rv"><span class="ic">{ic}</span><div><h3>{a}</h3><p>{b}</p></div></div>' for ic, (a, b) in zip(ICONS, t['sv']))}
  </div>
 </div>
</section>

<section id="ocasioes">
 <div class="wrap head rv"><div><span class="kick">{t['oc_k']}</span><h2>{t['oc_h']}</h2></div>{arrows('r-oc')}</div>
 <div class="rail" id="r-oc">
  {''.join(f'<a class="oc oc-link" data-oc="{esc(o[1])}"{MES if i == 0 else ""} href="#datas"><img src="/img/{im}" alt="" loading="lazy"><div><span class="k{" r" if i in (0, 3) else ""}">{o[0]}</span><h3>{o[1]}</h3><p>{o[2]}</p></div></a>' for i, (im, o) in enumerate(zip(OC_IMG, t['oc'])))}
 </div>
</section>

<section class="dk deep band wv" id="datas">
 <div class="wrap">
  <div class="head rv" style="margin-bottom:0"><div><span class="kick">{t['cl_k']}</span><h2>{t['cl_h']}</h2><p class="lead">{t['cl_p']}</p></div></div>
  <div class="legend">{''.join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in zip(LEG, t['lg']))}</div>
  <div class="calwrap">
   <div class="calbox">
    <div class="months" id="months"></div>
    <div class="calnav"><button type="button" id="calPrev" aria-label="{t['cal_prev']}">‹</button><button type="button" id="calNext" aria-label="{t['cal_next']}">›</button></div>
   </div>
   <aside class="sum" aria-live="polite">
    <div class="k">{t['sm_k']}</div>
    <div class="dt" id="smDt">{t['js']['sm_empty']}</div>
    <div class="nn" id="smNn"></div>
    <div class="tot" id="smTot" hidden></div>
    <div class="avg" id="smAvg"></div>
    <div class="warn" id="smWarn" hidden></div>
    <a class="btn az" id="smGo" {wa}>{t['sm_go']} <span class="ar">→</span></a>
    <button class="clr" id="smClr" type="button" hidden>{t['sm_clr']}</button>
    <div class="note">{t['sm_note']}</div>
   </aside>
  </div>
  <div class="upd" id="calUpd"></div>
 </div>
</section>

<section id="reserva">
 <div class="wrap">
  <div class="head rv"><div><span class="kick">{t['rs_k']}</span><h2>{t['rs_h']}</h2></div></div>
  <ol class="tl">{''.join(f'<li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in t['rs'])}</ol>
 </div>
</section>

<section id="localizacao" style="padding-top:0">
 <div class="wrap loc">
  <div class="ph rv"><img src="/img/casa/jardim-piscina.jpg" alt="{esc(t['lc_alt'])}" loading="lazy"></div>
  <div class="bx rv">
   <div><span class="kick">{t['lc_k']}</span><h2 class="h2" style="color:#fff">{t['lc_h']}</h2>
   <p>{t['lc_p']}</p>
   <p><a href="https://maps.google.com/?q=Jurer%C3%AA+Internacional,+Florian%C3%B3polis,+SC" target="_blank" rel="noopener" style="text-decoration:underline;color:#fff">{t['lc_map']} →</a></p></div>
   <ul>{''.join(f'<li><b>{a}</b>{b}</li>' for a, b in t['lc'])}</ul>
  </div>
 </div>
</section>

<section class="bg-l band wave" id="faq">
 <div class="wrap faq">
  <div class="rv"><span class="kick">{t['fq_k']}</span><h2 class="h2">{t['fq_h']}</h2><p class="lead">{t['fq_p']}</p></div>
  <div id="faqList">{''.join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(t['faq']))}</div>
 </div>
</section>

<section class="dk band pl" id="contato" style="overflow:hidden;margin-top:clamp(10px,1.2vw,16px)">
 <div class="ct-sh" aria-hidden="true"></div><div class="ct-sh2" aria-hidden="true"></div>
 <div class="wrap ct">
  <div class="rv">
   <span class="kick">{t['ct_k']}</span>
   <h2 class="h2">{t['ct_h']}</h2>
   <p class="lead">{t['ct_p']}</p>
   <div class="ctas" style="margin-top:26px"><a class="btn sol wa-link" {wa}>{t['cta']} <span class="ar">→</span></a></div>
  </div>
  <form class="form rv" id="form" novalidate>
   <label>{t['f_nome']}<input id="fNome" name="nome" autocomplete="name" required></label>
   <label>{t['f_hosp']}<input id="fHosp" name="hospedes" inputmode="numeric"></label>
   <label class="full">{t['f_per']}<input id="fPer" name="periodo" required placeholder="{esc(t['f_per_ph'])}"></label>
   <label class="full">{t['f_msg']}<textarea id="fMsg" name="mensagem" placeholder="{esc(t['f_msg_ph'])}"></textarea></label>
   <div class="send"><a class="btn sol" id="fSend" {wa}>{t['f_send']} <span class="ar">→</span></a><span class="err" id="fErr" role="alert" hidden>{t['f_err']}</span></div>
  </form>
 </div>
</section>

<section class="final yel band" style="margin-top:clamp(10px,1.2vw,16px)">
 <div class="wrap">
  <span class="kick">{t['fn_k']}</span>
  <div class="mega rv">DOMUS<span>.</span></div>
  <p>{t['fn_p']}</p>
  <a class="btn az wa-link" {wa}>{t['cta2']} <span class="ar">→</span></a>
 </div>
</section>
</main>

<footer>
 <div><a class="flogo" href="#top"><img src="/img/logo-domus-azulejos-azul.svg" alt="DOMUS" width="408" height="57" loading="lazy"><span class="tg">JURERÊ INTERNACIONAL</span></a><p style="margin-top:16px;max-width:34ch">{t['ft_about']}</p></div>
 <nav aria-label="{t['nav_aria']}">{nav}<a href="/playbook/">Playbook</a></nav>
 <nav><a href="https://www.instagram.com/domus.jurere" target="_blank" rel="noopener">@domus.jurere</a><a class="wa-link" {wa}>{t['ft_wa']}</a>{''.join(f'<a href="{S[x]["path"]}" hreflang="{S[x]["lang"]}">{ {"pt": "Português", "en": "English", "es": "Español"}[x] }</a>' for x in ('pt', 'en', 'es') if x != k)}</nav>
 <div class="cr"><span>{t['ft_rights']}</span><span>{t['ft_credit']}</span></div>
</footer>
<a class="btn sol fab wa-link" {wa}>{t['cta']}</a>

<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="{t['lb_aria']}">
 <button class="x" id="lbx" type="button" aria-label="{t['lb_close']}">✕</button><button class="pv" id="lbp" type="button" aria-label="{t['lb_prev']}">‹</button>
 <img id="lbi" src="data:," alt=""><button class="nx" id="lbn" type="button" aria-label="{t['lb_next']}">›</button><div class="cap" id="lbc"></div>
</div>
<script type="application/json" id="i18n">{json.dumps(js, ensure_ascii=False)}</script>
<script src="/js/domus-3e.js?v=3" defer></script>
</body>
</html>
'''


if __name__ == '__main__':
    out = {'pt': ROOT / 'index.html', 'en': ROOT / 'en' / 'index.html', 'es': ROOT / 'es' / 'index.html'}
    # preserva o priceRange atual (vem do sync com o Airbnb)
    for k, p in out.items():
        html = page(k)
        if p.exists():
            m = re.search(r'"priceRange":"[^"]*"', p.read_text())
            if m:
                html = re.sub(r'"priceRange":"[^"]*"', m.group(0), html)
        p.write_text(html)
        print('ok', p.relative_to(ROOT), len(html))
