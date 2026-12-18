#!/usr/bin/env python3
"""Builds felis-natal-2026.ics from events transcribed from the FeLIS Natal archive doc."""
from datetime import date, datetime, timedelta, timezone
import re, sys, unicodedata

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')

D = lambda m,d,y=2026: date(y,m,d)
EV = []
def ev(title, loc, blurb, url, start, end=None, t0=None, t1=None, key=None, seq=0):
    """All-day: start,end are inclusive dates (t0 None). Timed: start date + t0 (+t1 optional)."""
    EV.append(dict(title=title, loc=loc, blurb=blurb, url=url, start=start, end=end, t0=t0, t1=t1, key=key, seq=seq))

T=lambda h,m=0:(h,m)
# ---- Digest 1 ----
ev("28ª Mostra Internacional de Doces & Licores Conventuais","Mosteiro de Alcobaça, Alcobaça","€1 entry. Taste real convent sweets and liqueurs in a UNESCO monastery, a delicious intro to Portuguese Christmas flavours for the whole family.","https://cm-alcobaca.pt/84016/28-mostra-internacional-de-doces-licores-conventuais",D(11,19),D(11,22))
ev("Leiria Natal 2026","Centro Histórico / Jardim Luís de Camões, Leiria","Lights switch on 27 Nov at 21:00. Aldeia do Pai Natal (Santa's Village), Recreio dos Duendes (Elves' Playground), train, carousel, Mercadinho Doce and Parada de Natal: the city's big family Christmas. Full programme still TBA.","https://www.cm-leiria.pt/areas-de-atividade/turismo/leiria-natal",D(11,27),D(2027,1,3) if False else date(2027,1,3))
ev("Óbidos Vila Natal 2026","Cerca do Castelo, Óbidos","Theme: Pinóquio and the world of marionettes. Kids can make their own puppet, write to Pai Natal and go skating. Fri–Sun & holidays 10am–9pm, Mon–Thu 10am–6pm. Closed 25 Dec & 1 Jan. Tickets €12 adult, €8 child (3–11), family from €36. Book a time slot online.","https://obidosvilanatal.pt/en/hours-and-prices",D(11,27),date(2027,1,3))
ev("Natal em Ourém & Fátima: lights & Mercado de Natal","Jardim Le Plessis-Trévise, Ourém (Fátima also gets a Christmas market)","Starts Fri 4 Dec with the light switch-on in Ourém and Fátima. The market runs until 6 Jan, and the garden hosts a regular sound-and-light show. Full programme still to come.","https://www.ourem.pt/camara-aprovou-contratacao-de-iluminacao-de-natal-para-ourem-e-fatima/",D(12,4),date(2027,1,6))
ev("É Natal em Alcobaça","Rossio (in front of the Mosteiro), Alcobaça","Free entry. Casinha do Pai Natal, rides, craft ateliers, storytelling and live music. The Grande Desfile de Natal is Sat 5 Dec at 3:30pm (gathering at the Paços do Concelho from 3pm); the tree lights go on at 5:30pm.","https://cister.fm/e-natal-em-alcobaca-2/",D(12,5),date(2027,1,6),seq=1)
# ---- Digest 2 ----
ev("Leiria Natal: lights switch-on","Centro Histórico, Leiria","The whole city lights up at once to open the season. A magical first night out. Aldeia do Pai Natal and Recreio dos Duendes run until 3 Jan.","https://www.diarioleiria.pt/2026/11/06/ja-ha-data-para-a-inauguracao-das-luzes-de-natal/",D(11,27),t0=T(21))
ev("Leiria Natal rides: Comboio, Roda & Carrossel","Jardim Luís de Camões, Leiria","Opening night 7pm–midnight. After that: Mon–Thu 2–8pm, Fri 2pm–midnight, Sat 11am–midnight, Sun 11am–8pm. The Christmas train is for ages 2–16, and the Ferris wheel (age 3+) gives a view over all the lights. €2 per ride.","https://www.teatrojlsilva.pt/evento/comboio-eletrico-2026",D(11,27),date(2027,1,3))
ev("O Grande Concerto das Estrelas","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free entry (public holiday). A teddy bear, a snowman, reindeer and a gingerbread man sing and dance with simple songs kids can join in with, and Pai Natal arrives for the finale.","https://leiriagenda.cm-leiria.pt/pt/agenda/o-grande-concerto-das-estrelas",D(12,8),t0=T(16),t1=T(18))
for d in [(11,28),(11,29),(12,1),(12,5),(12,6),(12,8),(12,12),(12,13),(12,19),(12,20)]:
    ev("Mercadinho de Natal: Natal à Luz do Mosteiro","Largo do Condestável, Batalha","A cosy village market in the shadow of the Mosteiro, with local crafts, treats and seasonal food cooked by local associations. Open 2–8pm.","https://www.cm-batalha.pt/areas-de-intervencao/cultura/eventos",D(*d),t0=T(14),t1=T(20),key="mercadinho-batalha-%02d%02d"%d)
ev("Natal Encantado, 10th edition (Porto de Mós)","Porto de Mós village","Lights, music, family shows and a market of local makers. The Pai Natal arrival parade is Sat 5 Dec at 2pm from the Central das Artes, and the Desfile de Pais Natal (with classic cars and motorbikes) is Sun 20 Dec at 2:30pm. Casa do Pai Natal is open daily 11am–6pm.","https://www.municipio-portodemos.pt/pages/1942?event_id=4573",D(12,5),date(2027,1,6),seq=1)
# ---- Caldas extra post ----
CAL="https://vadi.agem.pt/eventos/programacao-caldas-rainha-do-natal-2026-2027-caldas-4cb4c74bd3a7"
ev("Caldas, Rainha do Natal (full programme)","Caldas da Rainha","Everything is free. Full Christmas programme with over 3 million LED lights and a 30m tree. See the link for all events.",CAL,D(11,14),date(2027,1,9))
ev("Caldas: Pai Natal arrives","Praça 25 de Abril, Caldas da Rainha","Free. Pai Natal arrives and sets up his house next to the giant tree.",CAL,D(12,1),t0=T(10,30),key="caldas-pai-natal-chega")
for d in [(12,5),(12,6),(12,12),(12,13),(12,19),(12,20)]:
    ev("Caldas: Casa do Pai Natal","Caldas da Rainha","Free. Visit Pai Natal's house, with a Christmas story session at 11:00.",CAL,D(*d),t0=T(10),t1=T(12,30),key="caldas-casa-pai-natal-%02d%02d"%d)
