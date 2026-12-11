# -*- coding: utf-8 -*-
"""Gera fichas.json: ficha técnica de cada série do acervo (roteiro, arte, anos, edições...).

Rodar:  python3 tools/fichas_src.py
Chaves: nome da série como o app mostra (b.series) e/ou nome da pasta do Drive; o app compara
normalizado (minúsculas, sem acento). Campos (todos opcionais menos a chave):
  o = título original     e = editora original (quando difere da pasta)
  a = anos                n = nº de edições da obra original (int) ou texto
  t = tipo (Série mensal, Minissérie, Evento, Graphic novel, Especial, Coleção, Mangá)
  r = roteiro             d = arte
  s = sinopse curta (pt)  c = curiosidade / destaque
  w = 'web' quando conferido em notícia/editora em dez/2026 (séries 2024-2026)
Regra do Vitor: não inventar. Campo sem certeza fica de fora.
"""
import json, os, re, unicodedata

FICHAS = []

def F(keys, **kw):
    if isinstance(keys, str):
        keys = [keys]
    kw['k'] = keys
    FICHAS.append(kw)

MS, SM, EV, GN, ES, CO, MG = 'Minissérie', 'Série mensal', 'Evento', 'Graphic novel', 'Especial', 'Coleção', 'Mangá'

# ---------------------------------------------------------------- X-Men
F(['(1) X-Men - 001-113', 'X-Men - 001-113'], o='X-Men (vol. 2) #1–113', a='1991–2001', n=113, t=SM,
  r='Chris Claremont, Scott Lobdell, Fabian Nicieza, Joe Kelly e outros', d='Jim Lee, Andy Kubert, Carlos Pacheco e outros',
  s='A segunda revista principal dos mutantes, lançada ao lado de Uncanny X-Men: a equipe Azul e Dourada, a Era do Apocalipse e a virada do milênio.',
  c='X-Men #1 (1991), de Claremont e Jim Lee, é o gibi mais vendido da história: cerca de 8 milhões de cópias.')
F(['(2) X-Men (Novos X-men) - 114-156', 'X-Men (Novos X-men) - 114-156'], o='New X-Men #114–156', a='2001–2004', n=43, t=SM,
  r='Grant Morrison', d='Frank Quitely, Ethan Van Sciver, Igor Kordey, Phil Jimenez, Marc Silvestri',
  s='Morrison reinventa os X-Men como professores e celebridades, numa escola em crise e diante de ameaças que ninguém viu chegar.')
F(['(3) X-Men - 157-207', 'X-Men - 157-207'], o='X-Men #157–207', a='2004–2008', n=51, t=SM,
  r='Chuck Austen, Peter Milligan, Mike Carey', d='Salvador Larroca, Chris Bachalo e outros',
  s='A fase entre Novos X-Men e a Dizimação, passando por Dinastia M e Complexo de Messias.')
F(['(4) X-Men (Legacy) - 208-275', 'X-Men (Legacy) - 208-275'], o='X-Men: Legacy #208–275', a='2008–2012', n=68, t=SM,
  r='Mike Carey, Christos Gage', d='Scot Eaton, Clay Mann e outros',
  s='A revista muda de nome para Legacy: começa com Xavier reconstruindo a memória e depois foca em Vampira e nos alunos.')
F('Fabulosos X-Men (V.1) (1963-2011)', o='The X-Men / Uncanny X-Men (vol. 1)', a='1963–2011', n=544, t=SM,
  r='Stan Lee, Roy Thomas, Chris Claremont e outros', d='Jack Kirby, Neal Adams, Dave Cockrum, John Byrne, Jim Lee e outros',
  s='A revista original dos mutantes. Com Chris Claremont (1975–1991) virou a série mais importante da Marvel.')
F('Fabulosos X-Men (V.2) (2012)', o='Uncanny X-Men (vol. 2)', a='2011–2012', n=20, t=SM, r='Kieron Gillen', d='Carlos Pacheco, Greg Land e outros',
  s='Depois do Cisma, a Força Extinção de Ciclope protege Utopia e enfrenta a Fênix em Vingadores vs. X-Men.')
F('Fabulosos X-Men (V.3) (2013-2015)', o='Uncanny X-Men (vol. 3)', a='2013–2015', n=35, t=SM, r='Brian Michael Bendis', d='Chris Bachalo, Frazer Irving e outros',
  s='Ciclope, agora fugitivo, forma uma nova escola revolucionária com mutantes recém-despertados.')
F('X-Men (vol lançado paralelo ao 1991) (2010-2012)', o='X-Men (vol. 3)', a='2010–2013', n=41, t=SM, r='Victor Gischler, Brian Wood', d='Paco Medina e outros',
  s='Equipe de ação de Utopia; abre com a guerra dos vampiros de Drácula contra os mutantes.')
F('X-Men (2013)', o='X-Men (vol. 4)', a='2013–2015', n=26, t=SM, r='Brian Wood, Marc Guggenheim', d='Olivier Coipel e outros',
  s='Uma equipe só de mulheres: Tempestade, Vampira, Kitty Pryde, Psylocke, Rachel e Jubileu.')
F('X-Men (2019)', o='X-Men (vol. 5)', a='2019–2021', n=21, t=SM, r='Jonathan Hickman', d='Leinil Francis Yu, Mahmud Asrar e outros',
  s='A era de Krakoa: Ciclope e a equipe defendem a nação mutante criada em Dinastia X.')
F('X-Men (2021)', o='X-Men (vol. 6)', a='2021–2024', n=35, t=SM, r='Gerry Duggan', d='Pepe Larraz, Joshua Cassara e outros',
  s='Os X-Men eleitos por Krakoa como equipe oficial de heróis do planeta.')
F('X-Men (2024)', o='X-Men (vol. 7)', a='2024–', t=SM, r='Jed MacKay', d='Ryan Stegman, Tony S. Daniel',
  s='Depois da queda de Krakoa, Ciclope reúne uma equipe numa base no Alasca.')
F('X-Men: Vermelhos Vol 1 (2018)', o='X-Men Red (2018)', a='2018–2019', n=11, t=SM, r='Tom Taylor', d='Mahmud Asrar',
  s='Jean Grey, de volta à vida, monta uma equipe para mudar a opinião do mundo sobre os mutantes.')
F('X-Men: Vermelhos Vol 2 (2022)', o='X-Men Red (2022)', a='2022–2023', n=18, t=SM, r='Al Ewing', d='Stefano Caselli',
  s='Tempestade lidera os mutantes no planeta Arakko.')
F('X-Men - A Canção do Carrasco (1992)', o="X-Cutioner's Song", a='1992–1993', n=12, t=EV, r='Scott Lobdell, Fabian Nicieza, Peter David',
  d='Andy Kubert, Brandon Peterson, Greg Capullo, Jae Lee', s='Xavier é baleado e Cable é o suspeito: crossover em 12 partes que apresenta o vírus Legado.')
F('X-Men - A Queda da Dinastia X (2024)', o='Fall of the House of X', a='2024', n=5, t=MS, r='Gerry Duggan', d='Lucas Werneck',
  s='O fim da era de Krakoa.')
F('X-Men - A Ressurreição de Magneto', o='Resurrection of Magneto', a='2024', n=4, t=MS, r='Al Ewing', d='Luciano Vecchio',
  s='Tempestade desce ao além para trazer Magneto de volta.')
F('X-Men - A Saga da Fênix Negra (1980)', o='The Dark Phoenix Saga (Uncanny X-Men #129–137)', a='1980', n=9, t='Arco', r='Chris Claremont, John Byrne', d='John Byrne',
  s='Jean Grey é corrompida pelo poder da Força Fênix. Uma das histórias mais famosas dos quadrinhos.')
F('X-Men - Atrações Fatais (1993)', o='Fatal Attractions', a='1993', n=6, t=EV, r='Fabian Nicieza, Scott Lobdell, Larry Hama, Peter David e outros',
  s='Magneto ressurge com um refúgio para mutantes no espaço, e o confronto com os X-Men vai longe demais. Crossover dos 30 anos dos X-Men.')
F('X-Men - Baile do Inferno (2023)', o='X-Men: Hellfire Gala (2023)', a='2023', n=1, t=ES, r='Gerry Duggan', s='O baile de gala de Krakoa termina em tragédia.')
F('X-Men - Deus Ama o Homem Mata (1982)', o='X-Men: God Loves, Man Kills', a='1982', n=1, t=GN, r='Chris Claremont', d='Brent Anderson',
  s='Um pastor fanático usa a fé para perseguir mutantes. Base do filme X-Men 2.')
F('X-Men - Dinastia X (2019)', o='House of X', a='2019', n=6, t=MS, r='Jonathan Hickman', d='Pepe Larraz',
  s='Xavier cria a nação mutante de Krakoa. Lida junto com Poderes dos X.')
F('X-Men - Poderes dos X (2019)', o='Powers of X', a='2019', n=6, t=MS, r='Jonathan Hickman', d='R. B. Silva',
  s='A outra metade de Dinastia X: as dez vidas de Moira MacTaggert.')
F('X-Men - Dizimação M - Esquadrão Sentinela:ONE (2006)', o='Decimation: Sentinel Squad O*N*E', a='2006', n=5, t=MS, r='Dan Abnett, Andy Lanning', d='Michael Ryan',
  s='Pilotos humanos de Sentinelas treinados para vigiar os mutantes depois da Dizimação.')
F('X-Men - Laços de Sangue (1993)', o='Bloodties', a='1993', n=5, t=EV, r='Bob Harras, Fabian Nicieza, Scott Lobdell',
  s='Vingadores e X-Men em Genosha para salvar a filha de Destrutor.')
F('X-Men - Legião de X (2022)', o='Legion of X', a='2022–2023', n=10, t=SM, r='Si Spurrier', d='Jan Bazaldua', s='Legião e Noturno cuidam da paz dentro de Krakoa.')
F('X-Men - Massacre dos Mutantes (1986)', o='Mutant Massacre', a='1986', t=EV, r='Chris Claremont, Louise Simonson', d='John Romita Jr., Walter Simonson e outros',
  s='Os Carrascos matam os Morlocks nos túneis de Nova York.')
F('X-Men - O Julgamento de Magneto (2022)', o='X-Men: The Trial of Magneto', a='2021–2022', n=5, t=MS, r='Leah Williams', d='Lucas Werneck',
  s='A Feiticeira Escarlate é encontrada morta e Magneto é o suspeito.')
F('X-Men - Programa de Extermínio (1991)', o='X-Tinction Agenda', a='1990–1991', n=9, t=EV, r='Chris Claremont, Louise Simonson',
  d='Jim Lee, Rob Liefeld, Jon Bogdanove', s='X-Men, Novos Mutantes e X-Factor invadem Genosha.')
F('X-Men Inferno (2021)', o='Inferno (2021)', a='2021–2022', n=4, t=MS, r='Jonathan Hickman', d='Valerio Schiti, Stefano Caselli',
  s='Moira, Mística e Sina contra Xavier e Magneto: a despedida de Hickman de Krakoa.')
F('X-Men Outback (2026)', o='X-Men: Outback', a='2026', n=5, t=MS, r='Steve Orlando', d='Stephen Segovia', w='web',
  s='Volta à fase australiana dos anos 80, quando o mundo achava que os X-Men estavam mortos.')
F('X-Men Unidos (2026)', o='X-Men United', a='2026–', t=SM, r='Eve L. Ewing', d='Tiago Palma', w='web', s='Série da fase Sombras do Amanhã.')
F('Excepcionais X-Men (2026)', o='Exceptional X-Men', t=SM, r='Eve L. Ewing', d='Carmen Carnero', s='Kitty Pryde orienta jovens mutantes em Chicago.')
F('X-Men: A era do Revelação (2025)', o='X-Men: Age of Revelation', a='2025', t=EV, r='Jed MacKay',
  s='Um futuro em que Revelação, herdeiro de Apocalipse, domina o mundo.')
F('Incríveis X-Men', o='Amazing X-Men (2025)', a='2025', t=MS, r='Jed MacKay', s='Parte do evento Era da Revelação.')
F('X-Men - Anuais', o='X-Men Annual', t=CO, s='Edições anuais dos X-Men de várias épocas.')
F('X-Men - Especiais', t=CO, s='Especiais avulsos dos X-Men.')
F(['Dia do Julgamento (2022)', 'V.X.E Dia do Julgamento'], o='A.X.E.: Judgment Day', a='2022', n=6, t=EV, r='Kieron Gillen', d='Valerio Schiti',
  s='Vingadores, X-Men e Eternos entram em guerra e um Celestial julga a humanidade.')
F('Ciclope (2026)', o='Cyclops', a='2026', n=5, t=MS, r='Alex Paknadel', d='Rogê Antônio', w='web')
F('Vampira (2026)', o='Rogue', a='2026', n=5, t=MS, r='Erica Schultz', d='Luigi Zagaria', w='web')
F('Magia e Colossus (2026)', o='Magik and Colossus', a='2026', n=5, t=MS, r='Ashley Allen', d='Germán Peralta', w='web')
F('Magia (2025)', o='Magik', a='2025', t=SM, r='Ashley Allen', d='Germán Peralta', s='Illyana Rasputina, a Magia, em série própria.')
F('Geração X-23 (2026)', o='Generation X-23', a='2026', n=10, t=SM, r='Jody Houser', d='Jacopo Camagni', w='web')
F(['Wolverine: Preto, Branco e Sangue (2026)', 'Logan - Preto, Branco e Sangue'], o='Logan: Black, White & Blood', a='2026', t='Antologia',
  r='Tom Waltz, Saladin Ahmed, Larry Hama', d='Alex Lins, Adam Kubert, Dave Wachter', w='web', s='Histórias curtas de Logan em preto, branco e vermelho.')
F('Wolverine (1982)', o='Wolverine (1982)', a='1982', n=4, t=MS, r='Chris Claremont', d='Frank Miller', s='Wolverine no Japão, entre a Yakuza e o amor por Mariko. A primeira série solo dele.')

# ---------------------------------------------------------------- Marvel: Cavaleiro da Lua
F('Cavaleiro da Lua (1980)', o='Moon Knight (vol. 1)', a='1980–1984', n=38, t=SM, r='Doug Moench', d='Bill Sienkiewicz', s='A primeira série do vingador de Khonshu e suas várias identidades.')
F('Cavaleiro da Lua: Punhos de Khonshu (1985)', o='Moon Knight: Fist of Khonshu', a='1985–1986', n=6, t=SM, r='Alan Zelenetz', d='Chris Warner')
F('Cavaleiro da Lua (2006)', o='Moon Knight (vol. 5)', a='2006–2009', n=30, t=SM, r='Charlie Huston, Mike Benson', d='David Finch, Mico Suayan',
  s='Marc Spector volta destruído e precisa reconstruir a vida e a fé em Khonshu.')
F('A Vingança do Cavaleiro da Lua (2009)', o='Vengeance of the Moon Knight', a='2009–2010', n=10, t=SM, r='Gregg Hurwitz', d='Jerome Opeña')
F('Cavaleiro da Lua (2011)', o='Moon Knight (vol. 6)', a='2011–2012', n=12, t=SM, r='Brian Michael Bendis', d='Alex Maleev', s='Marc em Los Angeles, com as personalidades de Capitão América, Wolverine e Homem-Aranha.')
F('Cavaleiro da Lua (2014)', o='Moon Knight (vol. 7)', a='2014–2015', n=17, t=SM, r='Warren Ellis, Brian Wood, Cullen Bunn', d='Declan Shalvey, Greg Smallwood e outros',
  s='Abre com seis histórias fechadas de Ellis e Shalvey e estreia o Senhor Cavaleiro.')
F('Cavaleiro da Lua (2016)', o='Moon Knight (vol. 8)', a='2016–2018', n=27, t=SM, r='Jeff Lemire, Max Bemis', d='Greg Smallwood, Jacen Burrows',
  s='Marc acorda num hospício sem saber o que é real.')
F('Cavaleiro da Lua (2021)', o='Moon Knight (vol. 9)', a='2021–2023', n=30, t=SM, r='Jed MacKay', d='Alessandro Cappuccio', s='A Missão da Meia-Noite: Marc ajuda quem anda pela noite.')
F('Cavaleiro da Lua - Cidade dos Mortos (2023)', o='Moon Knight: City of the Dead', a='2023', n=5, t=MS, r='David Pepose', d='Marcelo Ferreira')
F('Cavaleiro da Lua - Preto, Branco e Sangue', o='Moon Knight: Black, White & Blood', a='2022', n=4, t='Antologia', s='Histórias curtas de vários autores em preto, branco e vermelho.')
F('A Vingança do Cavaleiro da Lua (2024)', o='Vengeance of the Moon Knight (vol. 2)', a='2024', n=9, t=SM, r='Jed MacKay', d='Alessandro Cappuccio', s='Um novo e violento Cavaleiro da Lua aparece em Nova York, e ninguém sabe quem está por baixo da máscara.')
F('Cavaleiro da Lua: Punhos de Khonshu (2024)', o='Moon Knight: Fist of Khonshu', a='2024–2025', t=SM, r='Jed MacKay', d='Alessandro Cappuccio', s='Marc Spector volta dos mortos.')
F('As Fases do Cavaleiro da Lua (2024)', o='Phases of the Moon Knight', a='2024', t='Antologia')
F('Cavaleiro da Lua (2026)', o='Marc Spector: Moon Knight', a='2026–', t=SM, r='Jed MacKay', d='Devmalya Pramanik', w='web')
F('Cavaleiro da Lua (1998)', o='Moon Knight (vol. 3)', a='1998', n=4, t=MS, r='Doug Moench')