ev("Caldas: free Christmas train","Caldas da Rainha (lit-up streets)","Free train around the lit-up streets, in the afternoons for the public. Donations go to the local firefighters.",CAL,D(12,9),D(12,24))
ev("Caldas: street theatre for kids","Caldas da Rainha","Free. Duendes Perdidos, Jornalistas de Natal and Carteiros do Pai Natal.",CAL,D(12,21),D(12,23))
# ---- Digest 3 ----
MG="https://www.cm-mgrande.pt/viver/cultura/natal-marinha-grande"
ev("Inauguração da Iluminação de Natal (Marinha Grande)","Parque da Cerca (by the giant tree), Marinha Grande","The Câmara moved this from 28 Nov. It is now on the same evening as the Tenda opening. Kids can watch the lights come on with a brass band and a dance crew performing.",MG,D(12,8),t0=T(18),key="marinha-grande-iluminacao",seq=1)
ev("Presépio Tradicional de Filipe Ferreira","Edifício da Resinagem (Museu do Vidro), Marinha Grande","Free. Wed–Fri 10am–1pm & 2–6pm, weekends/holidays 10am–1pm & 2–8pm, closed Mon–Tue. A traditional Portuguese presépio built as a miniature village with over 1,500 pieces. Kids love spotting the tiny details.",MG,D(11,28),date(2027,1,6))
ev("Cortejo de Luzes (Batalha)","Batalha town streets","Free. A lantern procession that local children take part in, as part of Natal à Luz do Mosteiro. The Christmas village is open weekends & holidays 2–8pm.","https://centralpress.pt/page/156609/redacao/2026/11/19/natal-a-luz-do-mosteiro-da-mote-ao-programa-natalicio-do-municipio-da-batalha",D(11,29),t0=T(16,30))
ev("O Pai Natal e a Rainha da Neve","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free (public holiday). A children's play where the elf Floco has to save Christmas from the Snow Queen, and the audience gets to help.","https://leiriagenda.cm-leiria.pt/pt/agenda/o-pai-natal-e-a-rainha-da-neve",D(12,1),t0=T(16),t1=T(18))
ev("Contos que Relembram o Natal","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free. Christmas storytelling by a local Leiria theatre group, sessions at 11am, 2:30pm & 3:30pm each day. More dates 10–18 Dec (see link). Nice for little ones after school or nursery.","https://leiriagenda.cm-leiria.pt/pt/agenda/contos-que-relembram-o-natal",D(12,2),D(12,4))
ev("O Natal Congelado","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free. A musical with original songs where Fada Estrelinha (Little Star Fairy) frees Pai Natal from the Ice Witch.","https://leiriagenda.cm-leiria.pt/pt/agenda/o-natal-congelado",D(12,5),t0=T(16),t1=T(18))
ev("Parada de Natal (Leiria)","Leiria city streets","A parade with music, colour and Christmas characters. Families are invited to join in.","https://www.cm-leiria.pt/municipio/comunicacao/noticias/noticia/espetaculo-piromusical-e-de-luz-e-coro-gospel-abrem-o-leiria-natal-2026",D(12,6),t0=T(15))
ev("Mercadinho de Natal (Guia, Pombal)","Largo do Rossio, Guia (Pombal)","Free. Opens 6 Dec at 10am. A village Christmas market with local crafts, products and activities, run by the local parish.","https://pombal-acontece.cm-pombal.pt/eventos/-209",D(12,6),D(12,20))
ev("Ninfas do Lis & Orquestra Ars Lusitanae","Teatro Stephens, Marinha Grande","€3 (bol.pt or box office). A festive family concert with choir and orchestra, a good late treat for older kids before the 8 Dec holiday.",MG,D(12,7),t0=T(21,30))
for d in [(12,13),(12,19),(12,20),(12,22)]:
    ev("Sopra a tua Bola de Natal (blow your own bauble)","PoeirasGlass studio (by the Museu do Vidro), Marinha Grande","Free, age 10+ with an adult, max 5 people per hour. Kids blow their own glass Christmas bauble with a master glassblower and collect it the next day. Book by 6 Dec at museu.vidro@cm-mgrande.pt.",MG,D(*d),t0=T(15),t1=T(17),key="bola-de-natal-%02d%02d"%d)
# ---- Digest 4 ----
POM_CHEGADA="https://pombal-acontece.cm-pombal.pt/eventos/chegada-do-pai-natal-a-cidade-de-pombal-parada-de-natal-nieQ"
POM_BOSQUE="https://pombal-acontece.cm-pombal.pt/eventos/bosque-encantado-e-casa-do-pai-natal-42Mg"
POM_PISTA="https://pombal-acontece.cm-pombal.pt/eventos/pista-de-gelo-Cdme"
BAT="https://www.cm-batalha.pt/municipe/comunicacao/noticias/noticia/natal-a-luz-do-mosteiro-da-mote-ao-programa-natalicio-do-municipio-da-batalha"
ev("Mira Market: Christmas Edition","Casa da Cultura, Mira de Aire","Free (public holiday). A Christmas edition of the local market, an easy holiday-morning outing close to home.","https://www.municipio-portodemos.pt/pages/1290?event_id=4598",D(12,1),t0=T(10),t1=T(19),key="mira-market-christmas-edition")
ev("Chegada do Pai Natal | Parada de Natal (Pombal)","Jardim do Cardal, Pombal","Free. Pai Natal officially arrives in town with a parade of music and themed characters.",POM_CHEGADA,D(12,5),t0=T(17,30),t1=T(20),key="chegada-pai-natal-pombal")
ev("Bosque Encantado e Casa do Pai Natal","Jardim das Tílias (Largo do Cardal), Pombal","Free. Kids follow a lit-up enchanted forest all the way to Pai Natal's house. Casa do Pai Natal daily 2:30–8pm (24 & 31 Dec 10am–4pm, closed 25 Dec & 1 Jan). A free Comboio de Natal also leaves from Jardim do Cardal.",POM_BOSQUE,D(12,5),date(2027,1,3),key="bosque-encantado-pombal")
ev("Pista de Gelo & Natal Divertido (Pombal)","Largo da Biblioteca, Pombal","Listed as free entry, age 6+. Mon–Thu 2–8pm, Fri 2–10pm, Sat–Sun 10am–10pm. An ice rink with a Christmas funfair around it.",POM_PISTA,D(12,5),date(2027,1,3),key="pista-de-gelo-pombal")
for d in [(12,6),(12,13),(12,20)]:
    ev("Kids' cinema (Batalha)","Auditório Municipal, Batalha","Free family cinema as part of Natal à Luz do Mosteiro, alongside the Auto de Natal weekends.",BAT,D(*d),t0=T(11),key="cinema-batalha-%02d%02d"%d)
ev("Um Bebé com alma e luz doce","Teatro Miguel Franco, Leiria","Ticketed. A Christmas cello concert for babies aged 0–36 months, with families sitting on stage. No entry once it starts.","https://leiriagenda.cm-leiria.pt/pt/agenda/um-bebe-com-alma-e-luz-doce",D(12,6),t0=T(10),key="um-bebe-com-alma-e-luz-doce")
ev("Tenda de Animação de Natal & Pista de Gelo (Marinha Grande)","Parque da Cerca, Marinha Grande","Opens 8 Dec (activities to 24 Dec, ice rink to 3 Jan). Mon–Thu 2–8pm, Fri 2–10pm, Sat 11am–10pm, Sun/holidays 11am–8pm. A treetop course, Casa do Pai Natal, giant games, ateliers and an ice slide.",MG,D(12,8),date(2027,1,3),key="tenda-pista-marinha-grande")
ev("O Gato Tagarela","Parque da Cerca, Marinha Grande","Opening-day show at the Tenda de Animação de Natal.",MG,D(12,8),t0=T(15,30),key="gato-tagarela-1208")
ev("Heróis do Presépio","Parque da Cerca, Marinha Grande","Opening-day show at the Tenda de Animação de Natal.",MG,D(12,8),t0=T(17),key="herois-do-presepio-1208")
for d in [(12,12),(12,19)]:
    ev("Teatro de Natal «A Zebra do Pai Natal»","Biblioteca Municipal Afonso Lopes Vieira, Leiria","Free, no booking. A family play based on a book by a local author.","https://leiriagenda.cm-leiria.pt/pt/agenda/teatro-de-natal-a-zebra-do-pai-natal",D(*d),t0=T(16),key="zebra-do-pai-natal-%02d%02d"%d)
ev("Parada de Natal (Marinha Grande)","Parque da Cerca, Marinha Grande","The parade brings Pai Natal to town, ahead of the Tic Tac Natal show.",MG,D(12,12),t0=T(15,30),key="parada-natal-marinha-grande-1212")
ev("Tic Tac Natal","Parque da Cerca (Tenda de Espetáculos), Marinha Grande","A boy finds a music box with the Spirit of Christmas trapped inside.",MG,D(12,12),t0=T(17,30),key="tic-tac-natal-1212")
for d in [(12,12),(12,13),(12,19),(12,20)]:
    ev("Mercadinho de Natal + Visita do Pai Natal (Vieira de Leiria)","Largo da República, Vieira de Leiria","A seaside village market with visits from Pai Natal. Magic show at 3pm on 13 & 19 Dec.",MG,D(*d),key="mercadinho-vieira-leiria-%02d%02d"%d)
ev("A Festa de Natal dos Monstros das Emoções","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free. The emotion monsters build a Christmas Tree of Emotions, with songs, slapstick and a secret-santa swap.","https://leiriagenda.cm-leiria.pt/pt/agenda/a-festa-de-natal-dos-monstros-das-emocoes",D(12,13),t0=T(16),t1=T(18),key="monstros-das-emocoes-1213")
ev("Os Guardiões do Natal","Parque da Cerca (Tenda de Espetáculos), Marinha Grande","A family Christmas show, followed later by a film-soundtracks concert.",MG,D(12,13),t0=T(15,30),key="guardioes-do-natal-marinha-1213")
ev("Film Soundtracks Concert (Marinha Grande)","Parque da Cerca (Tenda de Espetáculos), Marinha Grande","A concert of film music that opens with a children's choir, after Os Guardiões do Natal.",MG,D(12,13),t0=T(17),key="film-soundtracks-marinha-1213")
# ---- Extra post: Leiria drone show (2 Dec 2026) ----
ev("Drone show: A Energia do Natal Está no Ar (Iberdrola, 500 drones)","Leiria (exact spot TBA on Iberdrola Portugal's Instagram @iberdrolapt)","About 500 drones with music, ~8 minutes, open to the public; no tickets mentioned. A countdown display is at the venue on the day. Exact spot to be posted on Instagram: https://www.instagram.com/iberdrolapt/","https://www.nit.pt/fora-de-casa/na-cidade/este-super-espetaculo-de-drones-vai-percorrer-o-pais-durante-o-natal",D(12,6),t0=T(19,30),t1=T(19,45),key="leiria-drones-iberdrola")
# ---- Digest 5 ----
NAZ="https://canalalentejo.sapo.pt/natal-e-na-nazare-luz-tradicao-e-animacao-para-toda-a-familia/"
ev("Inauguração da iluminação de Natal (Nazaré) + mini parade","Nazaré seafront","Free. The seafront lights go on, with a mini parade, ahead of the main Parada de Natal on 12 Dec.",NAZ,D(12,5),t0=T(18),key="iluminacao-nazare-1205")
ev("Parada de Natal (Nazaré)","Nazaré seafront","Free. A Christmas parade by the sea, billed as aimed at families.",NAZ,D(12,12),t0=T(17),key="parada-natal-nazare-1212")
ev("Presépios da Nazaré","Nazaré: Tanques Municipais (Sítio) and Centro Cultural","Presépio Gigante com Figuras em Miniatura until 7 Jan, 9am–6pm (Tanques Municipais, Sítio). 17th Presépios Tradicionais da Nazaré exhibition 6 Dec–6 Jan, 9am–5pm (Centro Cultural).",NAZ,D(12,6),date(2027,1,7),key="presepios-nazare")
for t0,key in [(T(11),"hexe-nazare-1213-1100"),(T(15),"hexe-nazare-1213-1500")]:
    ev('Kids\' film: "Hexe: O Reino da Magia"',"Cine-Teatro, Nazaré","Free screening, as part of Nazaré's Christmas programme.",NAZ,D(12,13),t0=t0,key=key)
ev("Mercado de Natal do Sítio (opens)","Largo do Santuário (Sítio), Nazaré","The clifftop Christmas market opens, with cooking workshops and Christmas story sessions. Opening time 3pm; later days not listed.",NAZ,D(12,11),t0=T(15),key="mercado-sitio-nazare-opens")
for d in [(12,11),(12,12),(12,13)]:
    ev("Aldeia Natal Famalicão","Largo da Eira, Famalicão (Nazaré)","A Christmas village in Famalicão, 3–10pm.",NAZ,D(*d),t0=T(15),t1=T(22),key="aldeia-natal-famalicao-%02d%02d"%d)
ev("Um Natal Solidário","Pavilhão Gimnodesportivo, Nazaré","From 3pm. Mini Show Bluey (€7 ages 2–12 / €10 ages 13+), Lemon Kids, bouncy castles and mascots. Part of the money goes to the children's shelter A Casinha.",NAZ,D(12,19),t0=T(15),key="um-natal-solidario-nazare")
ev("Chegada do Pai Natal (Ourém)","Jardim Le Plessis-Trévise (by the Tenda de Natal), Ourém","Pai Natal arrives at the council's Christmas tent.","https://ttv.pt/luzes-e-chegada-do-pai-natal-abrem-celebracoes-natalicias-em-ourem/",D(12,8),t0=T(15,30),key="chegada-pai-natal-ourem")
ev("Chegada do Pai Natal (Fátima)","Fátima","Fátima also gets its own Pai Natal arrival on 8 Dec; time not given.","https://ttv.pt/luzes-e-chegada-do-pai-natal-abrem-celebracoes-natalicias-em-ourem/",D(12,8),key="chegada-pai-natal-fatima")
FAT="https://mediotejo.net/ourem-e-fatima-celebram-o-natal-com-mercados-espetaculos-e-incentivos-ao-comercio-local/"
ev("Fátima Cidade Natal","Salão Paroquial, Fátima (new venue this year)","Christmas shows, music and theatre, 5–20 Dec.",FAT,D(12,5),D(12,20),key="fatima-cidade-natal")
for d in [(12,8),(12,12),(12,13),(12,19),(12,20)]:
    ev("Bazar de Natal + Mercado de Bagageiras (Fátima)","Salão Paroquial, Fátima","Bazaar and car-boot market, 10am–7pm.",FAT,D(*d),t0=T(10),t1=T(19),key="bazar-fatima-%02d%02d"%d)