# ---------------------------------------------------------------- Demolidor
F('Demolidor (2011-2014)', o='Daredevil (vol. 3)', a='2011–2014', n=36, t=SM, r='Mark Waid', d='Paolo Rivera, Marcos Martín, Chris Samnee',
  s='Matt Murdock tenta ser um herói mais leve e otimista. Ganhou o Eisner de melhor série.')
F('Demolidor (2014-2015)', o='Daredevil (vol. 4)', a='2014–2015', n=18, t=SM, r='Mark Waid', d='Chris Samnee', s='Matt revela sua identidade e se muda para San Francisco.')
F('Demolidor (2015-2018)', o='Daredevil (vol. 5) / #595–612', a='2015–2018', n=46, t=SM, r='Charles Soule', d='Ron Garney e outros', s='Matt volta a Nova York como promotor e ganha um parceiro, Blindspot.')
F('Demolidor (2019-2021)', o='Daredevil (vol. 6)', a='2019–2021', n=36, t=SM, r='Chip Zdarsky', d='Marco Checchetto', s='Depois de um erro trágico numa noite de patrulha, Matt questiona tudo o que acredita. Elogiadíssima.')
F('Demolidor (2022-2023)', o='Daredevil (vol. 7)', a='2022–2023', n=14, t=SM, r='Chip Zdarsky', d='Marco Checchetto', s='Continuação de Zdarsky: Matt e Elektra lideram o Punho contra o Tentáculo.')
F('Demolidor (2023-2025)', o='Daredevil (vol. 8)', a='2023–2025', t=SM, r='Saladin Ahmed', d='Aaron Kuder')
F('Demolidor (2026)', o='Daredevil (vol. 9)', a='2026–', t=SM, r='Stephanie Phillips', d='Lee Garbett', w='web')
F('Demolidor (2099)', o='Daredevil 2099', a='2004', n=1, t=ES, r='Robert Kirkman', d='Karl Moline')
F('Demolidor - A Mulher Sem Medo (2022)', o='Daredevil: Woman Without Fear', a='2022', n=3, t=MS, r='Kelly Thompson', d='Rafael De Latorre', s='Elektra como Demolidora.')
F('Demolidor - A Mulher Sem Medo (2024)', o='Daredevil: Woman Without Fear', a='2024', n=4, t=MS, r='Erica Schultz', d='Michael Dowling')
F('Demolidor - Guerra de Gangues (2023)', o='Daredevil: Gang War', a='2023–2024', n=4, t=MS, r='Erica Schultz', d='Sergio Dávila')
F('Demolidor - Redenção', o='Daredevil: Redemption', a='2005', n=6, t=MS, r='David Hine', d='Michael Gaydos', s='Matt defende um rapaz acusado de matar uma criança numa cidade do interior.')
F('Demolidor - Renascido', o='Daredevil: Reborn', a='2011', n=4, t=MS, r='Andy Diggle', d='Davide Gianfelice', s='Depois de Terra das Sombras, Matt larga Nova York e vaga pelo interior dos EUA.')
F('Demolidor por Frank Miller & Klaus Janson', o='Daredevil by Frank Miller & Klaus Janson', a='1979–1983', t=CO, r='Frank Miller', d='Frank Miller, Klaus Janson', s='A fase que estreou Elektra e redefiniu o personagem.')
F('Demolidor vs. Justiceiro (2005)', o='Daredevil vs. Punisher: Means and Ends', a='2005', n=6, t=MS, r='David Lapham', d='David Lapham')
F('Demolidor: Amarelo (2001)', o='Daredevil: Yellow', a='2001–2002', n=6, t=MS, r='Jeph Loeb', d='Tim Sale', s='Matt relembra o começo da carreira em cartas para Karen Page.')
F('Demolidor: Jack Batalhador Murdock (2007)', o='Daredevil: Battlin\' Jack Murdock', a='2007', n=4, t=MS, r='Zeb Wells', d='Carmine Di Giandomenico', s='A história do pai boxeador de Matt.')
F('Demolidor: Ninja (2000)', o='Daredevil: Ninja', a='2000–2001', n=3, t=MS, r='Brian Michael Bendis', d='Rob Haynes')

# ---------------------------------------------------------------- Homem-Aranha / Miles / Ultimate
F('Amazing Fantasy', o='Amazing Adult Fantasy #7–14 / Amazing Fantasy #15', a='1961–1962', t=SM, r='Stan Lee', d='Steve Ditko',
  s='A antologia de ficção da dupla Lee e Ditko. A última edição, #15, apresentou o Homem-Aranha.')
F('Espetacular Homem-Aranha (2003)', o='Spectacular Spider-Man (vol. 2)', a='2003–2005', n=27, t=SM, r='Paul Jenkins', d='Humberto Ramos e outros')
F(['O Amigão da Vizinhança Homem-Aranha Vol.2005', 'Homem-Aranha: Amigão da Vizinhança (2005)'], o='Friendly Neighborhood Spider-Man', a='2005–2007', n=24, t=SM, r='Peter David', d='Mike Wieringo e outros')
F('Homem-Aranha: Perseguição (1994)', o='Spider-Man: Pursuit', a='1994', n=4, t='Arco', s='Saga em quatro partes pelas revistas do Aranha de 1994.')
F('O Espantoso Homem-Aranha (2025)', o='The Amazing Spider-Man (vol. 7)', a='2025–', t=SM, r='Joe Kelly', d='Pepe Larraz, John Romita Jr.')
F('Ilha-Aranha', o='Spider-Island', a='2011', t=EV, r='Dan Slott', d='Humberto Ramos', s='Todo morador de Manhattan ganha os poderes do Homem-Aranha.')
F('Darkweb', o='Dark Web', a='2022–2023', t=EV, r='Zeb Wells', s='Ben Reilly (Caos) e Madelyne Pryor invadem Nova York com o Limbo.')
F('Ultimate Homem-Aranha (2000)', o='Ultimate Spider-Man', a='2000–2009', n=133, t=SM, r='Brian Michael Bendis', d='Mark Bagley, Stuart Immonen',
  s='Peter Parker recomeçado do zero no universo Ultimate. Bendis e Bagley fizeram 111 edições juntos, recorde na Marvel.')
F('Ultimate Comics Homem-Aranha (2009)', o='Ultimate Comics Spider-Man (vol. 1) / #150–160', a='2009–2011', n=26, t=SM, r='Brian Michael Bendis', d='David Lafuente, Mark Bagley',
  s='A fase final de Peter Parker no universo Ultimate, com a vida pessoal e a de herói cada vez mais difíceis de separar.')
F(['Ultimate Homem-Aranha Vol.2 (2011)', 'Ultimate Homem-Aranha v2 (2011) - Ultimate Comics Homem-Aranha V2', 'Ultimate Homem-Aranha v2 (2011) - Ultimate Comics Homem-Aranha V3'],
  o='Ultimate Comics Spider-Man (vol. 2)', a='2011–2013', n=28, t=SM, r='Brian Michael Bendis', d='Sara Pichelli, David Marquez',
  s='Miles Morales, um garoto do Brooklyn, ganha poderes de aranha e precisa decidir se vai carregar o legado do Homem-Aranha.')
F(['Ultimate Homem-Aranha (2014)', 'O Ultimate Homem-Aranha (2015)'], o='Miles Morales: Ultimate Spider-Man', a='2014–2015', n=12, t=SM, r='Brian Michael Bendis', d='David Marquez')
F(['Miles Morales: Homem-Aranha (2016)', 'Homem-Aranha (2016)'], o='Spider-Man (2016)', a='2016–2018', n=28, t=SM, r='Brian Michael Bendis', d='Sara Pichelli, Oscar Bazaldua',
  s='Miles no universo principal da Marvel depois de Guerras Secretas.')
F(['Miles Morales: Homem-Aranha (2019)', 'Homem-Aranha (2019)'], o='Miles Morales: Spider-Man (vol. 1)', a='2018–2022', n=42, t=SM, r='Saladin Ahmed', d='Javier Garrón')
F(['Miles Morales: Homem-Aranha (2023)', 'Miles Morales (2023)'], o='Miles Morales: Spider-Man (vol. 2)', a='2022–2025', t=SM, r='Cody Ziglar', d='Federico Vicentini')
F('Miles Morales: Homem-Aranha (2026)', o='Miles Morales: Spider-Man (vol. 3)', a='2026–', t=SM, r='Bryan Hill', d='Nico Leon', w='web')
F('Miles Morales', t=CO, s='Coleção com as fases de Miles Morales.')
F('Ultimate (2024) - Homem-Aranha', o='Ultimate Spider-Man (2024)', a='2024–2026', n=24, t=SM, r='Jonathan Hickman', d='Marco Checchetto',
  s='Um Peter Parker adulto, casado e pai, ganha os poderes só aos 30 anos.')
F('Ultimate (2024) - Incursão Ultimate', o='Ultimate Spider-Man: Incursion', a='2025', n=5, t=MS, s='O Miles Morales Ultimate chega ao novo universo Ultimate.')
F(['Ultimate (2024) - Início do Novo Universo', 'Invasão Ultimate'], o='Ultimate Invasion', a='2023', n=4, t=MS, r='Jonathan Hickman', d='Bryan Hitch',
  s='O Criador refaz a Terra-6160 e dá origem ao novo universo Ultimate.')
F('Ultimate (2024) - Os Supremos', o='The Ultimates (2024)', a='2024–', t=SM, r='Deniz Camp', d='Juan Frigeri')
F('Ultimate (2024) - Universo Ultimate', o='Ultimate Universe (one-shots)', a='2023–2025', t=ES)
F('Ultimate (2024) - Wolverine', o='Ultimate Wolverine', a='2025–', t=SM, r='Chris Condon', d='Alessandro Cappuccio')
F('Ultimate (2024) - X-Men', o='Ultimate X-Men (2024)', a='2024–', t=SM, r='Peach Momoko', d='Peach Momoko', s='Jovens mutantes no Japão, com clima de terror.')
F('Renascimento - Impacto Ultimate (2026)', o='Reborn: Ultimate Impact', a='2026', t=MS, r='Chris Condon', d='Stefano Caselli', w='web',
  s='Miles Morales volta do universo Ultimate para proteger as Caixas de Origem.')
F(['Ultimato (2008)', 'Ultimato'], o='Ultimatum', a='2008–2009', n=5, t=EV, r='Jeph Loeb', d='David Finch', s='Magneto provoca uma onda gigante em Nova York e arrasa o universo Ultimate.')
F('Marcha no Ultimato - Ultimate Origins', o='Ultimate Origins', a='2008', n=5, t=MS, r='Brian Michael Bendis', d='Butch Guice')
F('Marcha no Ultimato - Os Supremos', o='Ultimates 3', a='2008', n=5, t=MS, r='Jeph Loeb', d='Joe Madureira')
F('O Que Aconteceria Se', o='What If...?', t=ES)

# ---------------------------------------------------------------- Venom / Carnificina
F('Protetor Letal', o='Venom: Lethal Protector', a='1993', n=6, t=MS, r='David Michelinie', d='Mark Bagley', s='A primeira série solo do Venom, em San Francisco.')
F('Venom (2011)', o='Venom (vol. 2)', a='2011–2013', n=42, t=SM, r='Rick Remender, Cullen Bunn', d='Tony Moore, Tom Fowler e outros', s='Flash Thompson veste o simbionte como agente secreto do governo.')
F('Venom (2017)', o='Venom (vol. 3) / #150+', a='2016–2018', t=SM, r='Mike Costa', d='Gerardo Sandoval')
F('Venom (2018)', o='Venom (vol. 4)', a='2018–2021', n=35, t=SM, r='Donny Cates', d='Ryan Stegman', s='Eddie Brock descobre Knull, o deus dos simbiontes.')
F('Venom (2021)', o='Venom (vol. 5)', a='2021–2025', t=SM, r='Al Ewing, Ram V', d='Bryan Hitch', s='Dylan Brock assume o simbionte enquanto Eddie enfrenta uma nova responsabilidade cósmica.')
F('Venomverse (2017)', o='Venomverse', a='2017', n=5, t=MS, r='Cullen Bunn', d='Iban Coello', s='Venoms de vários universos contra os Poisons.')
F('2017 - Edge Of Venomverse', o='Edge of Venomverse', a='2017', n=5, t=MS)
F('Venomizados - 2018', o='Venomized', a='2018', n=5, t=MS, r='Cullen Bunn', d='Iban Coello')
F('Extremo Venomverse', o='Extreme Venomverse', a='2023', n=5, t='Antologia')
F('Carnificina Absoluta (2019)', o='Absolute Carnage', a='2019', n=5, t=EV, r='Donny Cates', d='Ryan Stegman', s='Carnificina caça todos que já usaram um simbionte.')
F('Carnificina Extrema', o='Extreme Carnage', a='2021', t=EV, s='Evento em especiais com os simbiontes contra Carnificina.')
F('Carnificina (2022)', o='Carnage (2022)', a='2022–2023', t=SM, r='Alex Paknadel', d='Pere Pérez')

# ---------------------------------------------------------------- Thor / Loki
F('O Poderoso Thor - 2011', o='The Mighty Thor (2011)', a='2011–2012', n=22, t=SM, r='Matt Fraction', d='Olivier Coipel e outros')
F('Deus do Trovão (2013)', o='Thor: God of Thunder', a='2012–2014', n=25, t=SM, r='Jason Aaron', d='Esad Ribić', s='Thor em três épocas contra Gorr, o Carniceiro dos Deuses.')
F('Thor (2018)', o='Thor (vol. 5)', a='2018–2019', n=16, t=SM, r='Jason Aaron', d='Mike del Mundo', s='Rumo à Guerra dos Reinos.')
F('Thor (2019)', o='King Thor', a='2019–2020', n=4, t=MS, r='Jason Aaron', d='Esad Ribić', s='O fim da saga de Aaron: o velho Rei Thor contra Gorr no fim dos tempos.')
F('Thor (2020)', o='Thor (vol. 6)', a='2020–2023', n=35, t=SM, r='Donny Cates, Torunn Grønbekk', d='Nic Klein', s='Thor, agora rei de Asgard, vira arauto de Galactus.')
F('Era do Trovão (2008)', o='Thor: Ages of Thunder', a='2008', t=ES, r='Matt Fraction', d='Patrick Zircher, Khoi Pham')
F('Céus e Terra (2011)', o='Thor: Heaven & Earth', a='2011', n=4, t=MS, r='Paul Jenkins')
F('Por Asgard', o='Thor: For Asgard', a='2010–2011', n=6, t=MS, r='Robert Rodi', d='Simone Bianchi')
F('Homem de Ferro e Thor (2011)', o='Iron Man/Thor', a='2010–2011', n=4, t=MS, r='Dan Abnett, Andy Lanning', d='Scot Eaton')
F('Ultimate Comics', o='Ultimate Comics: Thor', a='2010–2011', n=4, t=MS, r='Jonathan Hickman', d='Carlos Pacheco', s='A origem do Thor do universo Ultimate.')
F('Thor', t=CO, s='Coleção com várias fases do Thor.')
F('Loki (2004)', o='Loki', a='2004', n=4, t=MS, r='Robert Rodi', d='Esad Ribić', s='Loki finalmente conquista Asgard e descobre o preço da vitória.')
F('Loki (2014)', o='Loki: Agent of Asgard', a='2014–2015', n=17, t=SM, r='Al Ewing', d='Lee Garbett', s='O jovem Loki trabalha para Asgard tentando fugir do próprio destino.')
F('Vote Loki (2016)', o='Vote Loki', a='2016', n=4, t=MS, r='Christopher Hastings', d='Langdon Foss', s='Loki se candidata a presidente dos EUA.')

# ---------------------------------------------------------------- Cósmicos
F('Guardiões da Galáxia (2008)', o='Guardians of the Galaxy (vol. 2)', a='2008–2010', n=25, t=SM, r='Dan Abnett, Andy Lanning', d='Paul Pelletier e outros',
  s='A formação que inspirou os filmes: Senhor das Estrelas, Rocket, Groot, Gamora e Drax.')