ev("Concerto de Natal do Santuário","Centro Pastoral de Paulo VI, Fátima","Free. About 100 singers from the Ensemble Vocal Pro Musica; the audience is invited to sing along.","https://www.fatima.pt/pt/news/concerto-de-natal-oferece-tempo-de-encontro-partilha-e-esperanca",D(12,20),t0=T(17),key="concerto-natal-santuario-fatima")
ev("No Reino Encantado – Opereta Disney","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free. Disney songs with the Little Mermaid, Rapunzel and the Ice Queen, and the children help save the day.","https://leiriagenda.cm-leiria.pt/pt/agenda/no-reino-encantado-opereta-disney",D(12,19),t0=T(16),t1=T(18),key="reino-encantado-opereta-disney")
ev("Arte Xávega boat rides","Parque da Cerca lake, Marinha Grande","Free rides in the traditional Arte Xávega fishing boats, 2–6pm.","https://www.diarioleiria.pt/2026/11/23/pista-de-gelo-e-arborismo-marcam-natal-na-marinha-grande/",D(12,18),D(12,23),key="arte-xavega-marinha-grande")
ev("Natal na Piscina","Piscinas Municipais, Pombal","Free. Pai Natal at the pool, with mascots and bouncy castles. It ends with Pai Natal handing out sweets.","https://pombal-acontece.cm-pombal.pt/eventos/natal-na-piscina-y4C0",D(12,17),D(12,23),key="natal-na-piscina-pombal")
PDM="https://www.municipio-portodemos.pt/pages/1942?event_id=4573"
ev("Pai Natal arrival parade (Porto de Mós)","from the Central das Artes, Porto de Mós","The Pai Natal arrival parade, part of Natal Encantado.",PDM,D(12,5),t0=T(14),key="pai-natal-parade-porto-de-mos-1205")
ev("Desfile de Pais Natal (Porto de Mós)","Porto de Mós","A Santa parade, with classic cars and motorbikes, part of Natal Encantado.",PDM,D(12,20),t0=T(14,30),key="desfile-pais-natal-porto-de-mos-1220")
ALC="https://cister.fm/e-natal-em-alcobaca-2/"
ev("Grande Desfile de Natal (Alcobaça)","from the Paços do Concelho to the Mosteiro, Alcobaça","Gathering at the Paços do Concelho from 3pm; parade at 3:30pm.",ALC,D(12,5),t0=T(15,30),key="grande-desfile-alcobaca-1205")
ev("Árvore de Natal lights (Alcobaça)","Alcobaça","The Christmas tree lights go on after the Grande Desfile.",ALC,D(12,5),t0=T(17,30),key="arvore-natal-lights-alcobaca-1205")
# ---- Digest 6 ----
PDM_WKND="https://www.municipio-portodemos.pt/pages/1957?event_id=4573"
ev("Natal Encantado: clowns","Tenda Natal / Praça Arménio Marques, Porto de Mós","Free clown show, part of the Natal Encantado weekend.",PDM_WKND,D(12,12),t0=T(11),key="natal-encantado-clowns-1212")
ev("Natal Encantado: Nós de Natal (Scouts' workshop)","Tenda Natal / Praça Arménio Marques, Porto de Mós","Free Scouts' Christmas workshop, part of the Natal Encantado weekend.",PDM_WKND,D(12,12),t0=T(14,30),key="natal-encantado-nos-de-natal-1212")
ev("Zespantalho Encontra a Aldeia Vestida de Natal","Tenda Natal / Praça Arménio Marques, Porto de Mós","Free kids' play, part of the Natal Encantado weekend.",PDM_WKND,D(12,12),t0=T(16),key="natal-encantado-zespantalho-1212")
ev("Natal Encantado: magic","Tenda Natal / Praça Arménio Marques, Porto de Mós","Free magic show, part of the Natal Encantado weekend.",PDM_WKND,D(12,13),t0=T(11),key="natal-encantado-magic-1213")
ev("Concerto de Natal (Porto de Mós)","Tenda Natal / Praça Arménio Marques, Porto de Mós","Free Christmas concert, part of the Natal Encantado weekend.",PDM_WKND,D(12,13),t0=T(16),key="natal-encantado-concerto-1213")
ev("A Arte da Natividade: 300 Presépios","Central das Artes, Porto de Mós","Free. 300 nativity scenes, plus the local presépio and Christmas-card contest entries. 10am–12:30pm & 2–5:30pm, closed 25 Dec & 1 Jan. Already open; end date 6 Jan.","https://www.municipio-portodemos.pt/pages/1290?event_id=4611",D(12,7),date(2027,1,6),key="arte-da-natividade-300-presepios")
ev("Mercadinho de Natal de Turquel","church square, Turquel (Alcobaça)","A village Christmas market. Pai Natal visits, and a Mega Dance Christmas class at 5pm.","https://cm-alcobaca.pt/94139/atividades-de-natal-mercadinho-de-natal-de-turquel",D(12,12),t0=T(14),t1=T(20),key="mercadinho-turquel-1212")
ev("Mercadinho de Natal de Turquel","church square, Turquel (Alcobaça)","A village Christmas market. Hora do Conto storytime at 3pm.","https://cm-alcobaca.pt/94139/atividades-de-natal-mercadinho-de-natal-de-turquel",D(12,13),t0=T(10),t1=T(18),key="mercadinho-turquel-1213")
ev("Orfeão de Leiria Christmas concert (Batalha)","Igreja do Mosteiro, Batalha","Free Christmas concert in the monastery church.","https://www.diarioleiria.pt/2026/11/22/atividades-gratuitas-marcam-natal-na-batalha/",D(12,13),t0=T(18,30),key="orfeao-leiria-batalha-1213")
ev("Um Conto de Natal","Palco Leiria Natal (Mercado Sant'Ana), Leiria","Free. A Christmas story told live to music by the Filarmónica do Soutocico, with children from Leiria schools on stage.","https://leiriagenda.cm-leiria.pt/pt/agenda/um-conto-de-natal",D(12,20),t0=T(16),t1=T(18),key="um-conto-de-natal-1220")
ev("Heróis do Presépio (Porto de Mós)","Tenda Natal, Porto de Mós","Free family show with live music, where Tobias the donkey, the manger and the star travel to the future. Pairs with the Desfile de Pais Natal at 2:30pm.",PDM_WKND,D(12,20),t0=T(17),key="herois-do-presepio-porto-de-mos-1220")
ev("Branca de Neve (Porto de Mós)","Tenda Natal, Porto de Mós","Free family play, the day before Heróis do Presépio.",PDM_WKND,D(12,19),t0=T(16),key="branca-de-neve-porto-de-mos-1219")
ev("Passagem de Ano 2026/2027","Largo 5 de Outubro, Leiria","Free. Concerts, then a drone show and fireworks to music at midnight. From 10pm; no end time given.","https://leiriagenda.cm-leiria.pt/pt/agenda/passagem-de-ano-20262027",D(12,31),t0=T(22),key="passagem-de-ano-leiria-1231")
# ---- Digest 7 ----
ev("Sephardica – Canções de Natal","CDIL – Igreja da Misericórdia, Leiria","Free, booking needed (cdil@cm-leiria.pt / 244 839 677). Christmas carols from medieval times onward, played on old instruments such as the hurdy-gurdy and lute.","https://leiriagenda.cm-leiria.pt/pt/agenda/sephardica--cancoes-de-natal",D(12,12),t0=T(18),t1=T(19),key="sephardica-cancoes-de-natal-1212")
ev("Cantares ao Menino","Capela dos Pinheiros, Marrazes (Leiria)","Free. Local folk groups (ranchos) sing traditional Christmas songs to the Baby Jesus, a real Portuguese village tradition. Best for older kids who can stay up late.","https://leiriagenda.cm-leiria.pt/pt/agenda/cantares-ao-menino-3",D(12,12),t0=T(21),t1=T(22,30),key="cantares-ao-menino-1212")
ev('Concerto de Natal "LUX"',"Igreja Paroquial, Marinha Grande","Free. The Orfeão de Leiria choir with piano, ending in a Christmas celebration. The late start suits older kids.",MG,D(12,11),t0=T(21,30),key="concerto-lux-marinha-grande-1211")
ev("Demonstrações de Vidro Soprado (PoeirasGlass)","PoeirasGlass studio, Marinha Grande","Watch glass pieces being made by hand in a studio set up like an old glass factory. Weekends 12, 13, 19 & 20 Dec 2–3pm; weekdays 14–18 & 21–23 Dec 2–5pm.",MG,D(12,12),D(12,23),key="vidro-soprado-poeirasglass")
POMBAL_COMBOIO="https://pombal-acontece.cm-pombal.pt/eventos/comboio-de-natal-oA6C"
ev("Mercado de Natal + Comboio de Natal (Pombal)","Jardim do Cardal, Pombal","Free. A new Christmas market in Pombal, with a free train ride round the lights after dark. Train: Mon–Fri 6–9pm, Sat 3–10pm, Sun 3–9pm (24 & 31 Dec 2–5pm, no rides 25 Dec & 1 Jan). Vira Vadio plays Sun 13 Dec at 3:30pm & 5pm.",POMBAL_COMBOIO,D(12,5),date(2027,1,6),key="comboio-de-natal-pombal")
for t0,key in [(T(15,30),"vira-vadio-pombal-1213-1530"),(T(17),"vira-vadio-pombal-1213-1700")]:
    ev("Vira Vadio at the Mercado de Natal (Pombal)","Jardim do Cardal, Pombal","Vira Vadio plays at Pombal's Christmas market. Two sets, 3:30pm & 5pm.",POMBAL_COMBOIO,D(12,13),t0=t0,key=key)