F('Guardiões da Galáxia (2013)', o='Guardians of the Galaxy (vol. 3)', a='2013–2015', n=27, t=SM, r='Brian Michael Bendis', d='Steve McNiven, Sara Pichelli e outros')
F('Guardiões da Galáxia (2015)', o='Guardians of the Galaxy (vol. 4)', a='2015–2017', n=19, t=SM, r='Brian Michael Bendis', d='Valerio Schiti')
F('Guardiões da Galáxia (2017)', o='All-New Guardians of the Galaxy', a='2017–2018', t=SM, r='Gerry Duggan', d='Aaron Kuder, Marcus To')
F('Guardiões da Galáxia (2019)', o='Guardians of the Galaxy (vol. 5)', a='2019–2020', n=12, t=SM, r='Donny Cates', d='Geoff Shaw')
F('Guardiões da Galáxia (2020)', o='Guardians of the Galaxy (vol. 6)', a='2020–2022', n=18, t=SM, r='Al Ewing', d='Juann Cabal')
F('Guardiões da Galáxia (2023)', o='Guardians of the Galaxy (vol. 7)', a='2023', n=10, t=SM, r='Collin Kelly, Jackson Lanzing', d='Kev Walker')
F('Guardiões da Galáxia', t=CO, s='Coleção com as fases dos Guardiões da Galáxia.')
F('Senhor Das Estrelas (2007)', o='Annihilation: Conquest – Starlord', a='2007', n=4, t=MS, r='Keith Giffen', d='Timothy Green II')
F('Senhor Das Estrelas (2014)', o='Legendary Star-Lord', a='2014–2015', n=12, t=SM, r='Sam Humphries', d='Paco Medina')
F('Kitty Pryde e Senhor das Estrelas', o='Kitty Pryde and Star-Lord', a='2015', n=3, t=MS, r='Sam Humphries', d='Alti Firmansyah')
F('Surfista Prateado (1968)', o='The Silver Surfer (vol. 1)', a='1968–1970', n=18, t=SM, r='Stan Lee', d='John Buscema, Jack Kirby', s='A primeira série do Surfista: exilado na Terra por Galactus.')
F(['Surfista Prateado - Requiem', 'Surfista Prateado Requiem'], o='Silver Surfer: Requiem', a='2007', n=4, t=MS, r='J. Michael Straczynski', d='Esad Ribić', s='O Surfista descobre que está morrendo.')
F('Surfista Prateado Negro', o='Silver Surfer: Black', a='2019', n=5, t=MS, r='Donny Cates', d='Tradd Moore', s='Jogado no passado, o Surfista encara Knull.')
F('Surfista Prateado Renasce', o='Silver Surfer: Rebirth', a='2022', n=5, t=MS, r='Ron Marz', d='Ron Lim')
F('Luz Fantasma', o='Silver Surfer: Ghost Light', a='2023', n=5, t=MS, r='John Jennings', d='Valentine De Landro')
F('Surfista Prateado', t=CO, s='Coleção com as fases do Surfista Prateado.')
F(['O Devorador (1999)', 'Galactus'], o='Galactus the Devourer', a='1999', n=6, t=MS, r='Louise Simonson', d='John Buscema', s='A batalha final entre o universo Marvel e Galactus.')
F('Thanos (2019)', o='Thanos (2019)', a='2019', n=6, t=MS, r='Tini Howard', d='Ariel Olivetti')
F('Um Mundo nas Mãos do Destino (2025)', o='One World Under Doom', a='2025', n=9, t=EV, r='Ryan North', d='R. B. Silva', s='Doutor Destino vira Mago Supremo e se declara imperador do mundo.')

# ---------------------------------------------------------------- Vingadores e eventos
F('Vingadores (Volume 1) (1963)', o='The Avengers (vol. 1)', a='1963–1996', n=402, t=SM, r='Stan Lee e outros', d='Jack Kirby e outros', s='A primeira revista dos Maiores Heróis da Terra.')
F('Vingadores Sombrios (2009)', o='Dark Avengers', a='2009–2010', n=16, t=SM, r='Brian Michael Bendis', d='Mike Deodato', s='Norman Osborn monta seus próprios Vingadores com vilões disfarçados.')
F('Vingadores Sombrios (2012)', o='Dark Avengers #175–190', a='2012–2013', t=SM, r='Jeff Parker', d='Declan Shalvey, Kev Walker')
F('Vingadores Vs X-Men (2012)', o='Avengers vs. X-Men', a='2012', n=12, t=EV, r='Bendis, Aaron, Brubaker, Fraction, Hickman', d='John Romita Jr., Olivier Coipel, Adam Kubert',
  s='A Força Fênix volta à Terra e as duas equipes entram em guerra por causa de Esperança.')
F('Vingadores - Armageddon (2026)', o='Avengers: Armageddon', a='2026', n=5, t=EV, r='Chip Zdarsky', d='Frank Alpizar, Delio Diaz', w='web',
  s='Evento que desmonta e refaz os Vingadores, comparado a A Queda dos Vingadores.')
F('Era de Ultron (2013)', o='Age of Ultron', a='2013', n=10, t=EV, r='Brian Michael Bendis', d='Bryan Hitch, Carlos Pacheco, Brandon Peterson', s='Ultron já venceu; os heróis que restam tentam mudar o passado.')
F('Dinastia M', o='House of M', a='2005', n=8, t=EV, r='Brian Michael Bendis', d='Olivier Coipel', s='Wanda refaz a realidade e termina com a frase "Chega de mutantes".')
F('Dizimação - Herdeiro M', o='Son of M', a='2006', n=6, t=MS, r='David Hine', d='Roy Allan Martinez', s='Mercúrio, sem poderes, tenta devolver os poderes aos mutantes.')
F('Essência do Medo (2010)', o='Fear Itself', a='2011', n=7, t=EV, r='Matt Fraction', d='Stuart Immonen', s='A Serpente, deus do medo, toma a Terra com seus Dignos.')
F('Guerras Secretas (2015)', o='Secret Wars (2015)', a='2015–2016', n=9, t=EV, r='Jonathan Hickman', d='Esad Ribić', s='Depois que os universos colidem, só resta o Mundo Bélico, um retalho de realidades governado por Destino.')
F('Guerra Silenciosa (2007)', o='Silent War', a='2007', n=6, t=MS, r='David Hine', d='Frazer Irving', s='Os Inumanos declaram guerra aos Estados Unidos.')
F('Guerra Sinistra', o='Sinister War', a='2021', n=4, t=MS, r='Nick Spencer', d='Mark Bagley')
F('Illuminati (2007)', o='New Avengers: Illuminati', a='2006–2008', n=5, t=MS, r='Brian Michael Bendis, Brian Reed', d='Jim Cheung', s='As reuniões secretas de Xavier, Reed, Tony, Strange, Raio Negro e Namor.')
F('Illuminati (2016)', o='The Illuminati (2016)', a='2015–2016', n=7, t=SM, r='Joshua Williamson', d='Shawn Crystal', s='O Capuz reúne vilões numa sociedade secreta.')
F('Invasão Secreta (2008)', o='Secret Invasion', a='2008', n=8, t=EV, r='Brian Michael Bendis', d='Leinil Francis Yu', s='Os Skrulls estavam infiltrados entre os heróis.')
F('Invasão Secreta Vol. 02', o='Secret Invasion (2022)', a='2022–2023', n=5, t=MS, r='Ryan North', d='Francesco Mobili')
F('Pecado Original', o='Original Sin', a='2014', n=8, t=EV, r='Jason Aaron', d='Mike Deodato', s='O Vigia é assassinado e seus segredos se espalham.')
F('Terra das Sombras', o='Shadowland', a='2010', n=5, t=EV, r='Andy Diggle', d='Billy Tan', s='O Demolidor assume o Tentáculo e constrói uma fortaleza em Hell\'s Kitchen.')
F('Dark Ages (2021)', o='Dark Ages', a='2021–2022', n=6, t=MS, r='Tom Taylor', d='Iban Coello', s='A eletricidade acaba no mundo inteiro.')
F('Darkhold', o='Darkhold (Alpha, Omega e especiais)', a='2021–2022', t=EV, r='Steve Orlando', d='Cian Tormey e outros', s='Heróis leem o livro proibido para deter Chthon.')
F('Jovens Vingadores #1 (2005 - 2006)', o='Young Avengers', a='2005–2006', n=12, t=SM, r='Allan Heinberg', d='Jim Cheung', s='Jovens heróis ligados aos Vingadores formam sua própria equipe.')
F('Jovens Vingadores #2', o='Young Avengers (vol. 2)', a='2013–2014', n=15, t=SM, r='Kieron Gillen', d='Jamie McKelvie')
F('Jovens Vingadores & Fugitivos | Guerra Civil', o='Civil War: Young Avengers & Runaways', a='2006', n=4, t=MS, r='Zeb Wells', d='Stefano Caselli')
F('Jovens Vingadores & Fugitivos | Invasão Secreta', o='Secret Invasion: Runaways/Young Avengers', a='2008', n=3, t=MS, r='Christopher Yost', d='Takeshi Miyazawa')
F('Jovens Vingadores Apresentam', o='Young Avengers Presents', a='2008', n=6, t=MS)
F('Reinado Sombrio', o='Dark Reign: Young Avengers', a='2009', n=5, t=MS, r='Paul Cornell', d='Mark Brooks')
F('Jovens Vingadores', t=CO, s='Coleção com as fases dos Jovens Vingadores.')
F('A Busca Pelo Visão - A Busca Pelo Visão Vingadores da Costa Oeste V2', o='Vision Quest (West Coast Avengers #42–50)', a='1989', t='Arco', r='John Byrne', d='John Byrne',
  s='O Visão é desmontado e reconstruído sem emoções.')
F('Visão (2001)', o='Avengers Icons: The Vision', a='2002', n=4, t=MS, r='Geoff Johns', d='Ivan Reis')
F('Visão (2015)', o='The Vision', a='2015–2016', n=12, t=SM, r='Tom King', d='Gabriel Hernandez Walta', s='O Visão cria uma família sintética no subúrbio. Muito premiada.')
F('Magneto (2000)', o='Magneto: Dark Seduction', a='2000', n=4, t=MS, r='Fabian Nicieza', d='Roger Cruz')
F('Magneto (2011)', o='Magneto: Not a Hero', a='2011–2012', n=4, t=MS, r='Skottie Young', d='Clay Mann')
F('Magneto (2014)', o='Magneto (2014)', a='2014–2015', n=21, t=SM, r='Cullen Bunn', d='Gabriel Hernandez Walta', s='Magneto caça sozinho quem ameaça os mutantes.')

# ---------------------------------------------------------------- Marvel solo
F('Agente Americano', o='U.S.Agent (2020)', a='2020–2021', n=5, t=MS, r='Christopher Priest', d='Georges Jeanty')
F('Capitão América (2025)', o='Captain America (vol. 11)', a='2025–', t=SM, r='Chip Zdarsky', d='Valerio Schiti', s='Steve Rogers enfrenta a nova Latvéria de Destino.')
F('Homem de Ferro (2026)', o='Iron Man (vol. 7)', a='2026–', t=SM, r='Joshua Williamson', d='Carmen Carnero', w='web')
F('Doutor Estranho (2023)', o='Doctor Strange (vol. 7)', a='2023–2024', n=18, t=SM, r='Jed MacKay', d='Pasqual Ferry')
F('Colégio Estranho (2020)', o='Strange Academy', a='2020–2022', n=18, t=SM, r='Skottie Young', d='Humberto Ramos', s='A escola de magia do Doutor Estranho.')
F('Drácula', o='The Tomb of Dracula', a='1972–1979', n=70, t=SM, r='Marv Wolfman', d='Gene Colan', s='Drácula contra os caçadores de vampiros. Estreou Blade.')
F('Duende Dourado', o='Gold Goblin', a='2022–2023', n=5, t=MS, r='Christopher Cantwell', d='Lan Medina')
F(['Duende Vermelho (2023)', 'Duende Vermelho'], o='Red Goblin', a='2023', n=10, t=SM, r='Alex Paknadel', d='Jan Bazaldua')
F('Hulk e Wolverine: Seis Horas', o='Hulk/Wolverine: 6 Hours', a='2003', n=4, t=MS, r='Bruce Jones', d='Scott Kolins')
F('Hulk: Cinza (2003)', o='Hulk: Gray', a='2003–2004', n=6, t=MS, r='Jeph Loeb', d='Tim Sale', s='Banner relembra as primeiras noites do Hulk cinza.')
F('Imortal Hulk', o='Immortal Hulk', a='2018–2021', n=50, t=SM, r='Al Ewing', d='Joe Bennett', s='O Hulk como terror: Banner não consegue morrer e algo do além o espera.')
F('Infernal Hulk (2025)', o='Infernal Hulk', a='2025–', t=SM, r='Phillip Kennedy Johnson', d='Nic Klein')
F('Infernal Hulk - Guerra Hulk (2025)', o='Infernal Hulk vs. (one-shots)', a='2026', t=ES, w='web',
  s='A Marcha para a Guerra Hulk: em especiais avulsos o Hulk Infernal enfrenta Wolverine, Homem-Aranha e o Quarteto Fantástico. Ler depois de Infernal Hulk #10.')
F('Inumanos (1998)', o='Inhumans (vol. 2)', a='1998–1999', n=12, t=MS, r='Paul Jenkins', d='Jae Lee', s='Attilan sob ataque, vista por cada membro da família real. Ganhou o Eisner.')
F('Justiceiro (1986)', o='The Punisher (1986)', a='1986', n=5, t=MS, r='Steven Grant', d='Mike Zeck', s='A primeira série solo do Justiceiro.')
F('Justiceiro (2000)', o='The Punisher (Marvel Knights)', a='2000–2001', n=12, t=MS, r='Garth Ennis', d='Steve Dillon', s='"Bem-vindo de volta, Frank": o Justiceiro de Ennis em sua melhor forma.')
F('Justiceiro (2025)', o='Punisher: Red Band', a='2025–2026', n=5, t=MS, r='Benjamin Percy', d='Julius Ohta', w='web', s='Frank Castle volta sem memória e só com vontade de vingança.')
F('Justiceiro (2026)', o='Punisher (2026)', a='2026–', t=SM, r='Benjamin Percy', d='José Luis Soares', w='web', s='Frank ainda sem memória encara o retorno de Retalho.')
F('Luke Cage, Heroi de Aluguel (1972)', o='Luke Cage, Hero for Hire', a='1972–1973', t=SM, r='Archie Goodwin', d='George Tuska, John Romita', s='A estreia de Luke Cage.')
F('Marvel Boy (2000)', o='Marvel Boy', a='2000–2001', n=6, t=MS, r='Grant Morrison', d='J. G. Jones')
F('O Coisa (2006)', o='The Thing (vol. 2)', a='2006', n=8, t=SM, r='Dan Slott', d='Andrea Di Vito')
F('Sentinela', o='The Sentry (vol. 2)', a='2005–2006', n=8, t=MS, r='Paul Jenkins', d='John Romita Jr.')
F('Shang-Chi (2021)', o='Shang-Chi (vol. 2)', a='2021–2022', n=12, t=SM, r='Gene Luen Yang', d='Dike Ruan e outros', s='Shang-Chi herda a Sociedade das Cinco Armas do pai.')
F('Star Wars: Darth Maul (2000)', o='Star Wars: Darth Maul', e='Dark Horse', a='2000', n=4, t=MS, r='Ron Marz', d='Jan Duursema', s='Maul caça o Sol Negro antes de A Ameaça Fantasma.')
F('Star Wars: Jedi (2003)', o='Star Wars: Jedi', e='Dark Horse', a='2003–2004', n=5, t=ES, s='Especiais com Mace Windu, Shaak Ti, Aayla Secura, Conde Dookan e Yoda nas Guerras Clônicas.')
F('Star Wars: O Legado de Vader', o='Star Wars: Legacy of Vader', a='2025–2026', n=12, t=SM, r='Charles Soule', d='Luke Ross', s='Kylo Ren em busca do legado do avô.')
F('Star Wars: A Queda de Kylo Ren (2026)', o='Star Wars: The Fall of Kylo Ren', a='2026', n=5, t=MS, r='Charles Soule', d='Will Sliney', w='web',
  s='Kylo Ren volta à Primeira Ordem como Líder Supremo; leva até A Ascensão Skywalker.')
F('Predador - Sanguinário (2026)', o='Predator: Bloodshed', a='2026', n=5, t=MS, r='Jordan Morris', d='Roland Boschi', w='web', s='Um Predador invade um torneio clandestino de lutadores.')
F('Predador Vs Planeta dos Macacos (2026)', o='Predator vs. The Planet of the Apes', a='2026', n=5, t=MS, r='Greg Pak', d='Alan Robinson', w='web')
F('Godzilla Destrói o Universo Marvel (2025)', o='Godzilla Destroys the Marvel Universe', a='2025', n=5, t=MS, r='Gerry Duggan', d='Javier Garrón', w='web',
  s='Godzilla atravessa o universo Marvel e heróis e vilões se unem para pará-lo.')