ALC_PORTAL="https://portaldomunicipe.cm-alcobaca.pt/94138/e-natal-em-alcobaca-5-de-dezembro-a-6-de-janeiro"
for d in [(12,12),(12,13)]:
    for t0,hhmm in [(T(15),"1500"),(T(16),"1600")]:
        ev("Contos de Natal no Mercado de Natal (Alcobaça)","Praça 25 de Abril, Alcobaça (É Natal em Alcobaça)","Christmas stories at the market. Kids' rides are on too (ages 2–12): €2 per ride or €5 for three.",ALC_PORTAL,D(*d),t0=t0,key="contos-natal-alcobaca-%02d%02d-%s"%(d[0],d[1],hhmm))
ev("André Melão – Espetáculo de Magia","Auditório Municipal, Pombal","€2. A family magic show with lots of audience participation.","https://pombal-acontece.cm-pombal.pt/eventos/andre-melao-espetaculo-de-magia-224",D(12,20),t0=T(16),key="andre-melao-magia-pombal-1220")
ev("Passagem de Ano em Pombal","Jardim do Cardal, Pombal","Free. Fireworks from the Castelo de Pombal at midnight, then Marisa Liz in concert at 12:15am. From 10:30pm; no end time given.","https://pombal-acontece.cm-pombal.pt/eventos/passagem-de-ano-em-pombal-im1W",D(12,31),t0=T(22,30),key="passagem-de-ano-pombal-1231")
# ---- Digest 8 ----
OUREM="https://www.ourem.pt/evento/ourem-natal/"
TENDA_OUREM="Tenda de Natal, Jardim Le Plessis-Trévise, Ourém"
ev('Oficina de Artes "A minha Árvore Encantada"',TENDA_OUREM,"Free, booking required. Christmas arts workshop, part of the Ourém Natal weekend at the Tenda de Natal.",OUREM,D(12,12),t0=T(11),key="arvore-encantada-ourem-1212")
ev('Oficina "Fábrica dos Enfeites de Natal"',TENDA_OUREM,"Christmas decorations workshop, part of the Ourém Natal weekend at the Tenda de Natal.",OUREM,D(12,12),t0=T(14,30),key="fabrica-enfeites-natal-ourem-1212")
ev("Caça ao Tesouro Natalício",TENDA_OUREM,"Christmas treasure hunt, part of the Ourém Natal weekend at the Tenda de Natal.",OUREM,D(12,12),t0=T(17),key="caca-tesouro-natalicio-ourem-1212")
ev("Música de Natal para Encantar",TENDA_OUREM,"Christmas music for kids, part of the Ourém Natal weekend at the Tenda de Natal.",OUREM,D(12,13),t0=T(10),key="musica-natal-encantar-ourem-1213")
ev('"O Maestro Pautas" + face painting',TENDA_OUREM,"Kids' show, with face painting, part of the Ourém Natal weekend at the Tenda de Natal.",OUREM,D(12,13),t0=T(18),key="maestro-pautas-ourem-1213")
ev('"Aventura do Pai Natal e o Mundo Sem Cor" (Fátima)',"Salão Paroquial, Fátima","Kids' show, part of the Ourém Natal programme.",OUREM,D(12,13),t0=T(17,30),key="aventura-pai-natal-mundo-sem-cor-fatima-1213")
LS="https://www.leiriashopping.pt/artigo/o-natal-na-floresta-encantada-chega-ao-leiria-shopping"
LS_LOC="LeiriaShopping (Alto do Vieiro), Leiria"
LS_WKND="Free workshops 11am–2pm & 3–6pm: kids make a Christmas craft with the family. Espaço Pai e Mãe Natal 11am–2pm & 3–7pm: meet Pai Natal and Mãe Natal and get a wooden magnet. Free mini waffles too."
for a,b in [((12,12),(12,13)),((12,19),(12,20))]:
    ev("Natal na Floresta Encantada: workshops + Espaço Pai e Mãe Natal",LS_LOC,LS_WKND,LS,D(*a),D(*b),key="floresta-encantada-leiriashopping-%02d%02d"%a)