F('Marvel Vs DC', o='DC vs. Marvel / Marvel vs. DC', e='Marvel e DC', a='1996', n=4, t=EV, r='Ron Marz, Peter David', d='Dan Jurgens, Claudio Castellini', s='Os dois universos se enfrentam em lutas votadas pelos leitores.')
F('Marvel Zombies I (2006)', o='Marvel Zombies', a='2005–2006', n=5, t=MS, r='Robert Kirkman', d='Sean Phillips', s='Os heróis viram zumbis famintos.')
F('Marvel Zombies II (2007)', o='Marvel Zombies 2', a='2007–2008', n=5, t=MS, r='Robert Kirkman', d='Sean Phillips')
F('Esquadrão Supremo (2006)', o='Squadron Supreme (2006)', a='2006', n=7, t=SM, r='J. Michael Straczynski', d='Gary Frank')
F('Esquadrão Supremo (2016)', o='Squadron Supreme (2015)', a='2015–2017', n=15, t=SM, r='James Robinson', d='Leonard Kirk')
F('Warhammer 40.000 - Marneus Calgar (2020)', o='Warhammer 40,000: Marneus Calgar', a='2020–2021', n=5, t=MS, r='Kieron Gillen', d='Jacen Burrows')
F('Warhammer 40.000 - As Irmãs de Batalha (2021)', o='Warhammer 40,000: Sisters of Battle', a='2021', n=5, t=MS, r='Torunn Grønbekk', d='Edgar Salazar')

# ---------------------------------------------------------------- DC: Batman
F('Batman (1940-2011)', o='Batman (vol. 1)', a='1940–2011', n=713, t=SM, r='Bill Finger e outros', d='Bob Kane e outros', s='A revista própria do Batman, que estreou o Coringa e a Mulher-Gato no #1.')
F('Os Novos 52 - Batman', o='Batman (vol. 2)', a='2011–2016', n=52, t=SM, r='Scott Snyder', d='Greg Capullo', s='A Corte das Corujas, A Morte da Família, Ano Zero e Fim de Jogo.')
F('Batman (2016-2025)', o='Batman (vol. 3)', a='2016–2025', t=SM, r='Tom King, James Tynion IV, Joshua Williamson, Chip Zdarsky, Jeph Loeb', d='David Finch, Mikel Janín, Jorge Jiménez, Jim Lee',
  s='Do Renascimento até Silêncio 2: o noivado com a Mulher-Gato, Guerra do Coringa e Estado de Terror.')
F('Batman (2025-Atual)', o='Batman (vol. 4)', a='2025–', t=SM, r='Matt Fraction', d='Jorge Jiménez')
F('Detective Comics (2016)', o='Detective Comics #934–', a='2016–', t=SM, r='James Tynion IV, Peter Tomasi, Mariko Tamaki, Ram V, Tom Taylor', d='Eddy Barrows, Brad Walker, Dan Mora, Rafael Albuquerque e outros',
  s='A revista mais antiga da DC, onde o Batman estreou em 1939, continua na numeração original.')
F('Batman Eterno', o='Batman Eternal', a='2014–2015', n=52, t='Semanal', r='Scott Snyder, James Tynion IV e outros', d='Jason Fabok e outros', s='Gordon é preso e Gotham desaba em um ano de histórias semanais.')
F('Batman: O Cavaleiro das Trevas', o='Batman: The Dark Knight (vol. 2)', a='2011–2014', t=SM, r='David Finch, Gregg Hurwitz', d='David Finch e outros')
F('Batman & Robin (2009)', o='Batman and Robin', a='2009–2011', n=26, t=SM, r='Grant Morrison, Peter Tomasi', d='Frank Quitely, Philip Tan e outros', s='Dick Grayson vira Batman e Damian, Robin.')
F('Batman - O Retorno de Bruce Wayne (2010)', o='Batman: The Return of Bruce Wayne', a='2010', n=6, t=MS, r='Grant Morrison', d='Chris Sprouse, Frazer Irving, Yanick Paquette e outros', s='Bruce atravessa a história da Pré-história ao presente.')
F(['Batman A Queda do Morcego', 'Detective Comics Knightfall', 'A Queda do Morcego (1993)'], o='Batman: Knightfall', a='1993', t=EV, r='Chuck Dixon, Doug Moench, Alan Grant', d='Jim Aparo, Graham Nolan, Norm Breyfogle e outros',
  s='Bane solta os loucos do Arkham para esgotar o Batman antes de enfrentá-lo.')
F('Batman: O Cavaleiro das Trevas (1986)', o='Batman: The Dark Knight Returns', a='1986', n=4, t=MS, r='Frank Miller', d='Frank Miller, Klaus Janson', s='Um Bruce Wayne de 55 anos volta à ativa. Clássico absoluto.')
F('Batman: O Filho do Demônio (1987)', o='Batman: Son of the Demon', a='1987', n=1, t=GN, r='Mike W. Barr', d='Jerry Bingham', s='Bruce e Talia al Ghul se casam: a história que gerou Damian.')
F('Batman - O Último Cavaleiro da Terra (2019)', o='Batman: Last Knight on Earth', a='2019', n=3, t=MS, r='Scott Snyder', d='Greg Capullo', s='Bruce acorda num futuro devastado, com a cabeça do Coringa como companhia.')
F('Batman – Três Coringas (2020)', o='Batman: Three Jokers', a='2020', n=3, t=MS, r='Geoff Johns', d='Jason Fabok')
F('Batman - Silencio 2 (2025)', o='Batman: Hush 2 (Batman #158–163)', a='2025', n=6, t='Arco', r='Jeph Loeb', d='Jim Lee', s='Silêncio volta 20 anos depois.')
F('Batman - Lendas do Cavaleiro das Trevas - Estufa (1993)', o='Legends of the Dark Knight #42–43: Hothouse', a='1993', n=2, t='Arco', r='John Francis Moore', d='P. Craig Russell')
F('Batman - Lendas do Cavaleiro das Trevas - Mais Sombrio Que a Morte (2006)', o='Legends of the Dark Knight', t='Arco')
F('Batman Vs Hulk', o='Batman vs. The Incredible Hulk', e='DC e Marvel', a='1981', n=1, t=ES, r='Len Wein', d='José Luis García-López', s='O Coringa se alia ao Modelador e Batman encara o Hulk.')
F('Batman do Futuro - Batman-Superchoque (2026)', o='Batman/Static: Beyond', a='2025–2026', n=6, t=MS, r='Evan Narcisse', d='Nikolas Draper-Ivey', w='web',
  s='Terry McGinnis e Virgil Hawkins se unem quando um apagão global derruba a tecnologia.')
F('Arcádia (2026)', o='Batman/Green Arrow/The Question: Arcadia', a='2025–2026', n=4, t=MS, r='Gabriel Hardman', d='Gabriel Hardman', w='web',
  s='Batman, Arqueiro Verde e Questão investigam uma cidade flutuante perto da Groenlândia.')
F('Batman: Dois Mundos (2026)', o='Batman of Two Worlds', a='2026', n=1, t=ES, r='Scott Snyder, Matt Fraction', w='web', s='Especial do Dia do Batman: o Batman encontra o Batman Absoluto.')
F('Batman: Sementes Ruins (2026)', o='Batman: Bad Seeds', a='2026', t=EV, r='Matt Fraction, G. Willow Wilson', d='Giuseppe Camuncoli, Cliff Rathburn', w='web',
  s='Uma noite longa em Gotham: a prefeita Pamela Isley e o comissário Vandal Savage em guerra.')
F('Batman: Arquivos Secretos', o='Batman: Secret Files', a='2021', t=ES)
F('Batman (coleção)', t=CO, s='Histórias avulsas do Batman, incluindo A Piada Mortal.')
F('Grandes Astros Batman', o='All-Star Batman', a='2016–2017', n=14, t=SM, r='Scott Snyder', d='John Romita Jr., Jock e outros')
F('Batman Absoluto', o='Absolute Batman', a='2024–', t=SM, r='Scott Snyder', d='Nick Dragotta', s='Um Bruce Wayne sem fortuna, gigante e de origem operária. Virou fenômeno de vendas.')
F('Batgirl (2024)', o='Batgirl (vol. 6)', a='2024–2026', n=24, t=SM, r='Tate Brombal', d='Takeshi Miyazawa', s='Cassandra Cain enfrenta a mãe, Lady Shiva.')
F('Barbara Gordon - Breakout (2026)', o='Barbara Gordon: Breakout', a='2026–', t=SM, r='Mariko Tamaki', d='Amancay Nahuelpan', w='web')
F('Cara de Barro (2026)', o='Clayface: Celebrity Dirt', a='2026', n=6, t=MS, r='Jude Ellison S. Doyle', d='Fran Galán', w='web',
  s='Basil Karlo foge do Arkham e descobre um sósia que virou estrela no lugar dele.')
F('Capuz Vermelho e os Fora da Lei', o='Red Hood and the Outlaws (vol. 1)', a='2011–2015', n=40, t=SM, r='Scott Lobdell', d='Kenneth Rocafort e outros', s='Jason Todd, Estelar e Arsenal.')
F('Capuz Vermelho & Arsenal (2015)', o='Red Hood/Arsenal', a='2015–2016', n=13, t=SM, r='Scott Lobdell', d='Denis Medri')
F('Capuz Vermelho e os Foras da Lei (2016)', o='Red Hood and the Outlaws (vol. 2)', a='2016–2018', t=SM, r='Scott Lobdell', d='Dexter Soy', s='Jason, Artemis e Bizarro: o "Trio Sombrio".')
F('Guerra de Gotham - Capuz Vermelho', o='Batman: Gotham War – Red Hood', a='2023', n=2, t=ES)
F('Asa Noturna (1995)', o='Nightwing (1995)', a='1995', n=4, t=MS, r='Dennis O\'Neil', d='Greg Land')
F('Asa Noturna (1996)', o='Nightwing (vol. 2)', a='1996–2009', n=153, t=SM, r='Chuck Dixon e outros', d='Scott McDaniel e outros', s='Dick Grayson protege Blüdhaven.')
F('Asa Noturna', o='Nightwing (vol. 3)', a='2011–2014', n=30, t=SM, r='Kyle Higgins', d='Eddy Barrows')
F('Asa Noturna (2016 - Atualmente)', o='Nightwing (vol. 4)', a='2016–', t=SM, r='Tim Seeley, Tom Taylor, Dan Watters', d='Javier Fernández, Bruno Redondo e outros',
  s='A fase de Tom Taylor e Bruno Redondo (a partir do #78) é das mais elogiadas do herói.')
F('Asa Noturna: O Retorno de Alfred (1996)', o='Nightwing: Alfred\'s Return', a='1995', n=1, t=ES)
F('Arlequina Vol.1 (2000)', o='Harley Quinn (vol. 1)', a='2000–2004', n=38, t=SM, r='Karl Kesel, A. J. Lieberman', d='Terry Dodson e outros')
F('Arlequina', o='Harley Quinn (vol. 2)', a='2014–2016', n=30, t=SM, r='Amanda Conner, Jimmy Palmiotti', d='Chad Hardin', s='Arlequina se muda para Coney Island.')
F('Arlequina Vol.3 (2016-2020)', o='Harley Quinn (vol. 3)', a='2016–2020', n=75, t=SM, r='Amanda Conner, Jimmy Palmiotti, Sam Humphries', d='Chad Hardin, John Timms e outros')
F('Arlequina Vol.4 (2021-Atual)', o='Harley Quinn (vol. 4)', a='2021–', t=SM, r='Stephanie Phillips, Tini Howard, Elliott Kalan', d='Riley Rossmo e outros')
F('Harleen (2019)', o='Harleen', a='2019', n=3, t=MS, r='Stjepan Šejić', d='Stjepan Šejić', s='A queda de Harleen Quinzel pelo Coringa, como drama psicológico.')
F('Hera Venenosa (2022)', o='Poison Ivy', a='2022–', t=SM, r='G. Willow Wilson', d='Marcio Takara')

# ---------------------------------------------------------------- DC: Superman e outros
F('Action Comics (1938)', o='Action Comics', a='1938–', t=SM, r='Jerry Siegel', d='Joe Shuster', s='O #1, de junho de 1938, apresentou o Superman e criou o gênero de super-heróis.')
F('Action Comics', o='Action Comics (vol. 2)', a='2011–2016', n=52, t=SM, r='Grant Morrison, Andy Diggle, Greg Pak', d='Rags Morales, Aaron Kuder e outros', s='O começo do Superman nos Novos 52.')
F('Superman', o='Superman (vol. 3)', a='2011–2016', n=52, t=SM, r='George Pérez, Scott Lobdell, Geoff Johns, Gene Luen Yang', d='Jesús Merino, John Romita Jr. e outros')
F('Superman (2018-2023)', o='Superman (vol. 5)', a='2018–2021', n=32, t=SM, r='Brian Michael Bendis', d='Ivan Reis e outros', s='Superman revela sua identidade secreta ao mundo.')
F('Superman (2023-Atual)', o='Superman (vol. 6)', a='2023–', t=SM, r='Joshua Williamson', d='Jamal Campbell, Dan Mora e outros', s='Lex Luthor, sem memória, trabalha na Superman Inc.')
F('Superman - Especiais e Eventos', t=CO, s='Anuais e especiais do Superman.')
F('Superman Absoluto', o='Absolute Superman', a='2024–', t=SM, r='Jason Aaron', d='Rafa Sandoval', s='Um Kal-El que cresceu em Krypton e chega à Terra como refugiado.')
F(['Superman - As Quatro Estações (1999)', 'Superman: As Quatro Estações'], o='Superman for All Seasons', a='1998', n=4, t=MS, r='Jeph Loeb', d='Tim Sale', s='O primeiro ano de Clark em Metrópolis, em quatro estações.')
F('Superman - Brainiac (2008)', o='Superman: Brainiac (Action Comics #866–870)', a='2008', n=5, t='Arco', r='Geoff Johns', d='Gary Frank', s='Superman descobre que Kandor foi roubada por Brainiac.')
F('Superman – Perdido (2023)', o='Superman: Lost', a='2023–2024', n=10, t=MS, r='Christopher Priest', d='Carlo Pagulayan', s='Clark fica 20 anos perdido no espaço; para Lois, foram minutos.')
F('Superman: Terra Um', o='Superman: Earth One', a='2010', n=1, t=GN, r='J. Michael Straczynski', d='Shane Davis')
F('Superman: O Estrangeiro (2026)', o='Superman: The Stranger', a='2026', n=6, t=MS, r='Wes Craig', d='Wes Craig', w='web', s='Superman da Era de Ouro, para leitores adultos (Black Label).')
F('Superman-Homem Aranha', o='DC/Marvel: Superman/Spider-Man e Marvel/DC: Spider-Man/Superman', e='DC e Marvel', a='2026', n=2, t=ES, w='web', s='Dois especiais do reencontro dos heróis, 50 anos depois do primeiro.')
F('Batman-Deadpool', o='Batman/Deadpool', e='DC e Marvel', a='2025', n=1, t=ES, r='Grant Morrison e outros', d='Dan Mora e outros', s='O primeiro encontro oficial DC/Marvel em mais de 20 anos.')
F('Batman-Superman V2 (2019-2020)', o='Batman/Superman (vol. 2)', a='2019–2021', n=22, t=SM, r='Joshua Williamson, Gene Luen Yang', d='David Marquez, Ivan Reis')
F('Supergirl (2025-Atual)', o='Supergirl (vol. 8)', a='2025–', t=SM, r='Sophie Campbell')
F('Supergirl: Mulher do Amanhã', o='Supergirl: Woman of Tomorrow', a='2021–2022', n=8, t=MS, r='Tom King', d='Bilquis Evely', s='Kara e uma garota em busca de vingança cruzam a galáxia. Base do filme da Supergirl.')
F('Mulher Maravilha (2023)', o='Wonder Woman (vol. 6)', a='2023–', t=SM, r='Tom King', d='Daniel Sampere', s='Diana vira inimiga pública nos EUA.')
F('Hiketeia (2003)', o='Wonder Woman: The Hiketeia', a='2002', n=1, t=GN, r='Greg Rucka', d='J. G. Jones', s='Diana dá proteção a uma jovem que o Batman está caçando.')
F('Mulher Maravilha Absoluta', o='Absolute Wonder Woman', a='2024–', t=SM, r='Kelly Thompson', d='Hayden Sherman', s='Diana criada no inferno, por Circe.')
F('Mulher Gato Absoluta', o='Absolute Catwoman', a='2026', n=6, t=MS, r='Che Grayson, Scott Snyder', d='Bengal', w='web')
F('Cassandra Cain', o='Absolute Cassandra Cain: The Shadow\'s Hand', a='2026', n=1, t=ES, r='Che Grayson', d='Matias Bergara', w='web')
F('Arqueiro Verde Absoluto', o='Absolute Green Arrow', a='2026', n=6, t=MS, r='Pornsak Pichetshote', d='Rafael Albuquerque', w='web', s='Um assassino mata bilionários corruptos e deixa flechas verdes.')
F('Flash Absoluto', o='Absolute Flash', a='2025–', t=SM, r='Jeff Lemire', d='Nick Robles', s='Wally West, um garoto ligado a uma base militar secreta.')
F('Lanterna Verde Absoluto', o='Absolute Green Lantern', a='2025–', t=SM, r='Al Ewing', d='Jahnoy Lindsay')
F('Caçador de Marte Absoluto', o='Absolute Martian Manhunter', a='2025–', t=SM, r='Deniz Camp', d='Javier Rodríguez', s='Um agente do FBI divide a mente com um ser marciano.')
F('Arqueiro Verde Vol.1 (1983)', o='Green Arrow (1983)', a='1983', n=4, t=MS, r='Mike W. Barr', d='Trevor Von Eeden', s='A primeira minissérie solo do Arqueiro.')
F('Arqueiro Verde Vol.4 (2010)', o='Green Arrow (vol. 4)', a='2010–2011', n=15, t=SM, r='J. T. Krul', d='Diogenes Neves')
F('Arqueiro Verde (2024-Atual)', o='Green Arrow (vol. 7)', a='2023–2025', t=SM, r='Joshua Williamson, Chris Condon', d='Sean Izaakse e outros', s='Oliver tenta reunir a família Arqueiro espalhada pelo tempo.')
F('Arqueiro Verde: Grandes Clássicos', o='Green Lantern/Green Arrow', a='1970–1972', t=CO, r='Dennis O\'Neil', d='Neal Adams', s='A dupla que levou racismo, drogas e política aos quadrinhos.')
F('Flashpoint', o='Flashpoint', a='2011', n=5, t=EV, r='Geoff Johns', d='Andy Kubert', s='Barry acorda num mundo sem Superman, com Thomas Wayne como Batman. Deu origem aos Novos 52.')
F('The Flash (2010)', o='The Flash (vol. 3)', a='2010–2011', n=12, t=SM, r='Geoff Johns', d='Francis Manapul')
F('Flash', o='The Flash (vol. 4)', a='2011–2016', n=52, t=SM, r='Francis Manapul, Brian Buccellato, Robert Venditti, Van Jensen', d='Francis Manapul e outros')
F('The Flash (2023)', o='The Flash (vol. 6)', a='2023–', t=SM, r='Simon Spurrier', d='Mike Deodato Jr.')
F('Lanterna Verde (1990)', o='Green Lantern (vol. 3)', a='1990–2004', n=181, t=SM, r='Gerard Jones, Ron Marz e outros', d='Pat Broderick e outros')
F('Lanterna Verde: Amanhecer Esmeralda I (1989)', o='Green Lantern: Emerald Dawn', a='1989–1990', n=6, t=MS, r='Keith Giffen, Gerard Jones', d='M. D. Bright', s='Como Hal Jordan ganhou o anel.')
F('Lanterna Verde: Mosaico (1992)', o='Green Lantern: Mosaic', a='1992–1993', n=18, t=SM, r='Gerard Jones', d='Cully Hamner e outros', s='John Stewart cuida de um planeta feito de pedaços de outros mundos.')
F('Lanterna Verde: Crepúsculo Esmeralda (1994)', o='Green Lantern: Emerald Twilight (#48–50)', a='1994', n=3, t='Arco', r='Ron Marz', d='Bill Willingham, Fred Haynes, Darryl Banks',
  s='Depois de uma tragédia, Hal Jordan toma uma decisão que muda a Tropa para sempre, e um novato herda o último anel.')