ev("Natal na Floresta Encantada: Espaço Pai e Mãe Natal (weekdays)",LS_LOC,"Espaço Pai e Mãe Natal: meet Pai Natal and Mãe Natal and get a wooden magnet. 21–23 Dec 11am–2pm & 3–6pm; 24 Dec 11am–3pm. Free mini waffles too.",LS,D(12,21),D(12,24),key="floresta-encantada-leiriashopping-1221")
ev("Workshop de Bolo Rei e filhoses","Tenda de Natal, Ourém","A workshop on making Bolo Rei and filhoses, the two classic Portuguese Christmas treats.",OUREM,D(12,18),t0=T(14,30),key="workshop-bolo-rei-filhoses-ourem-1218")
ev('"Neste Natal, a Freguesia Junta-se!"',"Jardim Luís de Camões, Marinha Grande","An inflatable cinema showing Christmas shorts and films, Mãe Natal and Pai Natal strolling around, balloon modelling, elf face painting, candyfloss and popcorn. Times not published.",MG,D(12,19),D(12,20),key="neste-natal-freguesia-junta-se-marinha-grande")
TENDA_MG="Tenda de Espetáculos, Parque da Cerca, Marinha Grande"
ev('"Cantar às Estrelas"',TENDA_MG,"Christmas songs and Janeiras for the whole family.",MG,D(12,19),t0=T(16,30),key="cantar-as-estrelas-marinha-1219")
ev('"Um Conto de Natal" (Marinha Grande)',TENDA_MG,"A Dickens-style Christmas story with three spirits, for the whole family.",MG,D(12,20),t0=T(15,30),key="um-conto-de-natal-marinha-1220")
ev('"Um Sonho de Natal"',TENDA_MG,"A musical about a girl who learns what Christmas is really about.",MG,D(12,20),t0=T(17,30),key="um-sonho-de-natal-marinha-1220")
ev("Espetáculo de Natal com o Professor Idalécio","Teatro Municipal de Ourém, Ourém","€2.50. About an hour of well-known children's Christmas songs, with live instruments and Christmas characters. The kids sing, dance and join in.","https://teatromunicipal.ourem.pt/evento/professor-idalecio/",D(12,20),t0=T(15),key="professor-idalecio-ourem-1220")
VP="https://leiriagenda.cm-leiria.pt/pt/agenda/o-que-guardamos-no-inverno"
for t0,t1,hhmm in [(T(10,30),T(12),"1030"),(T(15),T(16,30),"1500")]:
    ev('"O que guardamos no inverno?" (Villa Portela)',"Centro de Artes Villa Portela, Leiria","Free, booking required (966 590 701 / villaportela@cm-leiria.pt). Family art workshop for families with children over 3: make a small winter installation together.",VP,D(12,19),t0=t0,t1=t1,key="o-que-guardamos-no-inverno-1219-%s"%hhmm)
ev('"Faz uma rena de Natal com paus" (Villa Portela)',"Centro de Artes Villa Portela, Leiria","Free, booking required (966 590 701 / villaportela@cm-leiria.pt). Family art workshop for families with children over 8: make a wooden reindeer sculpture together.",VP,D(12,20),t0=T(10),t1=T(12,30),key="faz-uma-rena-de-natal-com-paus-1220")
ev("Mercadinho de Natal de Albergaria dos Doze","next to the Junta de Freguesia, Albergaria dos Doze (Pombal)","Free. A village Christmas market run by local associations, with Christmas treats and music. Pai Natal arrives on Sunday afternoon. From 4pm Sat until 7pm Sun.","https://pombal-acontece.cm-pombal.pt/eventos/mercadinho-de-natal-241",D(12,19),D(12,20),key="mercadinho-albergaria-dos-doze")
# ---- Digest 9 ----
ev("Postais de Inverno","Teatro José Lúcio da Silva, Leiria","Ticketed, M/6. Young dancers from the Orfeão de Leiria show Christmas customs from around the world as a set of \"winter postcards\".","https://teatrojlsilva.pt/evento/postais-de-inverno",D(12,16),t0=T(19),key="postais-de-inverno-1216")
OUREM="https://www.ourem.pt/evento/ourem-natal/"
TENDA_OUREM="Tenda de Natal / Jardim Le Plessis-Trévise, Ourém"
ev('Musical play "O Duende Nardo e a Natalina"',TENDA_OUREM,"Free, booking: 962 364 365 / biblioteca@cm.ourem.pt. Musical elf play, part of Ourém's last Christmas weekend at the Tenda de Natal.",OUREM,D(12,19),t0=T(11),key="duende-nardo-natalina-ourem-1219")
ev('"Faz o Teu Papel Natal" craft',TENDA_OUREM,"Christmas craft, part of Ourém's last Christmas weekend at the Tenda de Natal.",OUREM,D(12,19),t0=T(14,30),key="faz-o-teu-papel-natal-ourem-1219")
ev('"Uma Surpresa para o Pai Natal" with Palhaça Patanisca + face painting',TENDA_OUREM,"Clown show with Palhaça Patanisca, plus face painting, part of Ourém's last Christmas weekend at the Tenda de Natal.",OUREM,D(12,19),t0=T(17),key="surpresa-pai-natal-patanisca-ourem-1219")
ev('"Pedala, Pai Natal!" family bike ride',TENDA_OUREM,"Free, booking required, age 6+. Family bike ride, part of Ourém's last Christmas weekend at the Tenda de Natal.",OUREM,D(12,20),t0=T(9,30),key="pedala-pai-natal-ourem-1220")
for t0,hhmm in [(T(10,30),"1030"),(T(11,15),"1115")]:
    ev("Música para Bebés",TENDA_OUREM,"Music session for babies, part of Ourém's last Christmas weekend at the Tenda de Natal. Two sessions, 10:30am & 11:15am.",OUREM,D(12,20),t0=t0,key="musica-para-bebes-ourem-1220-%s"%hhmm)
ev('Short films for little ones ("O Dia Mais Curto")',TENDA_OUREM,"Short-film screenings just for kids, for \"O Dia Mais Curto\", Portugal's short-film festival on the shortest day of the year. Sessions 10am–4:30pm.",OUREM,D(12,21),t0=T(10),t1=T(16,30),key="short-films-dia-mais-curto-ourem-1221")
ev('Atelier de frottage "Pele de Pedra"',"Castelo de Leiria, Leiria","Ages 5–12. Free for under-10s and Leiria residents. Book at castelo@cm-leiria.pt / 244 839 670. Kids make rubbings of the castle's old walls and turn them into drawings.","https://leiriagenda.cm-leiria.pt/pt/agenda/atelier-de-frottage-pele-de-pedra",D(12,19),t0=T(15,30),t1=T(17),key="frottage-pele-de-pedra-1219")
BAT_AUTO="https://agendadeconcertos.com/festa/natal-na-batalha/"
ev("Auto de Natal: the final act (Batalha)","Largo do Condestável, Batalha","Free. The third and final part of Batalha's new Christmas play, right by the Mosteiro.",BAT_AUTO,D(12,19),t0=T(16),key="auto-natal-final-act-batalha-1219")
ev("Auto de Natal: the final act (Batalha)","Largo do Condestável, Batalha","Free. The third and final part of Batalha's new Christmas play, right by the Mosteiro.",BAT_AUTO,D(12,20),t0=T(15),key="auto-natal-final-act-batalha-1220")
ev("O Natal Congelado (Alcobaça)","Cine-Teatro, Alcobaça","€5, age 3+. The Ice Witch casts a spell that stops time just before Christmas Eve.","https://www.cineteatro.cm-alcobaca.pt/94123/o-natal-congelado",D(12,20),t0=T(15),key="o-natal-congelado-alcobaca-1220")
CIRC="https://leiriagenda.cm-leiria.pt/pt/agenda/circuitos-de-natal--ateliers-cheios-de-descobertas"
ev("Circuitos de Natal","Instituto Jovens Músicos, Caranguejeira (Leiria)","Booking required (form on the page). Day 1: wool, creative cooking, snow globes and theatre.",CIRC,D(12,21),t0=T(10),t1=T(17),key="circuitos-de-natal-1221")
ev("Circuitos de Natal","Instituto Jovens Músicos, Caranguejeira (Leiria)","Booking required (form on the page). Day 2: musical stories, a reindeer sleigh, an escape room and \"the elves' secret\".",CIRC,D(12,22),t0=T(10),t1=T(17),key="circuitos-de-natal-1222")
ev("Comboio Turístico de Natal (Parque da Cerca)","Parque da Cerca, Marinha Grande","A Christmas train ride round the lights in the park. Sat 19 & Sun 20 Dec, Mon–Wed 21–23 Dec 2:30–7:30pm; Thu 24 Dec 11am–1pm & 2–4pm.",MG,D(12,19),D(12,24),key="comboio-turistico-natal-parque-da-cerca")
ev("Comboio de Natal (Vieira de Leiria)","from Passagem to Praia da Vieira, Vieira de Leiria","A festive train out to the beach, 10am–6pm, with Christmas entertainment through the streets of the parish.",MG,D(12,22),D(12,23),key="comboio-de-natal-vieira-de-leiria")
NAZ_NY="https://www.cm-nazare.pt/autarquia/noticias/noticia/nazare-recebe-2027-com-quatro-dias-de-musica-e-animacao-a-beira-mar"
ev("New Year fireworks (Nazaré)","seafront / Praia da Nazaré, Nazaré","Free. Fireworks over the Praia da Nazaré beach at midnight, ringing in 2027.",NAZ_NY,date(2027,1,1),t0=T(0),key="new-year-fireworks-nazare-0101")
ev("Kids' concert: Rita Catita & Amigos","seafront, Nazaré","Free kids' concert with Rita Catita & Amigos.",NAZ_NY,date(2027,1,2),t0=T(15),key="rita-catita-amigos-nazare-0102")
# ---- Digest 10 ----
TJLS="https://www.teatrojlsilva.pt/evento/"
ev("Os Pequenos Cantores de Leiria","Teatro José Lúcio da Silva, Leiria","Free (limited to the hall's capacity), M/6. A Christmas concert sung by 3rd-graders from all of Leiria's school groups, who have been learning the songs all term. Your kids might spot a classmate on stage!",TJLS+"os-pequenos-cantores-de-leiria",D(12,19),t0=T(16),key="pequenos-cantores-de-leiria-1219")
ev("Desfile Equestre de Natal","starting at the Picadeiro Feira de S. Bernardo, Alcobaça","A Christmas horse parade, with riders and horse-drawn carriages and the riders in festive or traditional dress. A must for horse-mad kids.","https://www.cm-alcobaca.pt/94145/atividades-de-natal-desfile-equestre-de-natal",D(12,20),t0=T(14),key="desfile-equestre-natal-alcobaca-1220")
ev("Na Tal Estrela (S.A.Marionetas)","Armazém das Artes, Alcobaça","€4, age 4+. One listing says 3:30pm instead of 4pm, so arrive early. A puppet show: on Christmas night Rita won't share her new toys, then dreams she lands on a star full of tiny furry creatures and teaches them to help each other.","https://www.cm-alcobaca.pt/83988/armazem-das-artes-espetaculo-e-lancamento-do-livro-caderno-de-teatro-de-marionetas-vol-5-na-tal-estrela-uma-ficcao-quase-cientifica",D(12,20),t0=T(16),key="na-tal-estrela-alcobaca-1220")
ev("Tambor de Natal: Sonhos, Rabanadas e Gargalhadas","Jardim Luís de Camões (Leiria Natal), Leiria","Free. Daily until 3 Jan, 15-minute shows every 30 minutes during Leiria Natal opening hours. Two cooks bring Portuguese Christmas traditions to life inside a giant drum, with magic, humour and plenty of chaos.","https://leirianatal.pt/",D(12,16),date(2027,1,3),key="tambor-de-natal-leiria")
for d in [(12,22),(12,23)]:
    ev("Atelier de Natal (Ourém)",TENDA_OUREM,"Christmas craft atelier at the Tenda de Natal, in the first days of the school holidays.",OUREM,D(*d),t0=T(11),key="atelier-de-natal-ourem-%02d%02d"%d)
ev('Workshop "Era uma vez um natal imaginário" (Ourém)',TENDA_OUREM,"Christmas workshop at the Tenda de Natal, in the first days of the school holidays.",OUREM,D(12,22),t0=T(14),key="era-uma-vez-um-natal-imaginario-ourem-1222")
ev("Chocolate Quente de Ano Novo (Ourém)",TENDA_OUREM,"Hot chocolate at the Tenda de Natal to welcome 2027.",OUREM,date(2027,1,2),t0=T(15),key="chocolate-quente-ano-novo-ourem-0102")
ev("Clara e o seu Quebra-Nozes","Teatro Miguel Franco, Leiria","€10, M/6. Clara's wooden nutcracker comes to life, protects her from the Rat King and takes her to a kingdom of snow and ice. A cosy outing after Christmas.",TJLS+"clara-e-seu-quebra-nozes",D(12,27),t0=T(17,30),key="clara-e-o-seu-quebra-nozes-1227")
for t0,hhmm in [(T(10,30),"1030"),(T(14,30),"1430")]:
    ev("Mínimos e Monstros (Minions film)","Teatro Miguel Franco, Leiria","€3.50, M/6. The Minions (Mínimos in Portuguese) are back on the big screen. A cheap and cheerful holiday-week film.",TJLS+"minimos-e-monstros",D(12,30),t0=t0,key="minimos-e-monstros-1230-%s"%hhmm)
MG_NY="https://www.cm-mgrande.pt/fazer/agenda-de-eventos/evento/marinha-grande-celebra-passagem-de-ano-2026-2027-com-musica-animacao-e-fogo-de-artificio"
ev("New Year fireworks (Marinha Grande, Vieira, São Pedro de Moel & Moita)","Parque da Cerca (Marinha Grande), Praia da Vieira, São Pedro de Moel & Moita","Fireworks at midnight in all four places. Parque da Cerca and Praia da Vieira open 10:30pm, São Pedro de Moel opens 11pm.",MG_NY,date(2027,1,1),t0=T(0),key="new-year-fireworks-marinha-grande-0101")
ev("New Year kids' afternoon (São Pedro de Moel)","Praça Afonso Lopes Vieira, São Pedro de Moel","Kids' afternoon with face painting, glitter tattoos and giant soap bubbles, plus a magic show at 4pm. Too little for midnight? They still get their own New Year party by the sea.",MG_NY,date(2027,1,1),t0=T(14),t1=T(18),key="new-year-kids-afternoon-sao-pedro-de-moel-0101")
# ---- Digest 11 ----
ev("Domingar nos Museus: Cinema de Animação","m|i|mo (Museu da Imagem em Movimento), Leiria","Free (limited to room capacity). Recommended ages 10–14. Family animated shorts curated with Lisbon's MONSTRA Animation Festival.","https://leiriagenda.cm-leiria.pt/pt/agenda/domingar-nos-museus-cinema-de-animacao-9",D(12,20),t0=T(10,30),t1=T(11,30),key="domingar-museus-cinema-animacao-mimo-1220")
for d in [(12,22),(12,23),(12,28),(12,29),(12,30)]:
    for t0,hhmm in [(T(10),"1000"),(T(14),"1400")]:
        ev('Férias com… Histórias: "O Coração do Inverno"',"Tenda Natal (Jardim Le Plessis-Trévise), Ourém","Ages 3–10. Free, booking required: 962 364 365 / biblioteca@cm.ourem.pt. Holiday storytelling by the municipal library around Alessandro Montagnana's book about Chip the robin and Luna the fox.","https://www.ourem.pt/evento/ferias-com-historias-o-coracao-do-inverno-de-alessandro-montagnana/",D(*d),t0=t0,key="ferias-historias-coracao-inverno-ourem-%02d%02d-%s"%(d[0],d[1],hhmm))