F('Lanterna Verde: Renascimento (2004)', o='Green Lantern: Rebirth', a='2004–2005', n=6, t=MS, r='Geoff Johns', d='Ethan Van Sciver', s='Hal Jordan volta, e a verdade sobre o que aconteceu com ele vem à tona.')
F('Lanterna Verde (2005)', o='Green Lantern (vol. 4)', a='2005–2011', n=67, t=SM, r='Geoff Johns', d='Ivan Reis, Doug Mahnke e outros', s='A Guerra dos Anéis, A Noite Mais Densa e o espectro emocional.')
F('Lanterna Verde', o='Green Lantern (vol. 5)', a='2011–2016', n=52, t=SM, r='Geoff Johns, Robert Venditti', d='Doug Mahnke, Billy Tan e outros')
F('Lanterna Verde: Os Novos Guardiões', o='Green Lantern: New Guardians', a='2011–2015', n=40, t=SM, r='Tony Bedard, Justin Jordan', d='Tyler Kirkham e outros', s='Kyle Rayner lidera um portador de cada cor.')
F(['Lanterna Verde T1 (2018)', 'Lanterna Verde T1 (2019)', 'Lanterna Verde - Enfrente Meu Poder (2018)'], o='The Green Lantern', a='2018–2019', n=12, t=SM, r='Grant Morrison', d='Liam Sharp',
  s='Hal como policial intergaláctico, em casos de ficção científica.')
F('Lanternas Verdes: BlackStars (2019)', o='Green Lantern: Blackstars', a='2020', n=3, t=MS, r='Grant Morrison', d='Xermánico')
F('Lanterna Verde: Terra Um (2018)', o='Green Lantern: Earth One', a='2018', n=1, t=GN, r='Corinna Bechko, Gabriel Hardman', d='Gabriel Hardman')
F('Lanterna Verde - 80 Anos (2020)', o='Green Lantern 80th Anniversary 100-Page Super Spectacular', a='2020', n=1, t='Antologia')
F('Lanterna Verde (2023 - Atualmente)', o='Green Lantern (vol. 8)', a='2023–', t=SM, r='Jeremy Adams', d='Xermánico', s='Hal volta para Coast City.')
F('Tropa dos Lanternas Verdes: Recarga (2005)', o='Green Lantern Corps: Recharge', a='2005–2006', n=5, t=MS, r='Geoff Johns, Dave Gibbons', d='Patrick Gleason')
F('Tropa dos Lanternas Verdes (2025 - Atual)', o='Green Lantern Corps (vol. 4)', a='2025–', t=SM, r='Jeremy Adams, Morgan Hampton', d='Fernando Pasarin')
F('Tropa dos Lanternas Verdes (1986)', o='Green Lantern Corps (vol. 1)', a='1986–1988', t=SM)
F('A Equipe Verde', o='The Green Team: Teen Trillionaires', a='2013–2014', n=8, t=SM, r='Art Baltazar, Franco Aureliani', d='Ig Guara')
F('Aquaman', o='Aquaman (vol. 7)', a='2011–2016', n=52, t=SM, r='Geoff Johns, Jeff Parker, Dan Abnett', d='Ivan Reis, Paul Pelletier e outros', s='Johns e Reis transformam Aquaman em herói respeitado.')
F('Constantine', o='Constantine', a='2013–2015', n=23, t=SM, r='Jeff Lemire, Ray Fawkes', d='Renato Guedes e outros')
F('Constantine O Hellblazer', o='Constantine: The Hellblazer', a='2015–2016', n=13, t=SM, r='Ming Doyle, James Tynion IV', d='Riley Rossmo')
F('Esquadrão Suicida', o='Suicide Squad (vol. 4)', a='2011–2014', n=30, t=SM, r='Adam Glass, Ales Kot, Matt Kindt', d='Federico Dallocchio e outros')
F('Senhor Incrível (2025)', o='Mr. Terrific: Year One', a='2025', n=6, t=MS, r='Al Letson', d='Valentine De Landro', w='web', s='A origem de Michael Holt, refeita e ampliada.')
F('Novos Deuses (2025)', o='New Gods (2025)', a='2025–2026', n=12, t=SM, r='Ram V', d='Evan Cagle')
F('Lobo (2026)', o='Lobo (vol. 4)', a='2026–', t=SM, r='Skottie Young', d='Jorge Corona', w='web')
F('Zatanna (2026)', o='Zatanna (vol. 4)', a='2026–', t=SM, r='Jamal Campbell', w='web')
F('Exterminador (2026)', o='Deathstroke: The Terminator', a='2026–', t=SM, r='Tony Fleecs', d='Carmine Di Giandomenico', w='web')
F('A Fúria de Nuclear (2026)', o='The Fury of Firestorm', a='2026', n=15, t=MS, r='Jeff Lemire', d='Rafael De Latorre', w='web')
F('Jovens Titãs (2026)', o='Teen Titans (vol. 7)', a='2026–', t=SM, r='Kyle Higgins', d='Daniele Di Nicuolo', w='web', s='Jovens heróis investigam um movimento que treina crianças para o combate.')
F('Legião de Super Heróis (2026)', o='Legion of Super-Heroes (vol. 9)', a='2026–', t=SM, r='Joshua Williamson', d='Hayden Sherman', w='web', s='No século 31, com heróis proibidos, Brainiac 5 reúne uma nova Legião.')
F('Patrulha do Destino (2026)', o='The Doom Patrol', a='2026–', t=SM, r='Darcy Van Poelgeest', d='Niko Henrichon', w='web', s='Falida, a Patrulha vira equipe de aluguel.')
F('Cavaleiros das Trevas de Aço II', o='Dark Knights of Steel II', a='2026–', n=12, t=MS, r='Tom Taylor', d='Otto Schmidt', w='web', s='A volta do mundo medieval de fantasia da DC.')
F('Liga da Justiça Sem Limites (2025)', o='Justice League Unlimited', a='2024–', t=SM, r='Mark Waid', d='Dan Mora', s='Todos os heróis da Terra viram membros da Liga, com base na Torre de Vigia.')
F('LJA Volume 1 (1960)', o='Justice League of America (vol. 1)', a='1960–1987', n=261, t=SM, r='Gardner Fox e outros', d='Mike Sekowsky e outros', s='A primeira revista da Liga da Justiça.')
F('LJA: Origens Secretas (2002)', o='JLA: Secret Origins', a='2002', n=1, t=ES, r='Paul Dini', d='Alex Ross')
F('Origens Secretas (1961)', o='Secret Origins (1961)', a='1961', n=1, t=ES)
F('Origens Secretas (1986)', o='Secret Origins (vol. 2)', a='1986–1990', n=50, t=SM, s='Cada edição conta a origem de um herói da DC.')
F('Origens Secretas (2014)', o='Secret Origins (vol. 3)', a='2014–2015', n=11, t=SM)
F('Crise nas Infinitas Terras (1985)', o='Crisis on Infinite Earths', a='1985–1986', n=12, t=EV, r='Marv Wolfman', d='George Pérez', s='Uma onda de antimatéria ameaça apagar todos os universos da DC. A primeira grande saga da editora.')
F('Crise no Tempo - Zero Hora (1994)', o='Zero Hour: Crisis in Time!', a='1994', n=5, t=EV, r='Dan Jurgens', d='Dan Jurgens', s='O tempo está sendo apagado e Parallax é o culpado.')
F('Crise Infinita (2005)', o='Infinite Crisis', a='2005–2006', n=7, t=EV, r='Geoff Johns', d='Phil Jimenez e outros', s='Superboy Primordial e Alexander Luthor querem refazer o multiverso.')
F('Crise Infinita - Especiais', o='Infinite Crisis (especiais)', a='2005–2006', t=ES)
F('Heróis em Crise (2018)', o='Heroes in Crisis', a='2018–2019', n=9, t=MS, r='Tom King', d='Clay Mann', s='Um massacre no Santuário, clínica secreta para heróis traumatizados.')
F('A Noite Final', o='The Final Night', a='1996', n=4, t=EV, r='Karl Kesel', d='Stuart Immonen', s='Um Devorador de Sóis apaga o Sol; Hal Jordan se redime.')
F('Saga Invasão (1990-1991)', o='Invasion!', a='1988–1989', n=3, t=EV, r='Keith Giffen, Bill Mantlo', d='Todd McFarlane e outros', s='Uma aliança alienígena invade a Terra.')
F('DC Renascimento', o='DC Universe: Rebirth', a='2016', n=1, t=ES, r='Geoff Johns', d='Gary Frank, Ethan Van Sciver, Ivan Reis, Phil Jimenez', s='Wally West volta e começa o Renascimento.')
F(['DC Tudo ou Nada (Especial)', 'Saga DC All In - Darkseid vs O Mundo'], o='DC All In Special', a='2024', n=1, t=ES, r='Scott Snyder, Joshua Williamson', d='Wes Craig, Daniel Sampere', s='Abre a fase All In e o Universo Absoluto.')
F('DC K.O. (2025)', o='DC K.O.', a='2025–2026', t=EV, r='Scott Snyder', d='Javier Fernández', s='Um torneio de luta entre heróis e vilões para enfrentar Darkseid.')
F('DC X Sonic', o='DC x Sonic the Hedgehog', a='2025', n=5, t=MS, r='Ian Flynn', d='Adam Bryce Thomas', w='web', s='Sonic e a Liga da Justiça contra Darkseid.')
F('Dceased (2019)', o='DCeased', a='2019', n=6, t=MS, r='Tom Taylor', d='Trevor Hairsine', s='A Equação Anti-Vida vira vírus zumbi.')
F('Dceased: Imortais', o='DCeased: Unkillables', a='2020', n=3, t=MS, r='Tom Taylor', d='Karl Mostert')
F('Dceased: Planeta Morto', o='DCeased: Dead Planet', a='2020', n=7, t=MS, r='Tom Taylor', d='Trevor Hairsine')
F('Dceased: Esperança no Fim do Mundo', o='DCeased: Hope at World\'s End', a='2020–2021', n=15, t=MS, r='Tom Taylor', d='Dustin Nguyen e outros')
F('Dceased: A Guerra dos Deuses Desmortos', o='DCeased: War of the Undead Gods', a='2022–2023', n=8, t=MS, r='Tom Taylor', d='Trevor Hairsine')
F('Injustiça - Deuses Entre Nós Ano 1 (2013)', o='Injustice: Gods Among Us – Year One', a='2013', n=12, t=MS, r='Tom Taylor', d='Jheremy Raapack e outros', s='O Coringa leva o Superman a uma tragédia, e o herói decide impor a paz à força. Prelúdio do jogo.')
F('Adão Negro - A Era Negra (2007-2008)', o='Black Adam: The Dark Age', a='2007–2008', n=6, t=MS, r='Geoff Johns', d='Doug Mahnke')
F('A Liga Jurássica (2022)', o='Jurassic League', a='2022', n=6, t=MS, r='Daniel Warren Johnson, Juan Gedeon', d='Juan Gedeon', s='A Liga da Justiça como dinossauros.')
F('A Ira de Espectro (1988)', o='Wrath of the Spectre', a='1988', n=4, t=MS, r='Michael Fleisher', d='Jim Aparo', s='Reúne as histórias do Espectro de Adventure Comics (1974–75).')
F('Senhor Milagre (1971)', o='Mister Miracle (vol. 1)', a='1971–1978', n=25, t=SM, r='Jack Kirby', d='Jack Kirby', s='O Quarto Mundo de Kirby: Scott Free, o maior artista de fuga do universo.')
F('O Sombra (1973)', o='The Shadow (1973)', a='1973–1975', n=12, t=SM, r='Dennis O\'Neil', d='Michael Kaluta')
F('Pacificador (1988)', o='Peacemaker (1988)', a='1988', n=4, t=MS, r='Paul Kupperberg', d='Tod Smith')
F('Perturbando a Paz (2022)', o='Peacemaker: Disturbing the Peace', a='2022', n=1, t=ES, r='Garth Ennis', d='Garry Brown')
F('Poderosa (1988)', o='Power Girl (1988)', a='1988', n=4, t=MS, r='Paul Kupperberg', d='Rick Hoberg')
F('Questão (1987)', o='The Question (1987)', a='1987–1990', n=36, t=SM, r='Dennis O\'Neil', d='Denys Cowan', s='Vic Sage em Hub City, com muita filosofia.')
F('Vigilante (1983)', o='The Vigilante', a='1983–1988', n=50, t=SM, r='Marv Wolfman e outros', d='Keith Pollard e outros')
F('Super Choque (2001)', o='Static Shock!: Rebirth of the Cool', e='DC/Milestone', a='2001', n=4, t=MS, r='Robert L. Washington III, Dwayne McDuffie')
F('Ícone (1993)', o='Icon', e='Milestone', a='1993–1997', n=42, t=SM, r='Dwayne McDuffie', d='M. D. Bright', s='Um alienígena que vive como homem negro desde a época da escravidão.')
F('InFamous', o='inFAMOUS', e='DC/Wildstorm', a='2011', n=6, t=MS, r='William Harms', d='Eric Nguyen', s='Ponte entre os jogos inFAMOUS 1 e 2.')
F('Mortal Kombat - Sangue e Trovão', o='Mortal Kombat: Blood & Thunder', e='Malibu Comics', a='1994', n=6, t=MS, r='Charles Marshall', d='Patrick Rolo')
F('Titãs (2008)', o='Titans (vol. 2)', a='2008–2011', n=38, t=SM, r='Judd Winick e outros', d='Ian Churchill e outros')
F('Titãs (2023)', o='Titans (2023) / New Titans', a='2023–', t=SM, r='Tom Taylor, John Layman', d='Nicola Scott e outros', s='Os Titãs assumem o lugar da Liga. A partir do #33 vira New Titans.')
F('WildC.A.T.s (2023)', o='WildC.A.T.s (2023)', a='2022–2023', n=12, t=SM, r='Matthew Rosenberg', d='Stephen Segovia')
F('John Constantine - A Brigada dos Encapotados', o='The Trenchcoat Brigade', e='Vertigo', a='1999', n=4, t=MS, r='John Ney Rieber', d='John Ridgway')

# ---------------------------------------------------------------- Vertigo
F('Sandman (1989)', o='The Sandman', e='DC/Vertigo', a='1989–1996', n=75, t=SM, r='Neil Gaiman', d='Sam Kieth, Mike Dringenberg, Jill Thompson, Kelley Jones, Marc Hempel e outros',
  s='Sonho, um dos Perpétuos, escapa de 70 anos de prisão. Um marco dos quadrinhos adultos.', c='Uma edição (#19) ganhou o World Fantasy Award de conto, caso único para um gibi.')
F('Hellblazer (1988)', o='Hellblazer', e='DC/Vertigo', a='1988–2013', n=300, t=SM, r='Jamie Delano, Garth Ennis, Warren Ellis, Brian Azzarello, Mike Carey, Peter Milligan e outros',
  d='John Ridgway, Steve Dillon, Sean Phillips, Marcelo Frusin e outros', s='John Constantine, mago trapaceiro de Liverpool. A série mais longa da Vertigo.')
F('Preacher (1995)', o='Preacher', e='DC/Vertigo', a='1995–2000', n=66, t=SM, r='Garth Ennis', d='Steve Dillon', s='Um pastor possuído por um ser poderoso sai pelos EUA atrás de Deus.')
F('Watchmen', o='Watchmen', e='DC', a='1986–1987', n=12, t=MS, r='Alan Moore', d='Dave Gibbons', s='Alguém mata heróis aposentados às vésperas de uma guerra nuclear. Única HQ na lista de melhores romances da revista Time.')
F('Patrulha do Destino', o='Doom Patrol (vol. 2) #19–63', e='DC/Vertigo', a='1989–1993', n=45, t=SM, r='Grant Morrison', d='Richard Case', s='A fase surreal de Morrison com a equipe de esquisitos.')

# ---------------------------------------------------------------- Image / Skybound / Top Cow
F(['Invencível (2003)', 'Invencível (coleção completa)'], o='Invincible', a='2003–2018', n=144, t=SM, r='Robert Kirkman', d='Cory Walker, Ryan Ottley', s='Mark Grayson, filho do maior herói da Terra, descobre a verdade sobre o pai. Virou série animada.')
F('Invencível - Guardiões do Globo (2010)', o='Guarding the Globe', a='2010–2011', n=6, t=MS, r='Phil Hester', d='Todd Nauck')
F(['Invencível Apresenta: Atom Eve (2007)', 'Invencível (coleção completa): Atom Eve'], o='Invincible Presents: Atom Eve', a='2007–2008', n=2, t=MS, r='Benito Cereno', d='Nate Bellegarde')
F(['Invencível Apresenta: Rex Splode e Atom Eve (2009)', 'Invencível (coleção completa): Atom Eve & Rex Splode'], o='Invincible Presents: Atom Eve & Rex Splode', a='2009', n=3, t=MS, r='Benito Cereno', d='Nate Bellegarde')
F('Invencível (coleção completa): Science Dog', o='Science Dog Special', t=ES, r='Robert Kirkman', d='Cory Walker')
F('Invencível - Battle Beast (2026)', o='Invincible Universe: Battle Beast', a='2025–', t=SM, r='Robert Kirkman', d='Ryan Ottley', w='web', s='Battle Beast procura alguém forte o bastante para matá-lo; se passa entre Invincible #19 e #55.')
F('Mulher-Spawn (2026)', o='She-Spawn', a='2026', n=5, t=MS, r='Gail Simone', d='Ig Guara', w='web', s='Jessica Priest enfrenta um culto angelical que quer sacrificar uma criança.')
F('A maldição de Sherlee Johnson (2025)', o='The Curse of Sherlee Johnson', a='2025–2026', t=MS, r='Daniel Henriques', d='Jonathan Glapion', w='web', s='Sherlee, menina morta em Spawn #5, volta com poderes misteriosos.')
F('Spawn - Rat City (2024)', o='Spawn: Rat City', a='2024–', t=SM, r='Erica Schultz', d='Zé Carlos', w='web', s='Um Spawn cem anos no futuro, numa cidade dividida entre elite e miseráveis.')
F('Spawn - Idade das Trevas (2025)', o='Spawn: The Dark Ages (2025)', a='2025', n=6, t=MS, r='Liam Sharp', d='Liam Sharp', s='O Spawn medieval volta.')
F('A Bíblia do Spawn (1999)', o='The Spawn Bible', t=ES, s='Guia do universo Spawn.')
F('Dead Space (2008)', o='Dead Space', a='2008', n=6, t=MS, r='Antony Johnston', d='Ben Templesmith', s='Prelúdio do jogo: a colônia de Aegis VII.')
F('Tech Jacket (2002)', o='Tech Jacket', a='2002–2003', n=6, t=SM, r='Robert Kirkman', d='E. J. Su')
F('The Maxx (1993)', o='The Maxx', a='1993–1998', n=35, t=SM, r='Sam Kieth', d='Sam Kieth', s='Um herói sem-teto que vive entre o mundo real e o Outback.')
F('The Savage Dragon', o='Savage Dragon', a='1992–', t=SM, r='Erik Larsen', d='Erik Larsen', s='Escrita e desenhada só por Erik Larsen desde 1992.')
F('The Darkness (1996)', o='The Darkness', e='Top Cow / Image', a='1996–2001', n=40, t=SM, r='Garth Ennis', d='Marc Silvestri', s='Um matador da máfia herda a força das Trevas aos 21 anos.')

# ---------------------------------------------------------------- Dark Horse, IDW, Dynamite e outras
F('300 (1998)', o='300', a='1998', n=5, t=MS, r='Frank Miller', d='Frank Miller, Lynn Varley (cores)', s='Os 300 espartanos nas Termópilas.')
F('Sin City (1992)', o='Sin City', a='1991–2000', t=CO, r='Frank Miller', d='Frank Miller', s='Histórias noir em preto e branco na Basin City.')
F('Hellboy (1993)', o='Hellboy', a='1993–', t=CO, r='Mike Mignola', d='Mike Mignola e outros', s='O investigador paranormal vindo do inferno.')
F('Hellboy – Apaixonado (2022)', o='Hellboy in Love', a='2022–2023', n=5, t=MS)
F('Umbrella Academy', o='The Umbrella Academy', a='2007–', t=CO, r='Gerard Way', d='Gabriel Bá', s='Irmãos adotivos com poderes tentam impedir o fim do mundo. Gabriel Bá é brasileiro.')
F('Aliens (1988)', o='Aliens (vol. 1)', a='1988–1989', n=6, t=MS, r='Mark Verheiden', d='Mark A. Nelson', s='Continuação direta do filme Aliens.')
F('Alien – A História Ilustrada (1979)', o='Alien: The Illustrated Story', e='Heavy Metal', a='1979', n=1, t=GN, r='Archie Goodwin', d='Walter Simonson', s='A adaptação oficial do filme de 1979.')
F('Alien vs. Predador – Três Mundos em Guerra (2010)', o='Aliens vs. Predator: Three World War', a='2010', n=6, t=MS, r='Randy Stradley', d='Rick Leonardi')
F('Predador (1989)', o='Predator (1989)', a='1989–1990', n=4, t=MS, r='Mark Verheiden', d='Chris Warner')
F('Predador – Vida e Morte (2016)', o='Predator: Life and Death', a='2016', n=4, t=MS, r='Dan Abnett', d='Brian Albert Thies')
F('Avatar – A Promessa', o='Avatar: The Last Airbender – The Promise', a='2012', n=3, t=GN, r='Gene Luen Yang', d='Gurihiru', s='Continua o desenho logo após o fim da guerra.')
F('Clube da Luta 2 (2015)', o='Fight Club 2', a='2015–2016', n=10, t=MS, r='Chuck Palahniuk', d='Cameron Stewart', s='A continuação oficial do livro, dez anos depois.')
F('Fallout New Vegas (2011)', o='Fallout: New Vegas – All Roads', a='2010', n=1, t=GN, r='Chris Avellone', d='Jean Diaz', s='Prelúdio do jogo.')
F('God of War (2018)', o='God of War (2018)', a='2018–2019', n=4, t=MS, r='Chris Roberson', d='Tony Parker', s='Kratos na Escandinávia antes do jogo de 2018.')
F('God of War (2010)', o='God of War (2010)', e='DC/Wildstorm', a='2010–2011', n=6, t=MS, r='Marv Wolfman', d='Andrea Sorrentino')
F('O Maskara', o='The Mask', a='1991', t=MS, r='John Arcudi', d='Doug Mahnke', s='A versão violenta que deu origem ao filme com Jim Carrey.')
F('The Witcher – O Urso e a Borboleta (2025)', o='The Witcher: The Bear and the Butterfly', a='2025', n=4, t=MS, r='Simon Spurrier', d='Stephen Green', w='web', s='Geralt disputa a caçada a um vampiro com um bruxo da Escola do Urso.')
F('Tomb Raider – Artefatos Sagrados (2026)', o='Tomb Raider: Sacred Artifacts', a='2026', n=4, t=MS, r='Casey Gilly', d='Antonio Di Caprio', w='web', s='Depois de um incêndio na Mansão Croft, Lara caça relíquias lendárias.')
F('O Último Ronin - Anos Perdidos', o='TMNT: The Last Ronin – The Lost Years', a='2023', n=5, t=MS, r='Kevin Eastman, Tom Waltz', d='Ben Bishop, SL Gallant, Kevin Eastman')
F('Tartarugas Ninjas (2011)', o='Teenage Mutant Ninja Turtles (IDW)', a='2011–', t=SM, r='Kevin Eastman, Tom Waltz, Sophie Campbell e outros', d='Dan Duncan, Mateus Santolouco e outros')
F('Tartarugas Ninjas - Especiais', o='TMNT (especiais IDW)', t=ES)
F('Tartarugas Ninjas - Nexo de Batalha (2026)', o='Teenage Mutant Ninja Turtles: Battle Nexus', a='2025–2026', t=MS, r='Tom Waltz, Sophie Campbell, Erik Burnham, Paul Allor, irmãos Escorza',
  d='Ben Bishop e outros', w='web', s='Presas no Nexo de Batalha, as Tartarugas enfrentam guerreiros lendários do multiverso.')
F('Transformers (2019)', o='Transformers (2019)', a='2019–2022', n=43, t=SM, r='Brian Ruckley', d='Angel Hernandez e outros')
F('Transformers - A Guerra Interior (2002)', o='Transformers: The War Within', e='Dreamwave', a='2002–2003', n=6, t=MS, r='Simon Furman', d='Don Figueroa', s='A origem da guerra em Cybertron.')
F('Transformers - A Era das Trevas (2003)', o='Transformers: The War Within – The Dark Ages', e='Dreamwave', a='2003–2004', n=6, t=MS, r='Simon Furman', d='Joe Ng')
F('Godzilla - Aqui Há Dragões (2023)', o='Godzilla: Here There Be Dragons', a='2023', n=5, t=MS, r='Frank Tieri', d='Inaki Miranda', s='Navegadores do século 16 descobrem monstros no mar.')
F('Godzilla - Aqui Há Alienígenas (2024)', o='Godzilla: Here There Be Aliens', a='2025', n=5, t=MS, r='Frank Tieri', d='Ángel Hernández', w='web', s='1954: invasão Xiliana e Mecha-King Ghidorah. Fecha a trilogia de Aqui Há Dragões.')
F('Ben 10 (2026)', o='Ben 10 (Dynamite)', a='2026–', t=SM, r='Joe Casey', d='Robert Carey', w='web', s='Os criadores originais (Man of Action) recontam a origem de Ben e do Omnitrix.')
F('O Exterminador do Futuro (2024)', o='The Terminator (Dynamite)', a='2024–', t=SM, r='Declan Shalvey', d='Luke Sparrow', w='web')
F('Thundercats (2024)', o='Thundercats (Dynamite)', a='2024–', t=SM, r='Declan Shalvey', d='Drew Moss')
F('Sobrenatural (2025)', o='Supernatural (Dynamite)', a='2025–', t=SM, r='Greg Pak', d='Eder Messias', w='web', s='Sam e Dean entre a 1ª e a 2ª temporada da série.')
F('Flash Gordon (2025)', o='Flash Gordon (Mad Cave)', a='2024–', t=SM, r='Jeremy Adams', d='Will Conrad', w='web', s='Flash acorda num planeta-prisão e cruza a galáxia para salvar Dale Arden.')
F('Aprendiz de Slasher (2025)', o='The Slasher\'s Apprentice', a='2025', n=5, t=MS, r='Justin Richards', d='Val Halvorson', w='web', s='Uma podcaster de terror vira aprendiz do seu assassino favorito.')
F('Synap (2026)', o='Synap', a='2024–2025', t=MS, r='Chris Moses', d='Andrea Giannini', w='web', s='2030: uma empresa de defesa constrói em segredo um robô gigante pilotado por médiuns.')
F('Speed Racer', o='Speed Racer: Tales from the Road', a='2025', t=ES, w='web', s='Histórias fechadas do Speed e do Corredor X.')
F('[2017] Saban\'s Go Go Power Rangers', o="Saban's Go Go Power Rangers", a='2017–2020', n=32, t=SM, r='Ryan Parrott', d='Dan Mora', s='Os primeiros dias dos Rangers originais.')
F('[2024] Power Rangers Prime', o='Power Rangers Prime', a='2024–2025', t=SM, r='Melissa Flores', d='Michael Yg', w='web')
F('[2026] Power Rangers: Sem limites', o='Power Rangers: Unlimited', a='2026–', t=SM, w='web', s='Trini Kwan vira a Tigre Atacante.')
F('Buffy – A Última Caça Vampiros (2021)', o='Buffy the Last Vampire Slayer', a='2021–2022', n=4, t=MS, r='Casey Gilly', d='Joe Jaro', s='Uma Buffy idosa num futuro dominado por vampiros.')
F('Extermínio (2009)', o='28 Days Later', a='2009–2011', n=24, t=SM, r='Michael Alan Nelson', d='Declan Shalvey', s='Continuação do filme de Danny Boyle.')
F('Crossed (2008)', o='Crossed', e='Avatar Press', a='2008–2010', n=10, t=MS, r='Garth Ennis', d='Jacen Burrows', s='Uma infecção transforma pessoas em sádicos. Terror pesado.')
F('Megaman X Sonic', o='Sonic & Mega Man: Worlds Collide', e='Archie Comics', a='2013', n=12, t=EV, r='Ian Flynn', s='Crossover de 12 partes entre as revistas de Sonic e Mega Man.')
F('Sonic (1993) Em andamento', o='Sonic the Hedgehog (Archie)', a='1993–2017', n=290, t=SM, s='A série americana mais longa baseada em videogame.')
F('Canção de Corvos', o='Bloodborne (Titan Comics)', e='Titan Comics', a='2018–2021', t=SM, r='Aleš Kot', d='Piotr Kowalski', s='Histórias em Yharnam, o mundo do jogo Bloodborne.')
F('Dark Souls (2016)', o='Dark Souls', e='Titan Comics', a='2016', n=4, t=MS, r='George Mann', d='Alan Quah')
F('Dead By Daylight - O Caipira (2026)', o='Dead by Daylight: The Hillbilly', e='Titan Comics', a='2026', t=MS, r='Derek Fridolfs', d='Dean Kotz', w='web', s='A origem do Caipira, um dos assassinos originais do jogo.')
F('Outlast', o='Outlast: The Murkoff Account', e='Red Barrels', a='2016–2017', t=MS, s='Quadrinho oficial que liga os jogos Outlast.')
F('Dante’s Inferno (2010)', o="Dante's Inferno", e='DC/Wildstorm', a='2010', n=6, t=MS, r='Christos Gage', d='Diego Latorre', s='Baseada no jogo inspirado na Divina Comédia.')
F('Prototype (2009)', o='Prototype', e='DC/Wildstorm', a='2009', n=6, t=MS, r='Dan Jolley', d='Darick Robertson', s='Prelúdio do jogo.')
F('Resident Evil (1998)', o='Resident Evil: The Official Comic Magazine', e='Image/Wildstorm', a='1998', n=5, t=SM)
F('Resident Evil: Code Veronica (2002)', o='Resident Evil: Code Veronica', a='2002', t=MS, s='Adaptação do jogo.')
F('Grifter', o='Grifter', e='Image/Wildstorm', a='1995–1996', n=10, t=SM)
F('Hit-Girl (2012)', o='Hit-Girl', e='Icon (Marvel)', a='2012–2013', n=5, t=MS, r='Mark Millar', d='John Romita Jr.')
F('Kick-Ass 1 (2007)', o='Kick-Ass', e='Icon (Marvel)', a='2008–2010', n=8, t=MS, r='Mark Millar', d='John Romita Jr.', s='Um adolescente sem poderes resolve virar super-herói.')
F('Kick-Ass 2 (2010)', o='Kick-Ass 2', e='Icon (Marvel)', a='2010–2012', n=7, t=MS, r='Mark Millar', d='John Romita Jr.')
F('Superior (2010)', o='Superior', e='Icon (Marvel)', a='2010–2012', n=7, t=MS, r='Mark Millar', d='Leinil Francis Yu', s='Um garoto com esclerose múltipla vira o herói do seu filme favorito.')
F('Elric - A Queda da Cidade dos Sonhos', s='Elric de Melniboné, o anti-herói de fantasia criado por Michael Moorcock.')
F('Massacre da Serra Elétrica: Livro do Medo', s='Quadrinho baseado na série de filmes de terror.')