ev('Teatro "Em Busca da Magia de Natal"',"CIBA (Campo Militar São Jorge), São Jorge (Porto de Mós / Aljubarrota)","A family play by Companhia QualquerCoisa&Cia about friendship, inclusion and finding the magic of Christmas across cultures.","https://www.municipio-portodemos.pt/pages/1290?event_id=4623",D(12,27),t0=T(15,30),key="em-busca-magia-natal-ciba-1227")
for t0,hhmm in [(T(10),"1000"),(T(11,30),"1130")]:
    ev('Concertos para Bebés: "Raizar de Colo"',"Teatro Miguel Franco, Leiria","Ticketed (ages 0–36 months + accompanying adults; no late entry). Percussionist Marco Fernandes invites babies and parents onto the stage to listen, move and explore rhythm together.","https://www.teatrojlsilva.pt/evento/raizar-de-colo",date(2027,1,3),t0=t0,key="raizar-de-colo-0103-%s"%hhmm)
# ---- Shared by members ----
ev("Castelo Mágico (Montemor-o-Velho)","Castelo de Montemor-o-Velho","Christmas village in the castle with attractions and family shows. Shared by Wanja.","https://www.castelomagico.eu/",D(11,28),D(12,23))
ev("Natal à Luz do Mosteiro (Batalha)","Largo do Condestável, Batalha","Free activities for all ages: Casa do Pai Natal, kids' train, slide, Floresta de Luz Christmas tree exhibition, Mega Tenda Kids (inflatables, retro gaming, Lego exhibition, workshops, face painting), obstacle circuit, traditional games, Palco Encantado and a Christmas market. Lights switch on 27 Nov. Shared by Deborah.","https://www.instagram.com/p/Df25PwLB8dd/",D(11,27),date(2027,1,6),key="natal-luz-mosteiro-batalha")
for a,b,pl in [((12,5),(12,6),"Praça do Município"),((12,12),(12,13),"Praça Mouzinho de Albuquerque"),((12,19),(12,20),"Largo do Condestável")]:
    ev("Auto de Natal (Batalha)","%s, Batalha"%pl,"New this year: a Christmas play (Auto de Natal) told in three parts, part of Natal à Luz do Mosteiro. Shared by Deborah.","https://www.instagram.com/p/Df25PwLB8dd/",D(*a),D(*b),key="auto-natal-batalha-%02d%02d"%a)
ev("Christmas Concert: Leiria choirs (Aldeia Natal)","Aldeia Natal Leiria, Leiria","Multi-choir Christmas concert bringing together several Leiria choirs, including the Coro Infanto-Juvenil da Academia Coral Mezzo. Shared by a group member.","https://externalvytum.github.io/felis-natal-calendar/",D(11,29),t0=T(15),t1=T(16,30),key="concerto-natal-aldeia-natal-leiria-1129")
ev("Christmas food drive: LIS student council & Grade 7 (Marinha Grande)","Continente Modelo (near McDonald's), Marinha Grande","Christmas food drive by the LIS student council and Grade 7 students. Shared by René.","https://www.facebook.com/share/r/1QaVR8YhM5/",D(11,28),t0=T(15),t1=T(17),key="lis-food-drive-mgrande-1128")
ev("Christmas food drive: LIS student council & Grade 7 (Leiria)","Lidl Leiria, Paulo VI, Leiria","Christmas food drive by the LIS student council and Grade 7 students. Shared by René.","https://www.facebook.com/share/r/1QaVR8YhM5/",D(11,29),t0=T(11),t1=T(13),key="lis-food-drive-leiria-1129")

# ---------------- render ----------------
def esc(s): return s.replace('\\','\\\\').replace(';','\\;').replace(',','\\,').replace('\n','\\n')
def fold(line):
    out=[]; cur=''; n=0
    for ch in line:
        b=len(ch.encode('utf-8'))
        if n+b>75:
            out.append(cur); cur=' '+ch; n=1+b
        else: cur+=ch; n+=b
    out.append(cur); return '\r\n'.join(out)
now=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
L=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//FeLIS Natal//Christmas digest calendar//EN","CALSCALE:GREGORIAN","METHOD:PUBLISH",
"X-WR-CALNAME:FeLIS Natal 2026","X-WR-CALDESC:"+esc("Kid-friendly Christmas events around Leiria, from the FeLIS Natal WhatsApp digests. Updated weekly."),
"X-WR-TIMEZONE:Europe/Lisbon","REFRESH-INTERVAL;VALUE=DURATION:PT12H","X-PUBLISHED-TTL:PT12H",
"BEGIN:VTIMEZONE","TZID:Europe/Lisbon","X-LIC-LOCATION:Europe/Lisbon",
"BEGIN:DAYLIGHT","TZOFFSETFROM:+0000","TZOFFSETTO:+0100","TZNAME:WEST","DTSTART:19700329T010000","RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU","END:DAYLIGHT",
"BEGIN:STANDARD","TZOFFSETFROM:+0100","TZOFFSETTO:+0000","TZNAME:WET","DTSTART:19701025T020000","RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU","END:STANDARD",
"END:VTIMEZONE"]
uids=set()
for e in sorted(EV,key=lambda e:(e['start'],e['t0'] or (0,0),e['title'])):
    k=e['key'] or slug(e['title'])
    uid=k+"@felis-natal"
    assert uid not in uids, uid; uids.add(uid)
    L+=["BEGIN:VEVENT","UID:"+uid,"DTSTAMP:"+now,"LAST-MODIFIED:"+now,"SEQUENCE:"+str(e.get("seq",0))]
    if e['t0'] is None:
        end=(e['end'] or e['start'])+timedelta(days=1)   # DTEND exclusive
        L+=["DTSTART;VALUE=DATE:"+e['start'].strftime('%Y%m%d'),"DTEND;VALUE=DATE:"+end.strftime('%Y%m%d')]
    else:
        L.append("DTSTART;TZID=Europe/Lisbon:%sT%02d%02d00"%(e['start'].strftime('%Y%m%d'),*e['t0']))
        if e['t1']: L.append("DTEND;TZID=Europe/Lisbon:%sT%02d%02d00"%(e['start'].strftime('%Y%m%d'),*e['t1']))
    L+=["SUMMARY:"+esc(e['title']),"LOCATION:"+esc(e['loc']),"DESCRIPTION:"+esc(e['blurb']+"\n\n"+e['url']),"URL:"+e['url'],"TRANSP:TRANSPARENT","CATEGORIES:Christmas,Family","END:VEVENT"]
L.append("END:VCALENDAR")
open('/workspace/felis-natal-2026.ics','w',newline='').write('\r\n'.join(fold(l) for l in L)+'\r\n')
print(len(EV),"events")