F('Motoqueiro Fantasma (2006)', o='Ghost Rider (vol. 6)', a='2006–2009', n=35, t=SM, r='Daniel Way, Jason Aaron', d='Mark Texeira, Tan Eng Huat e outros', s='Johnny Blaze foge do inferno e descobre a verdadeira origem do Motoqueiro.')
F('Motoqueiro Fantasma (2022)', o='Ghost Rider (vol. 10)', a='2022–2023', t=SM, r='Benjamin Percy', d='Cory Smith')
F('Aranha-Fantasma (2019)', o='Ghost-Spider', a='2019–2020', t=SM, r='Seanan McGuire', d='Takeshi Miyazawa', s='Gwen Stacy, a Mulher-Aranha da Terra-65.')
F('Um Deus Ouvindo La Em Cima', o='Thanos: A God Up There Listening', a='2014', t=MS, r='Rob Williams')
F('Universo Meia-Noite', o='Midnight X-Men / Midnight Spider-Man / Midnight Fantastic Four', a='2026', t=SM, w='web', s='Nova linha de séries da Marvel em 2026.')
F(['Thanos'], t=CO, s='Coleção com histórias do Thanos.')
F(['Venom'], t=CO, s='Coleção com as fases do Venom.')
F(['Visão'], t=CO, s='Coleção com histórias do Visão.')
F(['Shang-Chi'], t=CO, s='Coleção com histórias de Shang-Chi.')
F(['Carnificina'], t=CO, s='Coleção com histórias do Carnificina.')
F(['Loki'], t=CO, s='Coleção com histórias do Loki.')
F(['Magneto'], t=CO, s='Coleção com histórias do Magneto.')
F(['Esquadrão Supremo'], t=CO, s='Coleção com as fases do Esquadrão Supremo.')
F(['Senhor Das Estrelas'], t=CO, s='Coleção com histórias do Senhor das Estrelas.')

# ---------------------------------------------------------------- Mangás
F('berserk', o='ベルセルク (Berserk)', e='Hakusensha', a='1989–', t=MG, r='Kentaro Miura', d='Kentaro Miura',
  s='Guts, o Espadachim Negro, contra demônios e o antigo amigo Griffith.', c='Miura morreu em 2021; a história continua com o Studio Gaga e Kouji Mori.')
F('black clover', o='ブラッククローバー', e='Shueisha', a='2015–', t=MG, r='Yūki Tabata', d='Yūki Tabata', s='Asta, um garoto sem magia, quer virar o Rei Mago.')
F('bleach', o='BLEACH', e='Shueisha', a='2001–2016', n='74 volumes (686 capítulos)', t=MG, r='Tite Kubo', d='Tite Kubo', s='Ichigo Kurosaki vira Shinigami substituto.')
F('chainsaw man', o='チェンソーマン', e='Shueisha', a='2018–', t=MG, r='Tatsuki Fujimoto', d='Tatsuki Fujimoto', s='Denji se funde ao demônio-motosserra Pochita.')
F('death note', o='DEATH NOTE', e='Shueisha', a='2003–2006', n='12 volumes (108 capítulos)', t=MG, r='Tsugumi Ohba', d='Takeshi Obata', s='Light Yagami acha um caderno que mata quem tiver o nome escrito nele.')
F('dragon ball', o='ドラゴンボール', e='Shueisha', a='1984–1995', n='42 volumes (519 capítulos)', t=MG, r='Akira Toriyama', d='Akira Toriyama', s='Goku, das aventuras de criança às batalhas contra Freeza, Cell e Majin Boo.')
F('dragon ball super', o='ドラゴンボール超', e='Shueisha', a='2015–', t=MG, r='Akira Toriyama', d='Toyotarō', s='A continuação depois da saga de Majin Boo.')
F('enen no shouboutai', o='炎炎ノ消防隊 (Fire Force)', e='Kodansha', a='2015–2022', n='34 volumes', t=MG, r='Atsushi Ohkubo', d='Atsushi Ohkubo', s='Bombeiros especiais enfrentam pessoas que entram em combustão.')
F('jujutsu kaisen', o='呪術廻戦', e='Shueisha', a='2018–2024', n='30 volumes (271 capítulos)', t=MG, r='Gege Akutami', d='Gege Akutami', s='Yuji Itadori engole um dedo de Sukuna e entra no mundo dos feiticeiros.')
F('jujutsu kaisen modulo', o='呪術廻戦≡ (Modulo)', e='Shueisha', a='2025–', t=MG, r='Gege Akutami', d='Yūji Iwasaki', s='Continuação que se passa décadas depois do final de Jujutsu Kaisen.')
F('nana', o='NANA', e='Shueisha', a='2000–2009 (em hiato)', n='21 volumes', t=MG, r='Ai Yazawa', d='Ai Yazawa', s='Duas jovens chamadas Nana dividem um apartamento em Tóquio.')
F('re zero', o='Re:ゼロから始める異世界生活', e='Media Factory / Kadokawa', a='2014–', t=MG, r='Tappei Nagatsuki (romance original)', s='Subaru vai parar em outro mundo e volta no tempo toda vez que morre.')
F('saint seiya', o='聖闘士星矢 (Os Cavaleiros do Zodíaco)', e='Shueisha', a='1986–1990', n='28 volumes', t=MG, r='Masami Kurumada', d='Masami Kurumada', s='Seiya e os Cavaleiros de Bronze protegem Atena.')
F('saint seiya the lost canvas', o='聖闘士星矢 THE LOST CANVAS 冥王神話', e='Akita Shoten', a='2006–2011', n='25 volumes', t=MG, r='Shiori Teshirogi', d='Shiori Teshirogi', s='A Guerra Santa contra Hades do século 18.')
F('tokyo revengers', o='東京卍リベンジャーズ', e='Kodansha', a='2017–2022', n='31 volumes', t=MG, r='Ken Wakui', d='Ken Wakui', s='Takemichi volta 12 anos no tempo para salvar a ex-namorada.')
F('vagabond', o='バガボンド', e='Kodansha', a='1998– (em hiato desde 2015)', n='37 volumes', t=MG, r='Takehiko Inoue', d='Takehiko Inoue', s='A vida do espadachim Miyamoto Musashi.')


# Sinopse geral sem spoiler das séries que estavam sem (chave = título original 'o' da ficha).
SINO = {
 'Cyclops': 'Ciclope lidera os X-Men no Alasca quando é emboscado pelos Carniceiros de Donald Pierce. Com o visor destruído e quase cego, ele precisa contar com uma mutante fugitiva para sobreviver à caçada.',
 'Rogue': 'Vampira deixa a vida tranquila com Gambit para encarar o passado na Irmandade de Mutantes, quando lembranças antigas voltam à tona, e vai atrás de Mística e Sina em busca de respostas.',
 'Magik and Colossus': 'Colossus vive escondido na Rússia, protegendo moradores de monstros e assombrado pelo que foi obrigado a fazer. Quando a irmã Illyana o encontra, os dois viram alvo de uma bruxa que caça usuários de magia.',
 'Generation X-23': 'Laura Kinney e a jovem Gabby seguem a pista de um plano perigoso e encontram um grupo novo de cobaias mutantes, que podem virar aliados ou inimigos.',
 'Marc Spector: Moon Knight': 'Marc Spector é sequestrado por gente que não sabe quem ele é de verdade. Começa um novo mistério para o Cavaleiro da Lua.',
 'Moon Knight: City of the Dead': 'Um jovem atacado por um culto da morte aparece quase sem vida na porta da Missão da Meia-Noite. Para salvá-lo, o Cavaleiro da Lua desce à Cidade dos Mortos, onde reencontra velhos inimigos.',
 'Daredevil (vol. 8)': 'Matt Murdock volta às ruas de Hell\'s Kitchen numa fase com romance, intriga e ação, ao lado de rostos conhecidos da Marvel.',
 'Daredevil (vol. 9)': 'Matt Murdock vira professor de Direito e divide o tempo entre as aulas e a vida de vigilante, enquanto um inimigo misterioso, Presságio, tem contas a acertar com ele.',
 'Daredevil: Woman Without Fear': 'Elektra assume o manto de Demolidor e precisa provar que pode proteger Hell\'s Kitchen do jeito dela.',
 'Daredevil vs. Punisher: Means and Ends': 'O Justiceiro decide eliminar um chefão do crime e o Demolidor fica no caminho: dois métodos de justiça em rota de colisão.',
 'Daredevil: Ninja': 'Matt Murdock vai ao Japão e se envolve numa guerra antiga entre o Tentáculo e a ordem de Stick, que o treinou.',
 'Spectacular Spider-Man (vol. 2)': 'Histórias de Peter Parker entre a sala de aula, onde virou professor, e a vida de herói, com vilões clássicos como Venom e Doutor Octopus.',
 'Friendly Neighborhood Spider-Man': 'Peter David escreve um Homem-Aranha mais de bairro, com humor e drama, na época em que Peter vive com os Vingadores.',
 'The Amazing Spider-Man (vol. 7)': 'Peter Parker está desempregado e procurando trabalho, mas o ataque do Rino atrapalha os planos e mostra que ameaças maiores se movem nas sombras.',
 'Miles Morales: Spider-Man (vol. 1)': 'Miles equilibra escola, família e a vida de Homem-Aranha no Brooklyn, enquanto novos inimigos aparecem no caminho.',
 'Miles Morales: Spider-Man (vol. 3)': 'Miles está de volta ao Brooklyn numa história de super-herói direta e cheia de ação, com problemas próximos e bem humanos.',
 'The Ultimates (2024)': 'Num mundo em que o Criador impediu o surgimento dos heróis, um grupo de rebeldes forma os Supremos para desfazer o que ele fez e derrubar seu Conselho.',
 'Ultimate Wolverine': 'No novo Universo Ultimate, Logan é o Soldado Invernal, um assassino controlado a serviço da República Eurasiana do Criador.',
 'Ultimate Origins': 'A história secreta do Universo Ultimate: como surgiram os supersoldados, os mutantes e os segredos por trás dos heróis.',
 'Ultimates 3': 'Os Supremos voltam a se reunir em meio a brigas internas e a um ataque que abala a equipe.',
 'What If...?': 'Histórias que mudam um detalhe do passado da Marvel e mostram como tudo teria sido diferente.',
 'Venom (vol. 3) / #150+': 'Um ex-soldado chamado Lee Price encontra o simbionte, e a parceria entre os dois é bem mais perigosa do que a de Eddie Brock.',
 'Edge of Venomverse': 'Heróis de outros mundos ganham um simbionte e viram versões de Venom.',
 'Venomized': 'Os Venenos, criaturas que se alimentam de simbiontes, invadem a Terra e começam a infectar os heróis.',
 'Extreme Venomverse': 'Antologia com versões de outros mundos de heróis que se unem a simbiontes.',
 'Carnage (2022)': 'O simbionte Carnificina, agora sem Cletus Kasady, procura um novo hospedeiro e um novo propósito.',
 'The Mighty Thor (2011)': 'Uma semente da Árvore do Mundo cai na Terra, perto de Asgard, e atrai a fome de Galactus.',
 'Thor: Ages of Thunder': 'Histórias míticas de Thor no tempo dos deuses nórdicos, lutando contra gigantes e defendendo Asgard.',
 'Thor: For Asgard': 'Thor, agora rei, tenta manter de pé uma Asgard em decadência, ameaçada por dentro e por fora, num conto épico nórdico.',
 'Guardians of the Galaxy (vol. 3)': 'Peter Quill e os Guardiões viram alvo depois que a Terra é declarada protegida pelos impérios da galáxia, e o pai de Peter, rei de Spartax, entra em cena.',
 'Guardians of the Galaxy (vol. 4)': 'Os Guardiões, agora com o Coisa e Kitty Pryde, seguem defendendo a galáxia enquanto Peter vive o peso de ter virado rei.',
 'All-New Guardians of the Galaxy': 'Os Guardiões, sem Peter no centro de tudo, saem pela galáxia atrás de um artefato poderoso e de novos problemas.',
 'Guardians of the Galaxy (vol. 5)': 'Uma nova ameaça cósmica força Peter Quill a reunir os Guardiões, velhos e novos, numa missão de proporções enormes.',
 'Guardians of the Galaxy (vol. 6)': 'Os Guardiões viram os protetores de uma galáxia em reconstrução, com Peter Quill tentando segurar a paz.',
 'Guardians of the Galaxy (vol. 7)': 'Expulsos e caçados, os Guardiões se escondem na Grootfall, uma cidade nascida do corpo de Groot, e tentam sobreviver como foras da lei.',
 'Annihilation: Conquest – Starlord': 'Peter Quill lidera um esquadrão de desajustados numa missão quase suicida contra uma invasão que domina o espaço Kree. É a origem dos Guardiões modernos.',
 'Legendary Star-Lord': 'Peter Quill vive como um ladrão espacial charmoso, sempre atrás de um último golpe e fugindo de inimigos e do próprio pai.',
 'Kitty Pryde and Star-Lord': 'Kitty Pryde e o Senhor das Estrelas se reencontram no Mundo Bélico das Guerras Secretas.',
 'Thanos (2019)': 'O começo da relação entre Thanos e Gamora, a filha adotiva que ele escolheu e a única que o obriga a encarar a própria loucura.',
 'Dark Avengers #175–190': 'Os Thunderbolts, agora Vingadores Sombrios, ficam presos num mundo estranho enquanto a equipe na Terra tenta trazê-los de volta.',
 'Sinister War': 'Um inimigo misterioso junta quase todos os vilões do Homem-Aranha para um ataque ao mesmo tempo.',
 'Secret Invasion (2022)': 'Os Skrulls voltam a se infiltrar na Terra, e Maria Hill e Nick Fury precisam descobrir em quem ainda dá para confiar.',
 'Young Avengers (vol. 2)': 'Wiccano, Hulkling, Loki e companhia enfrentam uma ameaça interdimensional que se alimenta de quem eles amam, numa aventura pop e cheia de estilo.',
 'Civil War: Young Avengers & Runaways': 'Os Jovens Vingadores e os Fugitivos se veem no meio da Guerra Civil, perseguidos pela S.H.I.E.L.D.',
 'Secret Invasion: Runaways/Young Avengers': 'Durante a invasão Skrull, os Jovens Vingadores e os Fugitivos se juntam, e os alienígenas têm interesse especial em um deles.',
 'Young Avengers Presents': 'Histórias solo de cada Jovem Vingador, mostrando quem eles são fora da equipe.',
 'Dark Reign: Young Avengers': 'No Reinado Sombrio, um grupo novo de jovens heróis, os Jovens Mestres, cruza o caminho dos Jovens Vingadores.',
 'Magneto: Not a Hero': 'Magneto descobre que alguém está se passando por ele e cometendo atrocidades em seu nome.',
 'U.S.Agent (2020)': 'John Walker vai a uma pequena cidade dos EUA para investigar uma morte e descobre uma conspiração ligada a uma grande empresa.',
 'Iron Man (vol. 7)': 'Madame Máscara manda a I.M.A. criar não uma nova armadura, mas um novo Tony Stark. Enquanto isso, Tony não faz ideia, e Melinda May fica de olho nele.',
 'Doctor Strange (vol. 7)': 'Stephen Strange e Clea, casados, dividem a tarefa de proteger a Terra das ameaças místicas.',
 'Gold Goblin': 'Norman Osborn, livre dos seus pecados, tenta de verdade ser um herói como o Duende Dourado.',
 'Red Goblin': 'O pequeno Normie Osborn se une a um simbionte e vira o Duende Vermelho, tentando ser um herói apesar do sobrenome.',
 'Hulk/Wolverine: 6 Hours': 'Hulk e Wolverine têm seis horas para atravessar a selva e salvar um garoto picado por uma cobra.',
 'Infernal Hulk': 'O Hulk e Bruce Banner foram separados, e algo antigo e terrível tomou o corpo do gigante. Sem poderes, Banner precisa impedir esse monstro de espalhar destruição.',
 'Marvel Boy': 'Noh-Varr, um jovem soldado Kree, cai na Terra e declara guerra à humanidade e a uma corporação viva e perigosa.',
 'The Thing (vol. 2)': 'Ben Grimm, rico de repente, tenta aproveitar a vida de milionário em Manhattan, sem deixar de ser o Coisa.',
 'Predator vs. The Planet of the Apes': 'Um Predador cai no Planeta dos Macacos, um mundo em que os humanos são servos. Uma astronauta presa nessa sociedade fica no meio de uma guerra entre humanos, macacos e caçadores Yautja.',
 'Marvel Zombies 2': 'Os heróis zumbis, depois de devorar o cosmos, voltam à Terra décadas depois, ainda famintos.',
 'Squadron Supreme (2006)': 'Os heróis superpoderosos de Poder Supremo agora trabalham para o governo, e o mundo começa a perceber o que isso significa.',
 'Squadron Supreme (2015)': 'Sobreviventes de mundos destruídos formam um novo Esquadrão Supremo, decididos a proteger a Terra com punho de ferro.',
 'Warhammer 40,000: Marneus Calgar': 'A história de Marneus Calgar, mestre dos Ultramarines, e das batalhas que forjaram o maior dos Space Marines.',
 'Warhammer 40,000: Sisters of Battle': 'As Irmãs de Batalha, guerreiras sagradas do Imperium, encaram uma missão de fé e guerra num planeta ameaçado.',
 'Batman (vol. 4)': 'Um novo começo para o Batman, com traje azul e cinza, Batmóvel novo e personagens inéditos, em aventuras que se fecham a cada edição.',
 'Batman: The Dark Knight (vol. 2)': 'Uma fuga em massa do Arkham deixa Gotham em caos, e o Batman precisa caçar os fugitivos enquanto novos vilões aparecem.',
 'Batman: Three Jokers': 'Batman, Batgirl e Capuz Vermelho descobrem que existem três Coringas ao mesmo tempo.',
 'All-Star Batman': 'O Batman precisa levar o Duas-Caras através do país enquanto assassinos, vilões e caçadores de recompensa tentam impedir.',
 'Barbara Gordon: Breakout': 'Barbara Gordon é presa por ajudar a família Batman e mandada para uma prisão de segurança máxima controlada por Vandal Savage, onde nada é o que parece.',
 'Red Hood/Arsenal': 'Jason Todd e Roy Harper abrem um negócio de heróis de aluguel, e as coisas saem do controle rapidinho.',
 'Nightwing (vol. 3)': 'Dick Grayson volta a ser o Asa Noturno e reencontra o circo onde cresceu, junto com um assassino ligado ao seu passado.',
 'Harley Quinn (vol. 1)': 'Arlequina tenta viver por conta própria longe do Coringa, com sua própria gangue e muito caos.',
 'Harley Quinn (vol. 3)': 'Arlequina segue a vida em Coney Island, entre o trabalho de psiquiatra, o roller derby e confusões absurdas.',
 'Harley Quinn (vol. 4)': 'Arlequina volta a Gotham decidida a ser heroína e reparar o mal que causou.',
 'Poison Ivy': 'Hera Venenosa cruza os Estados Unidos com um plano para acabar com a humanidade e salvar o planeta.',
 'Superman (vol. 3)': 'O Superman dos Novos 52: um Clark Kent mais jovem, solteiro e ainda aprendendo seu lugar no mundo.',
 'Superman: Earth One': 'Um jovem Clark Kent chega a Metrópolis sem saber o que fazer com seus poderes, até uma ameaça do espaço obrigá-lo a escolher.',
 'Batman/Superman (vol. 2)': 'Batman e Superman caçam heróis que foram secretamente infectados pelo Batman que Ri.',
 'Supergirl (vol. 8)': 'Kara volta a Midvale, a cidade onde começou como Supergirl, para recomeçar a vida, e encontra uma impostora que vinha protegendo o lugar no lugar dela.',
 'Absolute Catwoman': 'Selina Kyle deixou Gotham para trás e virou uma das maiores ladras do mundo. Quando alguém do passado aparece, ela parte atrás de um mistério que atravessa o planeta.',
 'Absolute Cassandra Cain: The Shadow\'s Hand': 'A origem de Cassandra Cain, a assassina mais perigosa do Universo Absoluto, criada à sombra da mãe, Lady Shiva.',
 'Absolute Green Lantern': 'A cidade de Evergreen fica presa dentro de uma estrutura alienígena verde, e um ser chamado Abin Sur começa a julgar os moradores. Jo Mullein, Hal Jordan e John Stewart precisam achar uma saída.',
 'Green Arrow (vol. 4)': 'Uma floresta misteriosa surge no meio de Star City, e o Arqueiro Verde vira o protetor desse lugar.',
 'The Flash (vol. 3)': 'Barry Allen volta à ativa como Flash e à rotina de perito criminal, enquanto um grupo do futuro aparece em Central City.',
 'The Flash (vol. 4)': 'O Flash dos Novos 52: Barry descobre novos jeitos de usar a velocidade e enfrenta os Vilões de sempre, reinventados.',
 'The Flash (vol. 6)': 'Wally West descobre que a Força de Aceleração esconde coisas muito mais estranhas do que ele imaginava.',
 'Green Lantern (vol. 3)': 'Os anos 90 do Lanterna Verde, com Hal Jordan e, depois, um novo portador do anel, Kyle Rayner.',
 'Green Lantern (vol. 5)': 'O Lanterna Verde dos Novos 52, com Hal Jordan, Sinestro e as ameaças às Tropas de todas as cores.',
 'Green Lantern: Blackstars': 'O universo mudou e os Lanternas Verdes viraram coisa do passado, substituídos pelas Estrelas Negras.',
 'Green Lantern: Earth One': 'Hal Jordan é um astronauta que trabalha minerando asteroides quando encontra um anel que vai mudar sua vida.',
 'Green Lantern 80th Anniversary 100-Page Super Spectacular': 'Antologia comemorativa com histórias dos Lanternas Verdes de várias épocas.',
 'Green Lantern Corps: Recharge': 'Kyle Rayner e Guy Gardner ajudam a reconstruir a Tropa dos Lanternas Verdes e treinar uma nova geração.',
 'Green Lantern Corps (vol. 4)': 'A Tropa dos Lanternas Verdes se reorganiza e enfrenta uma ameaça que pode espalhar o caos pela galáxia, com John Stewart, Hal, Guy, Kyle e Jessica Cruz.',
 'Green Lantern Corps (vol. 1)': 'Hal Jordan comanda um grupo de Lanternas Verdes que ficam na Terra.',
 'The Green Team: Teen Trillionaires': 'Um grupo de adolescentes trilionários usa sua fortuna para bancar aventuras e virar heróis.',
 'Constantine': 'John Constantine no Universo DC dos Novos 52, um mago trambiqueiro que defende o mundo mesmo que ninguém saiba.',
 'Constantine: The Hellblazer': 'John Constantine volta a Londres e a Nova York, perseguido pelos fantasmas das pessoas que deixou para trás.',
 'Suicide Squad (vol. 4)': 'Amanda Waller força vilões a cumprir missões suicidas para o governo, com uma bomba na cabeça de cada um.',
 'New Gods (2025)': 'O equilíbrio entre Nova Gênese e Apokolips se rompeu depois de grandes mudanças no universo, e Órion vê sua fé no Pai Celestial ser testada.',
 'Lobo (vol. 4)': 'Lobo pega a moto e parte numa jornada sangrenta pelo cosmos, até o fim do universo, decidido a gravar o próprio nome no Muro da Fonte.',
 'Zatanna (vol. 4)': 'Zatanna vira a primeira Prima Maga em milênios, responsável por guiar a magia no mundo todo, enquanto perigos esquecidos voltam à tona.',
 'Deathstroke: The Terminator': 'Slade Wilson descobre que um dos seus muitos inimigos colocou um preço na sua cabeça e está desmontando sua vida pedaço por pedaço.',
 'The Fury of Firestorm': 'O Nuclear chega à pacata Bedford, no Colorado, e seus experimentos começam a transformar a cidade e os moradores. O que aconteceu com ele?',
 'JLA: Secret Origins': 'As origens dos membros da Liga da Justiça contadas em páginas pintadas por Alex Ross.',
 'Secret Origins (1961)': 'Especial que reconta as origens de heróis clássicos da DC.',
 'Secret Origins (vol. 3)': 'Cada edição conta a origem de heróis da DC na fase dos Novos 52.',
 'Infinite Crisis (especiais)': 'Especiais que fecham as minisséries que prepararam a Crise Infinita.',
 'DCeased: Unkillables': 'No meio do apocalipse zumbi da DC, um grupo de vilões, como Exterminador e Cara-de-Barro, protege um orfanato.',
 'DCeased: Dead Planet': 'Anos depois do apocalipse zumbi, os heróis sobreviventes voltam à Terra para tentar salvar quem restou.',
 'DCeased: Hope at World\'s End': 'Histórias paralelas do apocalipse zumbi da DC, mostrando como outros heróis enfrentaram o fim do mundo.',
 'DCeased: War of the Undead Gods': 'A ameaça zumbi chega aos deuses do Universo DC.',
 'Black Adam: The Dark Age': 'Adão Negro, sem poderes, atravessa o mundo atrás dos restos de Ísis numa busca desesperada.',
 'The Shadow (1973)': 'O Sombra, o justiceiro das trevas dos anos 30, combate o crime em histórias de clima pulp.',
 'Peacemaker (1988)': 'Christopher Smith, o Pacificador, é um homem que ama tanto a paz que está disposto a matar por ela.',
 'Peacemaker: Disturbing the Peace': 'Uma sessão com um psiquiatra revela o passado e a mente perturbada do Pacificador.',
 'The Vigilante': 'Adrian Chase, promotor que perdeu a família para o crime, vira o Vigilante e faz justiça com as próprias mãos.',
 'Static Shock!: Rebirth of the Cool': 'Virgil Hawkins, o Super Choque, volta à ativa e enfrenta problemas na escola, na vida e nas ruas.',
 'Mortal Kombat: Blood & Thunder': 'Os guerreiros do torneio de Mortal Kombat correm atrás de um livro antigo cheio de segredos e poder.',
 'Titans (vol. 2)': 'Os Titãs originais, já adultos, voltam a se reunir para enfrentar uma ameaça ligada ao passado da equipe.',
 'WildC.A.T.s (2023)': 'Os WildC.A.T.s, agora no Universo DC, viram uma equipe de operações secretas a serviço de uma corporação poderosa.',
 'The Trenchcoat Brigade': 'John Constantine, o Vingador Fantasma, Senhor E e Doutor Oculto se unem para investigar uma ameaça mágica.',
 'Guarding the Globe': 'Os Guardiões do Globo, a equipe de heróis do mundo de Invencível, se reorganizam e enfrentam novas ameaças.',
 'Invincible Presents: Atom Eve': 'A origem de Samantha Eve Wilkins, a Átomo Eva, e como ela descobriu seus poderes.',
 'Invincible Presents: Atom Eve & Rex Splode': 'Átomo Eva e Rex Splode numa aventura que mostra o passado dos dois.',
 'Tech Jacket': 'Um adolescente ganha uma armadura alienígena e vira o protetor da Terra numa guerra que vem do espaço.',
 'Hellboy in Love': 'Em 1979, uma investigação aproxima Hellboy de uma arqueóloga, e o herói descobre um lado inesperado de si mesmo.',
 'Aliens vs. Predator: Three World War': 'Uma guerreira humana que já caçou com os Predadores volta a enfrentar os Aliens, numa guerra que envolve três mundos.',
 'Predator (1989)': 'Um detetive de Nova York, irmão de um soldado que já enfrentou o Predador, descobre que há um caçador alienígena solto na cidade.',
 'Predator: Life and Death': 'Fuzileiros coloniais em um planeta distante se veem caçados por Predadores.',
 'God of War (2010)': 'Kratos, a serviço dos deuses do Olimpo, cumpre missões brutais em busca de libertação dos seus pesadelos.',
 'TMNT: The Last Ronin – The Lost Years': 'Os anos que faltavam na história do Último Ronin, num futuro sombrio de Nova York.',
 'Teenage Mutant Ninja Turtles (IDW)': 'Uma nova versão da origem das Tartarugas Ninja, ligando os quatro irmãos e Splinter a vidas passadas no Japão feudal.',
 'TMNT (especiais IDW)': 'Especiais e edições paralelas das Tartarugas Ninja da IDW.',
 'Transformers (2019)': 'Em Cybertron, antes da guerra, a paz entre Autobots e Decepticons começa a ruir.',
 'Transformers: The War Within – The Dark Ages': 'Cybertron depois da primeira guerra: a paz é frágil e novos conflitos surgem.',
 'The Terminator (Dynamite)': 'Histórias fechadas no mundo do primeiro filme: em cada edição, o T-800 caça alguém em uma época diferente.',
 'Thundercats (Dynamite)': 'Os guerreiros felinos de Thundera fogem do planeta que está morrendo e vão parar no misterioso Terceiro Mundo.',
 'Power Rangers Prime': 'Numa Terra dominada pelos Eltarianos, os Rangers são tratados como inimigos. Os VR Troopers, enviados para caçá-los, começam a duvidar do regime que servem.',
 'Dark Souls': 'Um cavaleiro morto-vivo atravessa um mundo sombrio e decadente atrás de respostas.',
 'Grifter': 'Cole Cash, o Grifter, ex-agente, enfrenta conspirações e alienígenas infiltrados.',
 'Hit-Girl': 'Mindy McCready, a Hit-Girl, tenta levar uma vida normal na escola enquanto treina Kick-Ass.',
 'Kick-Ass 2': 'Kick-Ass entra para uma equipe de heróis amadores, enquanto um novo vilão quer vingança.',
 'Ghost Rider (vol. 10)': 'Johnny Blaze leva uma vida tranquila numa cidadezinha, até o Motoqueiro Fantasma voltar a chamar.',
 'Thanos: A God Up There Listening': 'Thane, o filho de Thanos, descobre sua herança e o peso de ser filho do Titã Louco.',
 'Nightwing (1995)': 'Dick Grayson pensa em pendurar o uniforme, mas uma pista sobre a morte dos pais o leva a um pequeno país da Europa.',
 "Nightwing: Alfred's Return": 'Alfred deixou a Batcaverna e voltou para a Inglaterra, e Dick Grayson vai até lá atrás dele.',
 'Vengeance of the Moon Knight': 'Marc Spector volta a Nova York decidido a ser um herói sem matar, em plena era do Reinado Sombrio.',
 'Silver Surfer: Rebirth': 'Uma aventura do Surfista Prateado na sua fase clássica, de volta ao tempo em que enfrentava Thanos.',
 'Ultimate Universe (one-shots)': 'Especiais que apresentam o novo Universo Ultimate e seus heróis.',
 'Batman: Secret Files': 'Arquivos secretos do Batman sobre aliados e vilões, em histórias curtas.',
 'Batman: Gotham War – Red Hood': 'Jason Todd fica entre o Batman e a Mulher-Gato na guerra pelo crime de Gotham.',
 'Daredevil: Gang War': 'Elektra, como Demolidor, protege Hell\'s Kitchen durante a guerra de gangues que toma Nova York.',
 'The Sentry (vol. 2)': 'Robert Reynolds tenta entender quem é de verdade enquanto enfrenta o Vácuo, seu lado mais sombrio.',
}

for _f in FICHAS:
    if not _f.get('s') and _f.get('o') in SINO: _f['s'] = SINO[_f['o']]


def norm(t):
    t = unicodedata.normalize('NFD', str(t).lower())
    t = ''.join(ch for ch in t if not unicodedata.combining(ch))
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def main():
    out, idx = [], {}
    for f in FICHAS:
        keys = f.pop('k')
        i = len(out)
        out.append({k: v for k, v in f.items() if v not in (None, '')})
        for k in keys:
            nk = norm(k)
            if nk in idx and idx[nk] != i:
                raise SystemExit(f'chave repetida: {k}')
            idx[nk] = i
    data = {'v': 1, 'gerado': '2026-12-11', 'f': out, 'k': idx}
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, 'fichas.json'), 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(out)} fichas, {len(idx)} chaves')


if __name__ == '__main__':
    main()
