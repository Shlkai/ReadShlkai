# Fonte das sagas do Shikai: gera ../sagas.json (python3 tools/sagas_src.py)
# Cada passo: (tipo, título, nota, casamento)
#   tipo: pre (prelúdio), main (principal), tie (tie-in), par (paralela), pos (depois)
#   casamento: None = não está no acervo; dict ou lista de dicts:
#     p  = pasta (fim do caminho no Drive, a partir de HQs/)
#     de/ate = faixa de números de edição;  n = trecho/regex do nome do arquivo
#     sub = True: vale também para as subpastas;  desc = True: ler do maior para o menor
#   alt=True no passo: usa só o primeiro casamento que tiver edições (mesma coisa em duas pastas)
import json, os, re

L = []  # linhas
S = []  # sagas


def linha(id, nome, pub, cor, desc):
    L.append(dict(id=id, nome=nome, pub=pub, cor=cor, desc=desc))


def saga(id, linha, nome, orig, ano, resumo, passos, junto=(), antes=(), depois=(), cor=None, fim=None):
    st = []
    for x in passos:
        tipo, t, nota, m = x[:4]
        o = dict(tipo=tipo, t=t)
        if nota: o['nota'] = nota
        if m is not None: o['m'] = m if isinstance(m, list) else [m]
        if len(x) > 4 and x[4]: o['alt'] = True
        st.append(o)
    d = dict(id=id, linha=linha, nome=nome, orig=orig, ano=ano, resumo=resumo, passos=st)
    if fim: d['fim'] = fim
    if junto: d['junto'] = list(junto)
    if antes: d['antes'] = list(antes)
    if depois: d['depois'] = list(depois)
    if cor: d['cor'] = cor
    S.append(d)


DC, MV = 'DC Comics/', 'Marvel/'
B16 = DC + 'Batman/Séries Mensais Completas (1940 - 2026)/Batman (2016-2025)'
BN52 = DC + 'Batman/Séries Mensais Completas (1940 - 2026)/Os Novos 52 - Batman'
SUP23 = DC + 'Superman/Séries Mensais Completas (1938 - 2026)/Superman (2023-Atual)'
N52 = DC + 'Os Novos 52/'
MT = DC + 'Crises/Noites de Trevas: Metal (2017)'
MTD = DC + 'Crises/Dias de Trevas (2017)'
MTC = DC + 'Crises/Noites de Trevas: Os Cavaleiros das Trevas (2017)'
MTI = DC + 'Crises/Noites de Trevas: Metal - Tie-ins'
DMT = DC + 'Crises/Noites de Trevas: Death Metal (2020)'
DME = DC + 'Crises/Noites de Trevas: Death Metal - Especiais'
LJ18 = DC + 'Liga da Justiça/Liga da Justiça (2018)'


def r(p, de=None, ate=None, **k):
    d = dict(p=p)
    if de is not None: d['de'] = de
    if ate is not None: d['ate'] = ate
    d.update(k)
    return d


# ───────────────────────── linhas ─────────────────────────
linha('dc-crises', 'DC · As grandes crises', 'DC', '#2F6FE0', 'Os eventos que reiniciam e redesenham o Universo DC, da Crise de 1985 ao DC K.O.')
linha('dc-batman', 'Batman e Gotham', 'DC', '#8A8F98', 'As fases do Morcego em ordem, com os crossovers da família Batman.')
linha('dc-lanterna', 'Lanterna Verde', 'DC', '#2BB673', 'Hal Jordan e a Tropa, do Amanhecer Esmeralda à Noite Mais Densa.')
linha('dc-hoje', 'DC hoje: Tudo ou Nada e Absoluto', 'DC', '#E0A82F', 'A DC de 2023 em diante: Amanhecer DC, Universo Absoluto e o torneio DC K.O.')
linha('dc-outros', 'DC · Outros mundos', 'DC', '#7A5CD6', 'Histórias fora da cronologia principal: DCeased, Injustiça e os Elseworlds.')
linha('mv-xmen', 'X-Men', 'Marvel', '#E8B21A', 'Dos Fabulosos X-Men de 1963 à era Krakoa e às Sombras do Amanhã.')
linha('mv-eventos', 'Marvel · Grandes eventos', 'Marvel', '#D63A3A', 'Invasões, guerras e crises que mexem com o Universo Marvel inteiro.')
linha('mv-aranha', 'Homem-Aranha e simbiontes', 'Marvel', '#E23A4E', 'Peter, Miles, Venom e Carnificina, nas ordens certas.')
linha('mv-ultimate', 'Universo Ultimate', 'Marvel', '#3A8DDE', 'O Ultimate de 2000 (onde nasceu o Miles) e o novo Ultimate de 2023.')
linha('mv-herois', 'Heróis de rua e cósmicos', 'Marvel', '#B0477A', 'Demolidor, Cavaleiro da Lua, Guardiões da Galáxia, Hulk e Thor.')
linha('mv-personagens', 'Marvel · Personagens', 'Marvel', '#C2563A', 'Loki, Surfista Prateado, Magneto, Visão, Jovens Vingadores, Drácula e Motoqueiro Fantasma: as fases de cada um.')
linha('dc-equipes', 'DC · Titãs e Asa Noturna', 'DC', '#E06A2F', 'Dick Grayson e os Titãs, das séries dos anos 90 aos Jovens Titãs de 2026.')
linha('vertigo', 'Vertigo', 'Vertigo', '#6B7D3A', 'Sandman e Hellblazer: as séries da Vertigo em ordem, com as fases de cada roteirista.')
linha('dc-classicos', 'DC · Clássicos e personagens', 'DC', '#5A7BB5', 'Liga da Justiça clássica, Quarto Mundo, Milestone, Arlequina, Arqueiro Verde e os heróis da Charlton.')
linha('outros', 'Outras editoras', 'Outras', '#4FB3A9', 'Invencível, Kick-Ass, Tartarugas Ninja, Transformers, Alien e Predador.')

# ───────────────────────── DC · crises ─────────────────────────
saga('linha-dc', 'dc-crises', 'Linha do tempo do Universo DC', 'DC Universe timeline', 1985,
     'Um mapa das grandes sagas da DC na ordem em que aconteceram. Use para saber o que vem antes e depois de cada fase.',
     [('main', 'Crise nas Infinitas Terras', '1985-86 · o grande reinício', r(DC + 'Crise nas Infinitas Terras (1985)')),
      ('main', 'Lendas', '1986-87', None),
      ('main', 'Invasão!', '1988-89', r(DC + 'Saga Invasão (1990-1991)')),
      ('main', 'Batman: A Queda do Morcego', '1993-94', r(DC + 'Batman/A Queda do Morcego (1993)')),
      ('main', 'Zero Hora: Crise no Tempo', '1994', r(DC + 'Crises/Crise no Tempo - Zero Hora (1994)', desc=True)),
      ('main', 'A Noite Final', '1996', r(DC + 'A Noite Final')),
      ('main', 'Crise de Identidade', '2004', None),
      ('main', 'Crise Infinita', '2005-06', r(DC + 'Crises/Crise Infinita (2005)')),
      ('main', '52', '2006-07', None),
      ('main', 'Crise Final', '2008', None),
      ('main', 'A Noite Mais Densa', '2009-10', r(DC + 'Lanterna Verde/A Noite Mais Densa (2009)', 1, 8)),
      ('main', 'Ponto de Ignição (Flashpoint)', '2011', r(DC + 'Flash/Flashpoint')),
      ('main', 'Os Novos 52', '2011-16', r(BN52, 1, 11)),
      ('main', 'Convergência', '2015', None),
      ('main', 'DC Renascimento', '2016', r(DC + 'DC Renascimento')),
      ('main', 'Heróis em Crise', '2018-19', r(DC + 'Crises/Heróis em Crise (2018)')),
      ('main', 'Noites de Trevas: Metal', '2017-18', r(MT)),
      ('main', 'Death Metal', '2020-21', r(DMT)),
      ('main', 'Fronteira Infinita', '2021', r(DC + 'Supergirl/Supergirl: Mulher do Amanhã')),
      ('main', 'Amanhecer DC', '2023', r(SUP23, 1, 12)),
      ('main', 'Poder Absoluto', '2024', None),
      ('main', 'DC Tudo ou Nada', '2024', r(DC + 'DC Tudo ou Nada (Especial)', n='especial')),
      ('main', 'DC K.O.', '2025-26', r(DC + 'DC K.O. (2025)'))],
     depois=['dc-ko'])

saga('crise-infinitas', 'dc-crises', 'Crise nas Infinitas Terras', 'Crisis on Infinite Earths', 1985,
     'O Monitor e o Antimonitor travam a guerra que destrói o Multiverso. Morrem a Supergirl e o Flash (Barry Allen), e sobra uma Terra só. Tudo o que vem depois na DC parte daqui.',
     [('main', 'Crise nas Infinitas Terras', '#1-12 · Marv Wolfman e George Pérez', r(DC + 'Crise nas Infinitas Terras (1985)')),
      ('pos', 'Origens Secretas (1986)', 'as origens refeitas depois da Crise', r(DC + 'Origens Secretas/Origens Secretas (1986)')),
      ('pos', 'Superman: O Homem de Aço', '1986 · John Byrne recomeça o Superman', None),
      ('pos', 'Batman: Ano Um', '1987 · Frank Miller', r(DC + 'Batman/Batman: Ano Um (1987)')),
      ('pos', 'Lendas', '1986-87 · nasce a Liga pós-Crise', None)],
     depois=['invasao', 'zero-hora'])

saga('invasao', 'dc-crises', 'Invasão!', 'Invasion!', 1988,
     'Uma aliança de impérios alienígenas liderada pelos Dominadores invade a Terra. O acervo tem a saga completa em 37 partes, já numeradas na ordem de leitura.',
     [('pre', 'Lendas', '1986-87', None),
      ('main', 'Saga Invasão (37 partes)', 'leia na ordem dos números: Invasão #1, as revistas ligadas e o #3', r(DC + 'Saga Invasão (1990-1991)')),
      ('pos', 'Legião 89', 'última parte do pacote', r(DC + 'Saga Invasão (1990-1991)', n='legi'))],
     antes=['crise-infinitas'])

saga('zero-hora', 'dc-crises', 'Era Hal Jordan: do Crepúsculo Esmeralda à Noite Final', 'Emerald Twilight · Zero Hour · Final Night', 1994,
     'Hal Jordan enlouquece com a destruição de Coast City, vira o Parallax e tenta refazer o tempo em Zero Hora. Na Noite Final ele se redime salvando o Sol.',
     [('pre', 'Lanterna Verde: Crepúsculo Esmeralda', 'Lanterna Verde #48-50 (1994) · Hal vira Parallax', r(DC + 'Lanterna Verde/Lanterna Verde: Crepúsculo Esmeralda (1994)')),
      ('main', 'Zero Hora: Crise no Tempo', '#4 a #0 · a numeração é regressiva: comece no #4 e termine no #0', r(DC + 'Crises/Crise no Tempo - Zero Hora (1994)', desc=True)),
      ('main', 'A Noite Final', '#1-4 + prólogo (1996) · o Devorador de Sóis apaga o Sol', r(DC + 'A Noite Final', n='^(?!.*Lanterna).*')),
      ('pos', 'Lanterna Verde #81', 'o funeral de Hal Jordan (1996)', r(DC + 'A Noite Final', n='Lanterna'))],
     antes=['lv-90'], depois=['lv-johns'])

saga('crise-infinita', 'dc-crises', 'Crise Infinita', 'Infinite Crisis', 2005,
     'Os sobreviventes da primeira Crise voltam para "consertar" a Terra. Projeto OMAC e Vilões Unidos são as minisséries que preparam o terreno.',
     [('pre', 'Crise de Identidade', '2004 · Brad Meltzer', None),
      ('pre', 'Contagem Regressiva para Crise Infinita', '2005', None),
      ('tie', 'Especiais: Projeto OMAC e Vilões Unidos', 'leia antes do #1', r(DC + 'Crises/Crise Infinita - Especiais')),
      ('main', 'Crise Infinita', '#1-7 · Geoff Johns', r(DC + 'Crises/Crise Infinita (2005)')),
      ('pos', '52', '2006-07 · o ano sem Superman, Batman e Mulher-Maravilha', None),
      ('pos', 'Adão Negro: A Era Negra', '2007-08 · depois de 52', r(DC + 'Adão Negro - A Era Negra (2007-2008)'))],
     junto=['lv-johns'], depois=['flashpoint'])

saga('flashpoint', 'dc-crises', 'Ponto de Ignição (Flashpoint)', 'Flashpoint', 2011,
     'Barry Allen acorda num mundo onde Atlantes e Amazonas estão em guerra e o Batman é Thomas Wayne. O fim dessa história cria Os Novos 52.',
     [('pre', 'The Flash (2010)', '#1-12 · Geoff Johns, o caminho até o Flashpoint', r(DC + 'Flash/The Flash (2010)')),
      ('main', 'Flashpoint', '#1-5', r(DC + 'Flash/Flashpoint')),
      ('pos', 'Os Novos 52', 'a DC recomeça do #1 em setembro de 2011', r(BN52, 0, 11))],
     depois=['batman-snyder', 'novos52'])

saga('novos52', 'dc-crises', 'Os Novos 52', 'The New 52', 2011,
     'Depois do Flashpoint a DC relançou 52 revistas no #1 ao mesmo tempo. Estas são as do acervo, para ler lado a lado.',
     [('main', 'Batman', '#1-52 · Scott Snyder e Greg Capullo', r(BN52)),
      ('par', 'Batman: O Cavaleiro das Trevas', 'série paralela do Morcego', r(N52 + 'Batman: O Cavaleiro das Trevas')),
      ('par', 'Asa Noturna', '#0-30', r(N52 + 'Asa Noturna')),
      ('par', 'Capuz Vermelho e os Foras da Lei', '#0-40', r(N52 + 'Capuz Vermelho e os Fora da Lei')),
      ('par', 'Superman', '#0-52', r(N52 + 'Superman')),
      ('par', 'Action Comics', 'Grant Morrison abre com o Superman jovem', r(N52 + 'Action Comics')),
      ('par', 'Lanterna Verde', '#1-20 fecha a fase de Geoff Johns', r(N52 + 'Lanterna Verde')),
      ('par', 'Lanterna Verde: Os Novos Guardiões', '', r(N52 + 'Lanterna Verde: Os Novos Guardiões')),
      ('par', 'Flash', 'Francis Manapul e Brian Buccellato', r(N52 + 'Flash')),
      ('par', 'Aquaman', 'Geoff Johns e Ivan Reis', r(N52 + 'Aquaman')),
      ('par', 'Esquadrão Suicida', '', r(N52 + 'Esquadrão Suicida')),
      ('par', 'Constantine', '', r(N52 + 'Constantine')),
      ('par', 'Arlequina', 'Amanda Conner e Jimmy Palmiotti', r(N52 + 'Arlequina')),
      ('pos', 'Fim dos Futuros', 'os especiais de 2014 que olham 5 anos à frente', r(N52, n='fim dos futuros', sub=True)),
      ('pos', 'Constantine: O Hellblazer', '2015 · fase DC You', r(N52 + 'Constantine O Hellblazer')),
      ('par', 'A Equipe Verde', '2013 · #1-8, os bilionários de Art Baltazar', r(N52 + 'A Equipe Verde')),
      ('pos', 'Capuz Vermelho & Arsenal', '2015 · #1-13, fase DC You', r(DC + 'Capuz Vermelho/Capuz Vermelho & Arsenal (2015)'))],
     antes=['flashpoint'], depois=['renascimento'], junto=['batman-snyder'])

saga('renascimento', 'dc-crises', 'DC Renascimento', 'DC Rebirth', 2016,
     'Wally West volta do esquecimento e avisa que alguém roubou anos da DC. O mistério leva ao bóton do Comediante e ao Relógio do Juízo Final.',
     [('pre', 'Watchmen', 'Alan Moore e Dave Gibbons · base do mistério do Renascimento', r('Vertigo/Watchmen')),
      ('main', 'Universo DC Renascimento #1', 'Geoff Johns · leia primeiro', r(DC + 'DC Renascimento')),
      ('par', 'Batman (2016)', 'Tom King', r(B16, 1, 85)),
      ('par', 'Detective Comics (2016)', '#934 em diante · James Tynion IV', r(DC + 'Batman/Detective Comics (2016)', 934, 981)),
      ('par', 'Asa Noturna (2016)', '', r(DC + 'Asa Noturna/Asa Noturna (2016 - Atualmente)')),
      ('par', 'Capuz Vermelho e os Foras da Lei (2016)', '', r(DC + 'Capuz Vermelho/Capuz Vermelho e os Foras da Lei (2016)')),
      ('par', 'Arlequina (2016)', '', r(DC + 'Arlequina/Arlequina Vol.3 (2016-2020)')),
      ('par', 'Superman (2018)', 'Brian Michael Bendis', r(DC + 'Superman/Séries Mensais Completas (1938 - 2026)/Superman (2018-2023)')),
      ('pos', 'Heróis em Crise', '2018-19 · Tom King', r(DC + 'Crises/Heróis em Crise (2018)')),
      ('pos', 'Relógio do Juízo Final', '2017-19 · o fim do mistério', None)],
     antes=['novos52'], junto=['batman-king', 'monstros'], depois=['metal'])

saga('metal', 'dc-crises', 'Multiverso Sombrio: Metal ao Fronteira Infinita', 'Dark Nights: Metal · Death Metal · Infinite Frontier', 2017,
     'Batman descobre o Multiverso das Trevas e solta o Batman que Ri. Os "Batmen" infectados continuam em Batman/Superman, até o Death Metal refazer tudo na Fronteira Infinita.',
     [('pre', 'Dias de Trevas: A Forja e A Fundição', '2017 · os prelúdios', r(MTD, 1, 2)),
      ('main', 'Noites de Trevas: Metal #1-6', 'a minissérie completa · Scott Snyder e Greg Capullo', r(MT, 1, 6)),
      ('tie', 'Resistência de Gotham', 'leia entre o Metal #1 e o #2 · Novos Titãs #12, Asa Noturna #29, Esquadrão Suicida #26 e Arqueiro Verde #32', [r(MTI, 1, 1), r(DC + 'Asa Noturna/Asa Noturna (2016 - Atualmente)', 29, 29), r(MTI, 2, 3)]),
      ('tie', 'Os Cavaleiros das Trevas', 'leia entre o Metal #2 e o #3 · os 6 Batmen malignos e o especial O Batman Que Ri', r(MTC, 1, 7)),
      ('tie', 'Batman Perdido e Gavião Negro Encontrado', 'leia entre o Metal #3 e o #4', r(MTI, 4, 5)),
      ('tie', 'Morcegos Fora do Inferno', 'leia entre o Metal #4 e o #5 · The Flash #33, Hal Jordan e a Tropa #32 e Liga da Justiça #32-33', [r(DC + 'Flash/Flash (2016)', 33, 33), r(DC + 'Lanterna Verde/Hal Jordan e a Tropa dos Lanternas Verdes (2016)', 32, 32), r(MTI, 6, 7)]),
      ('tie', 'A Ascensão dos Cavaleiros das Trevas: Caçada Selvagem', 'leia entre o Metal #5 e o #6', r(MTI, 8, 8)),
      ('main', 'O Batman Que Ri', '2018-19 · minissérie de Scott Snyder e Jock, #1-7', r(DC + 'Batman/O Batman Que Ri (2018)', 1, 7)),
      ('par', 'Contos do Multiverso Sombrio', '2019 · e se as grandes sagas tivessem dado errado? A Queda do Morcego, A Morte do Superman, O Contrato de Judas, A Noite Mais Densa e Crise Infinita', r(DC + 'Contos do Multiverso Sombrio (2019)', 1, 5)),
      ('tie', 'Batman/Superman (2019)', '#1-6 · Quem são os Batmen infectados?', r(DC + 'Batman-Superman V2 (2019-2020)', 1, 6)),
      ('par', 'Batman/Superman (2019)', '#7-9', r(DC + 'Batman-Superman V2 (2019-2020)', 7, 9)),
      ('main', 'Noites de Trevas: Death Metal #1-7', 'a minissérie completa · Scott Snyder e Greg Capullo', r(DMT, 1, 7)),
      ('tie', 'Doom Metal: Liga da Justiça #53-57', 'leia uma edição depois de cada número do Death Metal, do #1 ao #5', r(LJ18, 53, 57)),
      ('tie', 'Especiais do Death Metal', 'Lendas dos Cavaleiros das Trevas (depois do #1) · Crise da Trindade (depois do #2) · Speed Metal, O Fim do Multiverso e A Ascensão do Novo Deus (depois do #3) · Rei Robin, O Guia e A Hora Infinita Exxxtrema (depois do #4) · O Multiverso Que Ri e A Origem Secreta (depois do #5) · Os Últimos 52 (depois do #6)', r(DME, 1, 11)),
      ('pos', 'As Últimas Histórias do Universo DC', 'epílogo, depois do Death Metal #7', r(DME, 12, 12)),
      ('pos', 'Fronteira Infinita #0 e a minissérie Fronteira Infinita', '2021 · fora do acervo', None),
      ('pos', 'Supergirl: Mulher do Amanhã', '2021-22 · Tom King, na Fronteira Infinita', r(DC + 'Supergirl/Supergirl: Mulher do Amanhã'))],
     antes=['renascimento'], depois=['amanhecer'])

# ───────────────────────── Batman ─────────────────────────
saga('queda', 'dc-batman', 'A Queda do Morcego', 'Knightfall', 1993,
     'Bane solta todos os presos do Arkham, cansa o Batman até o limite e quebra as costas dele. Azrael veste o manto em seguida.',
     [('pre', 'Batman: A Vingança de Bane', '1993', None),
      ('main', 'A Queda do Morcego', 'Batman #491-497 e Detective Comics #659-663 · intercalados como no acervo', r(DC + 'Batman/A Queda do Morcego (1993)')),
      ('pos', 'A Cruzada (Knightquest)', 'Azrael como Batman', None),
      ('pos', 'A Volta do Cavaleiro (KnightsEnd)', 'Bruce retoma o manto', None)])

saga('batman-morrison', 'dc-batman', 'Batman de Grant Morrison', 'Batman & Robin · The Return of Bruce Wayne', 2009,
     'Com Bruce perdido no tempo depois da Crise Final, Dick Grayson vira Batman e Damian vira Robin. O Retorno de Bruce Wayne acontece AO MESMO TEMPO que Batman & Robin #10-16.',
     [('pre', 'Batman: O Filho do Demônio', '1987 · a história que deu origem ao Damian', r(DC + 'Batman/Batman: O Filho do Demônio (1987)')),
      ('pre', 'Batman e Filho', '2006 · Damian aparece pela primeira vez', r(DC + 'Batman/Batman e Filho (2006)')),
      ('pre', 'Batman R.I.P.', '2008 · a Luva Negra derruba o Bruce', r(DC + 'Batman/Batman R.I.P. (2008)')),
      ('pre', 'Crise Final', '2008 · Bruce "morre" e vai parar no passado', None),
      ('main', 'Batman & Robin', '#1-9 · Dick e Damian', r(DC + 'Batman/Batman & Robin (2009)', 1, 9)),
      ('main', 'Batman & Robin', '#10-16 · leia junto com O Retorno de Bruce Wayne', r(DC + 'Batman/Batman & Robin (2009)', 10, 16)),
      ('par', 'Batman: O Retorno de Bruce Wayne', '#1-6 · Bruce atravessa as eras de volta', r(DC + 'Batman - O Retorno de Bruce Wayne (2010)')),
      ('pos', 'Batman & Robin', '#17-26 · Peter Tomasi', r(DC + 'Batman/Batman & Robin (2009)', 17, 26)),
      ('pos', 'Batman Incorporated', '2010-13', None)],
     depois=['batman-snyder'])

saga('batman-snyder', 'dc-batman', 'Batman de Scott Snyder (Os Novos 52)', 'The New 52 Batman', 2011,
     'A Corte das Corujas, o Coringa da Morte da Família, o Ano Zero e o Fim de Jogo. Os crossovers da família Batman estão marcados no ponto certo.',
     [('main', 'Corte das Corujas', 'Batman #1-7', r(BN52, 1, 7)),
      ('main', 'Noite das Corujas', 'Batman #8-11', r(BN52, 8, 11)),
      ('tie', 'Noite das Corujas: Asa Noturna', 'Asa Noturna #8-9', r(N52 + 'Asa Noturna', 8, 9)),
      ('tie', 'Noite das Corujas: Batman: O Cavaleiro das Trevas', '#9', r(N52 + 'Batman: O Cavaleiro das Trevas', 9, 9)),
      ('tie', 'Noite das Corujas: Capuz Vermelho', 'Capuz Vermelho e os Foras da Lei #9', r(N52 + 'Capuz Vermelho e os Fora da Lei', 9, 9)),
      ('main', 'Batman #0 e #12', 'origem rápida e uma história solta', r(BN52, n='#0?(0|12)\\b')),
      ('main', 'A Morte da Família', 'Batman #13-17 · o Coringa volta', r(BN52, 13, 17)),
      ('tie', 'Morte da Família: Asa Noturna', '#15-16', r(N52 + 'Asa Noturna', 15, 16)),
      ('tie', 'Morte da Família: Capuz Vermelho', '#15-17', r(N52 + 'Capuz Vermelho e os Fora da Lei', 15, 17)),
      ('tie', 'Morte da Família: Esquadrão Suicida', '#14-15', r(N52 + 'Esquadrão Suicida', 14, 15)),
      ('main', 'Réquiem', 'Batman #18-20', r(BN52, 18, 20)),
      ('main', 'Ano Zero', 'Batman #21-33 (o mês dos vilões #23.x no meio)', r(BN52, 21, 33)),
      ('main', 'Fim de Jogo', 'Batman #34-40 · o último duelo com o Coringa', r(BN52, 34, 40)),
      ('par', 'Batman Eterno', 'semanal #1-52, acontece junto com Fim de Jogo', r(N52 + 'Batman Eterno')),
      ('main', 'Superpesado', 'Batman #41-52 · Gordon de armadura', r(BN52, 41, 52)),
      ('pos', 'DC Renascimento', 'Tom King assume', r(B16, 1, 6))],
     antes=['flashpoint'], junto=['novos52'], depois=['batman-king'])

saga('monstros', 'dc-batman', 'A Noite dos Homens-Monstro', 'Night of the Monster Men', 2016,
     'Primeiro crossover da família Batman no Renascimento: Hugo Strange solta monstros gigantes em Gotham durante uma tempestade.',
     [('main', 'Parte 1-2', 'Batman #7 · Asa Noturna #5', [r(B16, 7, 7), r(DC + 'Asa Noturna/Asa Noturna (2016 - Atualmente)', 5, 5)]),
      ('main', 'Parte 3-4', 'Detective Comics #941 · Batman #8', [r(DC + 'Batman/Detective Comics (2016)', 941, 941), r(B16, 8, 8)]),
      ('main', 'Parte 5-6', 'Asa Noturna #6 · Detective Comics #942', [r(DC + 'Asa Noturna/Asa Noturna (2016 - Atualmente)', 6, 6), r(DC + 'Batman/Detective Comics (2016)', 942, 942)])],
     junto=['batman-king'])

saga('batman-king', 'dc-batman', 'Batman do Renascimento ao Silêncio 2', 'Batman (2016-2025)', 2016,
     'A revista mensal do Batman de 2016 a 2025: Tom King (até o #85), James Tynion IV (Guerra do Coringa, Estado de Medo) e Chip Zdarsky, até o Silêncio 2 de Jeph Loeb e Jim Lee.',
     [('main', 'Eu Sou Gotham · Eu Sou Suicida · Eu Sou Bane', 'Batman #1-24 · Tom King', r(B16, 1, 24)),
      ('par', 'A Noite dos Homens-Monstro', 'crossover no #7-8', r(B16, 7, 8)),
      ('main', 'A Guerra de Piadas e Charadas', 'Batman #25-32', r(B16, 25, 32)),
      ('main', 'Rumo ao casamento', 'Batman #33-50', r(B16, 33, 50)),
      ('main', 'Depois do altar', 'Batman #51-74 · Frio, Frio, Frio · Pesadelos · A Queda e os Caídos', r(B16, 51, 74)),
      ('main', 'A Cidade de Bane', 'Batman #75-85 · fim da fase de Tom King', r(B16, 75, 85)),
      ('pos', 'Heróis em Crise', 'Tom King, ao mesmo tempo que o #60-70', r(DC + 'Crises/Heróis em Crise (2018)')),
      ('main', 'Seus Planos Sombrios', 'Batman #86-94 · James Tynion IV', r(B16, 86, 94)),
      ('main', 'Guerra do Coringa', 'Batman #95-100 + especial Zona de Guerra', [r(B16, 95, 100), r(B16, n='zn grr|zona de guerra')]),
      ('main', 'Histórias de Fantasma e Estado de Medo', 'Batman #101-117 + Estado de Medo Ômega', [r(B16, 101, 117), r(B16, n='estd md|estado de medo')]),
      ('main', 'Abismo', 'Batman #118-124', r(B16, 118, 124)),
      ('main', 'Chip Zdarsky', 'Batman #125-136 · Falha Segura e o Coringa Ano Um', r(B16, 125, 136)),
      ('main', 'Guerra de Gotham', 'Batman #137-138', r(B16, 137, 138)),
      ('tie', 'Guerra de Gotham: Capuz Vermelho', '#1-2', r(DC + 'Capuz Vermelho/Guerra de Gotham - Capuz Vermelho')),
      ('main', 'Zdarsky até o fim', 'Batman #139-157', r(B16, 139, 157)),
      ('main', 'Silêncio 2', 'Batman #158-162 · Jeph Loeb e Jim Lee', r(DC + 'Batman/Batman - Silencio 2 (2025)')),
      ('par', 'Detective Comics (2016)', '#934-1100 · a outra mensal da família Batman', r(DC + 'Batman/Detective Comics (2016)')),
      ('pos', 'Batman (2025)', 'novo #1 de Matt Fraction no DC Tudo ou Nada', r(DC + 'Batman/Séries Mensais Completas (1940 - 2026)/Batman (2025-Atual)')),
      ('par', 'Anuais do Batman (2016)', '#1-5 e Anuais 2021-2022', r(B16, n='anual'))],
     antes=['batman-snyder'], junto=['renascimento', 'monstros'], depois=['tudo-ou-nada'])

saga('batman-classicos', 'dc-batman', 'Batman: histórias essenciais em ordem cronológica', 'Batman essentials, chronological', 1940,
     'As histórias fechadas do Batman na ordem em que acontecem na vida do Bruce, segundo os guias de leitura (Comic Book Herald, DC.com). O Cavaleiro das Trevas fica no fim porque se passa no futuro.',
     [('pre', 'Batman (1940)', '#1-4 · a Era de Ouro, a estreia do Coringa e da Mulher-Gato', r(DC + 'Batman/Séries Mensais Completas (1940 - 2026)/Batman (1940-2011)', 1, 4)),
      ('main', 'Batman: Ano Um', '1987 · Batman #404-407, Frank Miller', r(DC + 'Batman/Batman: Ano Um (1987)')),
      ('main', 'O Longo Dia das Bruxas', '1996-97 · Loeb e Sale', r(DC + 'Batman/Batman: O Longo Dia das Bruxas (1996)')),
      ('main', 'Vitória Sombria', '1999-2000 · Loeb e Sale, continuação do Longo Dia das Bruxas', r(DC + 'Batman/Batman: Vitória Sombria (1999)')),
      ('main', 'Lendas do Cavaleiro das Trevas: Estufa', '1993', r(DC + 'Batman - Lendas do Cavaleiro das Trevas - Estufa (1993)')),
      ('main', 'A Piada Mortal', '1988 · Alan Moore e Brian Bolland', r(DC + 'Batman (coleção)', n='piada mortal')),
      ('main', 'Batman: Morte em Família', '1988 · o Coringa mata Jason Todd', r(DC + 'Batman/Batman: Morte em Família (1988)')),
      ('main', 'Batman: O Filho do Demônio', '1987 · origem do Damian', r(DC + 'Batman/Batman: O Filho do Demônio (1987)')),
      ('main', 'Batman: Silêncio', '2002-03 · Jeph Loeb e Jim Lee', r(DC + 'Batman/Batman: Silêncio (2002)')),
      ('main', 'Lendas do Cavaleiro das Trevas: Mais Sombrio que a Morte', '2006', r(DC + 'Batman - Lendas do Cavaleiro das Trevas - Mais Sombrio Que a Morte (2006)')),
      ('main', 'Batman: Três Coringas', '2020 · Geoff Johns', r(DC + 'Batman/Batman – Três Coringas (2020)')),
      ('pos', 'Batman: O Cavaleiro das Trevas', '1986 · Frank Miller, o futuro do Bruce', [r(DC + 'Batman/Batman: O Cavaleiro das Trevas (1986)'), r(DC + 'Batman (coleção)', n='cavaleiro das trevas')], True),
      ('pos', 'Grandes Astros Batman', '2016 · Scott Snyder (na coleção)', r(DC + 'Batman (coleção)', n='grandes astros')),
      ('pos', 'Batman: O Último Cavaleiro da Terra', '2019 · Snyder e Capullo, o fim do mundo', r(DC + 'Batman/Batman - O Último Cavaleiro da Terra (2019)')),
      ('par', 'Batman do Futuro', 'Dan Jurgens (na coleção)', r(DC + 'Batman (coleção)', n='do futuro')),
      ('par', 'Batman do Futuro/Superchoque', '2025-26 · #1-6', r(DC + 'Batman/Batman do Futuro - Batman-Superchoque (2026)'))])

# ───────────────────────── Lanterna Verde ─────────────────────────
saga('lv-90', 'dc-lanterna', 'Hal Jordan nos anos 90', 'Emerald Dawn · Green Lantern vol. 3', 1989,
     'A origem de Hal recontada e a fase mensal que termina com a destruição de Coast City.',
     [('main', 'Amanhecer Esmeralda I', '1989-90 · #1-6, a origem', r(DC + 'Lanterna Verde/Lanterna Verde: Amanhecer Esmeralda I (1989)')),
      ('main', 'Amanhecer Esmeralda II', '1991 · #1-6, Hal conhece Sinestro', r(DC + 'Lanterna Verde/Lanterna Verde: Amanhecer Esmeralda II (1991)')),
      ('main', 'Lanterna Verde (1990)', '#1-5 · Gerard Jones', r(DC + 'Lanterna Verde/Lanterna Verde (1990)')),
      ('par', 'Lanterna Verde: Mosaico', '1992 · John Stewart', r(DC + 'Lanterna Verde/Lanterna Verde: Mosaico (1992)')),
      ('pos', 'Crepúsculo Esmeralda', 'Lanterna Verde #48-50 (1994)', r(DC + 'Lanterna Verde/Lanterna Verde: Crepúsculo Esmeralda (1994)')),
      ('pre', 'Lanterna Verde/Arqueiro Verde', '1970-72 · Denny O\'Neil e Neal Adams, os grandes clássicos', r(DC + 'Lanterna Verde/Lanterna Verde/Arqueiro Verde: Grandes Clássicos')),
      ('pre', 'Tropa dos Lanternas Verdes #201-206', '1986 · Steve Englehart', r(DC + 'Tropa dos Lanternas Verdes/Tropa dos Lanternas Verdes (1986)')),
      ('par', 'Lanterna Verde: Terra Um', '2018 · fora da cronologia', r(DC + 'Lanterna Verde/Lanterna Verde: Terra Um (2018)'))],
     depois=['zero-hora'])

saga('lv-johns', 'dc-lanterna', 'Lanterna Verde de Geoff Johns', 'Green Lantern by Geoff Johns', 2004,
     'A fase mais famosa do Lanterna: Hal volta, a Tropa Sinestro declara guerra, surgem as lanternas de todas as cores e chega A Noite Mais Densa.',
     [('main', 'Lanterna Verde: Renascimento', '#1-6 · Hal Jordan volta', r(DC + 'Lanterna Verde/Lanterna Verde: Renascimento (2004)')),
      ('par', 'Tropa dos Lanternas Verdes: Recarga', '2005 · a Tropa se reconstrói', r(DC + 'Tropa dos Lanternas Verdes/Tropa dos Lanternas Verdes: Recarga (2005)')),
      ('main', 'Sem Medo · Vingança · Procurado: Hal Jordan', 'Lanterna Verde #1-20', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 1, 20)),
      ('main', 'A Guerra dos Anéis (Tropa Sinestro)', 'Lanterna Verde #21-25 + especial da Tropa Sinestro', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 21, 25)),
      ('main', 'Os Lanternas Alfa', 'Lanterna Verde #26-28', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 26, 28)),
      ('main', 'Origem Secreta', 'Lanterna Verde #29-35', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 29, 35)),
      ('main', 'A Fúria dos Lanternas Vermelhos', 'Lanterna Verde #36-38', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 36, 38)),
      ('main', 'Agente Laranja', 'Lanterna Verde #39-42', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 39, 42)),
      ('main', 'A Noite Mais Densa #1-8', 'a minissérie completa · Geoff Johns e Ivan Reis', r(DC + 'Lanterna Verde/A Noite Mais Densa (2009)', 1, 8)),
      ('tie', 'A Noite Mais Densa: tie-ins na ordem', 'Lanterna Verde #43-52, Tropa e os outros tie-ins, numerados na ordem de leitura (partes #14-88; as 13 primeiras não estão no acervo)', r(DC + 'Lanterna Verde/A Noite Mais Densa - Tie-ins (ordem de leitura)')),
      ('main', 'O Dia Mais Claro', 'Lanterna Verde #53-62', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 53, 62)),
      ('main', 'A Guerra dos Lanternas Verdes', 'Lanterna Verde #63-67', r(DC + 'Lanterna Verde/Lanterna Verde (2005)', 63, 67)),
      ('pos', 'Flashpoint', '2011', r(DC + 'Flash/Flashpoint')),
      ('main', 'Lanterna Verde (Novos 52)', '#1-20 · Sinestro com o anel verde até A Ira do Primeiro Lanterna', r(N52 + 'Lanterna Verde', 1, 20)),
      ('par', 'Lanterna Verde: Os Novos Guardiões', '#1-20, ao mesmo tempo', r(N52 + 'Lanterna Verde: Os Novos Guardiões', 1, 20)),
      ('pos', 'Lanterna Verde (Novos 52) #21 em diante', 'Robert Venditti', r(N52 + 'Lanterna Verde', 21, 52))],
     antes=['zero-hora'], junto=['crise-infinita'])

saga('lv-hoje', 'dc-lanterna', 'Lanterna Verde: de 2018 até hoje', 'Green Lantern 2018-today', 2018,
     'Grant Morrison transforma Hal num policial espacial, depois Jeremy Adams traz Hal de volta à Terra no Amanhecer DC.',
     [('main', 'Lanterna Verde: Enfrente Meu Poder', '2018-19 · #1-12 · Grant Morrison', r(DC + 'Lanterna Verde/Lanterna Verde - Enfrente Meu Poder (2018)')),
      ('main', 'Lanternas Verdes: Blackstars', '2019 · continuação de Morrison', r(DC + 'Lanterna Verde/Lanternas Verdes: BlackStars (2019)')),
      ('par', 'Lanterna Verde: 80 Anos', 'especial 2020', r(DC + 'Lanterna Verde/Lanterna Verde - 80 Anos (2020)')),
      ('main', 'Lanterna Verde (2023)', 'Jeremy Adams · Amanhecer DC', r(DC + 'Lanterna Verde/Lanterna Verde (2023 - Atualmente)')),
      ('par', 'Tropa dos Lanternas Verdes (2025)', 'no DC Tudo ou Nada', r(DC + 'Tropa dos Lanternas Verdes/Tropa dos Lanternas Verdes (2025 - Atual)')),
      ('par', 'Lanterna Verde Absoluto', 'outro universo, no Absoluto', r(DC + 'Universo Absoluto/Lanterna Verde Absoluto'))],
     junto=['amanhecer'])

# ───────────────────────── DC hoje ─────────────────────────
saga('amanhecer', 'dc-hoje', 'Amanhecer DC', 'Dawn of DC', 2023,
     'Depois da Crise Sombria (2022) a DC renovou as revistas principais. Estas saíram juntas entre 2023 e 2024 e dá para ler lado a lado.',
     [('pre', 'Crise Sombria nas Infinitas Terras', '2022', None),
      ('main', 'Superman (2023)', '#1-12 · Joshua Williamson', r(SUP23, 1, 12)),
      ('main', 'Casa de Brainiac', 'Superman #13-15 (com Action Comics #1064-1066, fora do acervo)', r(SUP23, 13, 15)),
      ('pos', 'Superman #16-19', 'depois da Casa de Brainiac, Lex na prisão', r(SUP23, 16, 19)),
      ('par', 'Terrores dos Cavaleiros: Superman', 'evento Knight Terrors (2023)', r(DC + 'Superman/Séries Mensais Completas (1938 - 2026)/Superman - Especiais e Eventos', n='terrores')),
      ('par', 'Mulher-Maravilha (2023)', 'Tom King', r(DC + 'Mulher Maravilha/Mulher Maravilha (2023)')),
      ('par', 'Titãs (2023)', 'Tom Taylor · Mundo Fera', r(DC + 'Titãs/Titãs (2023)', 1, 27)),
      ('par', 'The Flash (2023)', 'Simon Spurrier', r(DC + 'Flash/The Flash (2023)')),
      ('par', 'Lanterna Verde (2023)', 'Jeremy Adams', r(DC + 'Lanterna Verde/Lanterna Verde (2023 - Atualmente)')),
      ('par', 'Arqueiro Verde (2023)', 'Chris Condon', r(DC + 'Arqueiro Verde/Arqueiro Verde (2024-Atual)')),
      ('par', 'Batman de Chip Zdarsky', 'Batman #131-157', r(B16, 131, 157)),
      ('pos', 'Poder Absoluto', '2024 · Amanda Waller tira os poderes dos heróis', None)],
     antes=['metal'], depois=['tudo-ou-nada'])

saga('tudo-ou-nada', 'dc-hoje', 'DC Tudo ou Nada', 'DC All In', 2024,
     'O especial de outubro de 2024 divide a DC em duas: o Universo DC de sempre (Tudo ou Nada) e o novo Universo Absoluto, criado quando Darkseid se sacrifica.',
     [('pre', 'Poder Absoluto', '2024', None),
      ('main', 'DC Tudo ou Nada: Especial #1', 'leia primeiro', r(DC + 'DC Tudo ou Nada (Especial)', n='especial')),
      ('par', 'Darkseid vs. o Mundo', 'extra do mesmo pacote', r(DC + 'DC Tudo ou Nada (Especial)', n='darkseid')),
      ('main', 'Liga da Justiça Sem Limites', '#1-10 · Mark Waid', r(DC + 'Liga da Justiça/Liga da Justiça Sem Limites (2025)', 1, 10)),
      ('par', 'Superman (2023)', '#20-30', r(SUP23, 20, 30)),
      ('par', 'Batman (2025)', 'Matt Fraction', r(DC + 'Batman/Séries Mensais Completas (1940 - 2026)/Batman (2025-Atual)')),
      ('par', 'Tropa dos Lanternas Verdes (2025)', '', r(DC + 'Tropa dos Lanternas Verdes/Tropa dos Lanternas Verdes (2025 - Atual)')),
      ('par', 'Supergirl (2025)', '', r(DC + 'Supergirl/Supergirl (2025-Atual)')),
      ('par', 'Batgirl (2024)', '', r(DC + 'Batgirl/Batgirl (2024)')),
      ('par', 'Senhor Incrível (2025)', '', r(DC + 'Senhor Incrível (2025)')),
      ('pos', 'DC K.O.', 'o torneio de 2025-26', r(DC + 'DC K.O. (2025)'))],
     junto=['absoluto'], depois=['dc-ko'])

saga('absoluto', 'dc-hoje', 'Universo Absoluto', 'Absolute Universe', 2024,
     'Um universo novo onde a Trindade começa sem as vantagens de sempre: Bruce sem fortuna, Diana criada no inferno, Kal-El sem Smallville. Ordem de lançamento.',
     [('pre', 'DC Tudo ou Nada: Especial #1', 'out. 2024 · onde nasce o Universo Absoluto', r(DC + 'DC Tudo ou Nada (Especial)', n='especial')),
      ('main', 'Batman Absoluto', 'out. 2024 · Scott Snyder e Nick Dragotta', r(DC + 'Universo Absoluto/Batman Absoluto')),
      ('main', 'Mulher-Maravilha Absoluta', 'nov. 2024 · Kelly Thompson', r(DC + 'Universo Absoluto/Mulher Maravilha Absoluta')),
      ('main', 'Superman Absoluto', 'nov. 2024 · Jason Aaron', r(DC + 'Universo Absoluto/Superman Absoluto')),
      ('main', 'Flash Absoluto', 'mar. 2025 · Jeff Lemire', r(DC + 'Universo Absoluto/Flash Absoluto')),
      ('main', 'Caçador de Marte Absoluto', 'mar. 2025 · Deniz Camp', r(DC + 'Universo Absoluto/Caçador de Marte Absoluto')),
      ('main', 'Lanterna Verde Absoluto', 'abr. 2025 · Al Ewing', r(DC + 'Universo Absoluto/Lanterna Verde Absoluto')),
      ('pos', 'Mal Absoluto', 'out. 2025 · Absolute Evil', r(DC + 'Universo Absoluto/Mal Absoluto (2025)')),
      ('pos', 'Mulher-Gato Absoluta', '2026', r(DC + 'Universo Absoluto/Mulher Gato Absoluta')),
      ('pos', 'Arqueiro Verde Absoluto', '2026', r(DC + 'Universo Absoluto/Arqueiro Verde Absoluto')),
      ('par', 'Cassandra Cain', 'especial', r(DC + 'Universo Absoluto/Cassandra Cain'))],
     junto=['tudo-ou-nada', 'dc-ko'])

saga('dc-ko', 'dc-hoje', 'DC K.O.', 'DC K.O.', 2025,
     'Darkseid volta e só um campeão pode pará-lo: o Superman organiza um torneio com heróis e vilões para escolher quem vai receber o poder Ômega. Segundo capítulo da história de Darkseid que começou no Tudo ou Nada.',
     [('pre', 'DC Tudo ou Nada: Especial #1', 'onde a história de Darkseid começa', r(DC + 'DC Tudo ou Nada (Especial)', n='especial')),
      ('pre', 'Liga da Justiça Sem Limites #6-11', 'o tempo "quebrado"', None),
      ('pre', 'Superman #28-30', '', r(SUP23, 28, 30)),
      ('pre', 'Liga da Justiça: O Ato Ômega · Aquaman #11', 'set.-out. 2025', None),
      ('main', 'DC K.O. #1', 'out. 2025', r(DC + 'DC K.O. (2025)', 1, 1)),
      ('tie', 'Titãs #28 · Superman #31', 'logo depois do #1', [r(DC + 'Titãs/Titãs (2023)', 28, 28), r(SUP23, 31, 31)]),
      ('tie', 'Flash #26 · Liga Sem Limites #12 · Knightfight #1', '', None),
      ('tie', 'Titãs #29', '', r(DC + 'Titãs/Titãs (2023)', 29, 29)),
      ('main', 'DC K.O. #2', 'nov. 2025', r(DC + 'DC K.O. (2025)', 2, 2)),
      ('tie', 'Superman #32-33 · Titãs #30', 'as lutas da chave', [r(SUP23, 32, 33), r(DC + 'Titãs/Titãs (2023)', 30, 30)]),
      ('tie', 'Lutas especiais', 'Superman vs. Capitão Átomo, Mulher-Maravilha vs. Lobo, Arlequina vs. Zatanna, Capuz Vermelho vs. Coringa', None),
      ('main', 'DC K.O. #3', '', r(DC + 'DC K.O. (2025)', 3, 3)),
      ('tie', 'Titãs #31 · Superman #34', '', [r(DC + 'Titãs/Titãs (2023)', 31, 31), r(SUP23, 34, 34)]),
      ('main', 'DC K.O. #4', '', r(DC + 'DC K.O. (2025)', 4, 4)),
      ('tie', 'Titãs #32 · Superman #35', 'fim da fase de Titãs e do arco do Superman', [r(DC + 'Titãs/Titãs (2023)', 32, 32), r(SUP23, 35, 35)]),
      ('main', 'DC K.O. #5', 'final', r(DC + 'DC K.O. (2025)', 5, 5)),
      ('pos', 'Superman #36 em diante', 'começa a história do Prime', r(SUP23, 36, 99))],
     antes=['tudo-ou-nada'], junto=['absoluto'])

# ───────────────────────── DC · outros mundos ─────────────────────────
saga('dceased', 'dc-outros', 'DCeased', 'DCeased', 2019,
     'A Equação Anti-Vida vira um vírus zumbi e infecta a Terra pela internet. As outras séries acontecem durante e depois da história principal.',
     [('main', 'DCeased', '#1-6 · Tom Taylor', r(DC + 'Dceased/Dceased (2019)', n='de 006')),
      ('par', 'DCeased: Um Bom Dia para Morrer', 'especial, acontece durante o surto', r(DC + 'Dceased/Dceased (2019)', n='bom dia')),
      ('par', 'DCeased: Imortais', '#1-3 · os vilões durante o fim do mundo', r(DC + 'Dceased/Dceased: Imortais')),
      ('par', 'DCeased: Esperança no Fim do Mundo', '#1-15 · histórias durante a epidemia', r(DC + 'Dceased/Dceased: Esperança no Fim do Mundo')),
      ('pos', 'DCeased: Planeta Morto', '#1-7 · cinco anos depois', r(DC + 'Dceased/Dceased: Planeta Morto')),
      ('pos', 'DCeased: A Guerra dos Deuses Desmortos', '#1-8 · o final', r(DC + 'Dceased/Dceased: A Guerra dos Deuses Desmortos'))])

saga('injustica', 'dc-outros', 'Injustiça: Deuses Entre Nós', 'Injustice: Gods Among Us', 2013,
     'O Coringa engana o Superman e destrói Metrópolis. O Superman vira um tirano, e o Batman lidera a resistência. Prelúdio do jogo.',
     [('main', 'Ano Um', '12 arcos', r(DC + 'Injustiça - Deuses Entre Nós Ano 1 (2013)')),
      ('pos', 'Anos Dois a Cinco', '', None),
      ('pos', 'Injustiça 2', '', None)])

saga('elseworlds-superman', 'dc-outros', 'Superman: histórias essenciais', 'Superman essentials', 1938,
     'Do Action Comics #1 às histórias fechadas que os guias recomendam (DC.com, Comic Book Herald), em ordem de publicação.',
     [('pre', 'Action Comics #1-2', '1938 · a estreia do Superman', r(DC + 'Superman/Séries Mensais Completas (1938 - 2026)/Action Comics (1938)', 1, 2)),
      ('main', 'Superman: As Quatro Estações', '1998 · Loeb e Sale', [r(DC + 'Superman - As Quatro Estações (1999)'), r(DC + 'Superman/Superman: As Quatro Estações')], True),
      ('par', 'Superman e Monstro do Pântano', '2002', r(DC + 'Superman e Monstro do Pântano (2002)')),
      ('main', 'Superman: Brainiac', '2008 · Action Comics #866-870, Geoff Johns', r(DC + 'Superman/Superman - Brainiac (2008)')),
      ('main', 'Superman: Terra Um', '2010', r(DC + 'Superman/Superman: Terra Um')),
      ('main', 'Superman: Perdido', '2023 · Christopher Priest', r(DC + 'Superman/Superman – Perdido (2023)')),
      ('pos', 'Superman: O Estrangeiro', '2026', r(DC + 'Superman/Superman: O Estrangeiro (2026)')),
      ('par', 'Especiais do Superman', 'Anual 2023, Superman Day 2025, Anual Ano Mil 2026', r(DC + 'Superman/Séries Mensais Completas (1938 - 2026)/Superman - Especiais e Eventos'))])

# ───────────────────────── X-Men ─────────────────────────
saga('xmen-classicos', 'mv-xmen', 'X-Men: os clássicos (1963-1993)', 'Uncanny X-Men classics', 1963,
     'Da primeira equipe de Stan Lee e Jack Kirby à fase de Chris Claremont e aos crossovers dos anos 90.',
     [('main', 'Fabulosos X-Men #1-99', '1963-76', r(MV + 'Fabulosos X-Men (V.1) (1963-2011)')),
      ('main', 'A Saga da Fênix Negra', 'Fabulosos X-Men #129-137 (1980)', r(MV + 'X-Men - A Saga da Fênix Negra (1980)')),
      ('main', 'Deus Ama, o Homem Mata', '1982 · graphic novel', r(MV + 'X-Men - Deus Ama o Homem Mata (1982)')),
      ('main', 'O Massacre de Mutantes', '1986', r(MV + 'X-Men - Massacre dos Mutantes (1986)')),
      ('main', 'Programa de Extermínio', '1990-91 · X-Tinction Agenda', r(MV + 'X-Men - Programa de Extermínio (1991)')),
      ('main', 'X-Men (1991) #1-13', 'a equipe azul de Claremont e Jim Lee', r(MV + '(1) X-Men - 001-113', 1, 13)),
      ('main', 'A Canção do Carrasco', '1992-93 · 13 partes', r(MV + 'X-Men - A Canção do Carrasco (1992)')),
      ('main', 'Atrações Fatais', '1993 · Magneto arranca o adamantium do Wolverine', r(MV + 'X-Men - Atrações Fatais (1993)')),
      ('main', 'Laços de Sangue', '1993 · com os Vingadores', r(MV + 'X-Men - Laços de Sangue (1993)')),
      ('pos', 'X-Men (1991) #14-113', 'continua até 2001', r(MV + '(1) X-Men - 001-113', 14, 113)),
      ('pos', 'A Era do Apocalipse', '1995', None),
      ('par', 'Wolverine (1982)', '#1-4 · Claremont e Frank Miller, no Japão', r(MV + 'Wolverine (1982)')),
      ('par', 'O Retorno da Fênix', 'minissérie brasileira de 1988: a volta da Jean Grey (1986)', r(MV + 'X-Men - O Retorno da Fênix (1988)')),
      ('par', 'Anuais dos X-Men', '1992-2001', r(MV + 'X-Men - Anuais')),
      ('par', 'X-Men Legacy Anual', '2007', r(MV + '(3) X-Men - 157-207'))],
     depois=['xmen-moderno'])

saga('xmen-moderno', 'mv-xmen', 'X-Men: de Morrison a Vingadores vs. X-Men', 'New X-Men · House of M · AvX', 2001,
     'Os Novos X-Men de Grant Morrison, a Dinastia M que quase acaba com os mutantes e a guerra contra os Vingadores pela Fênix.',
     [('main', 'Novos X-Men #114-156', '2001-04 · Grant Morrison', r(MV + '(2) X-Men (Novos X-men) - 114-156')),
      ('main', 'X-Men #157-165', '2004-05', r(MV + '(3) X-Men - 157-207', 157, 165)),
      ('main', 'Dinastia M', '2005 · "Chega de mutantes"', r(MV + 'Dinastia M')),
      ('pos', 'Dizimação: O Filho de M', '2006 · Mercúrio depois da Dinastia', r(MV + 'Dizimação - Herdeiro M')),
      ('pos', 'Dizimação: Esquadrão Sentinela O*N*E', '2006', r(MV + 'X-Men - Dizimação M - Esquadrão Sentinela:ONE (2006)')),
      ('main', 'X-Men #166-207', '2005-08 · até o Complexo de Messias', r(MV + '(3) X-Men - 157-207', 166, 207)),
      ('main', 'X-Men: Legado #208-275', '2008-12 · Xavier e depois Vampira', r(MV + '(4) X-Men (Legacy) - 208-275')),
      ('par', 'X-Men (2010)', 'Victor Gischler · A Maldição dos Mutantes', r(MV + 'X-Men (vol lançado paralelo ao 1991) (2010-2012)')),
      ('main', 'Vingadores vs. X-Men', '2012 · com as tie-ins já na ordem', r(MV + 'Vingadores Vs X-Men (2012)')),
      ('tie', 'Fabulosos X-Men (2012)', 'Kieron Gillen, liga com VvX', r(MV + 'Fabulosos X-Men (V.2) (2012)')),
      ('pos', 'Fabulosos X-Men (2013)', 'Brian Michael Bendis, depois de VvX', r(MV + 'Fabulosos X-Men (V.3) (2013-2015)')),
      ('par', 'X-Men (2013)', 'Brian Wood · a equipe só de mulheres', r(MV + 'X-Men (2013)')),
      ('pos', 'X-Men: Vermelhos (2018)', 'Tom Taylor · Jean Grey de volta', r(MV + 'X-Men: Vermelhos Vol 1 (2018)'))],
     antes=['xmen-classicos'], depois=['krakoa'], junto=['linha-marvel'])

saga('krakoa', 'mv-xmen', 'Era Krakoa', 'House of X · Powers of X · Krakoan Age', 2019,
     'Jonathan Hickman cria uma nação mutante na ilha viva de Krakoa. Dinastia X e Poderes dos X se leem intercalados: D1, P1, P2, D2, D3, D4, P3, D5, P4, P5, D6, P6.',
     [('main', 'Dinastia X', '#1-6 · intercale com Poderes dos X', r(MV + 'X-Men - Dinastia X (2019)')),
      ('main', 'Poderes dos X', '#1-6', r(MV + 'X-Men - Poderes dos X (2019)')),
      ('main', 'X-Men (2019)', '#1-21 · Hickman', r(MV + 'X-Men (2019)')),
      ('pos', 'X de Espadas', '2020', None),
      ('main', 'Inferno', '2021-22 · #1-4, o fim da fase Hickman', r(MV + 'X-Men Inferno (2021)')),
      ('par', 'X-Men: Vermelhos (2022)', 'Al Ewing · Marte', r(MV + 'X-Men: Vermelhos Vol 2 (2022)')),
      ('par', 'Legião de X', '2022 · Si Spurrier', r(MV + 'X-Men - Legião de X (2022)')),
      ('main', 'X-Men (2021)', 'Gerry Duggan · a equipe pública', r(MV + 'X-Men (2021)')),
      ('main', 'O Julgamento de Magneto', '2021-22 · #1-5', r(MV + 'X-Men - O Julgamento de Magneto (2022)')),
      ('main', 'V.X.E.: Dia do Julgamento', '2022 · com tie-ins', r(MV + 'Dia do Julgamento (2022)')),
      ('main', 'Baile do Inferno 2023', 'a noite que derruba Krakoa', r(MV + 'X-Men - Baile do Inferno (2023)')),
      ('main', 'A Queda da Dinastia X', '2024 · #1-5', r(MV + 'X-Men - A Queda da Dinastia X (2024)')),
      ('par', 'A Ressurreição de Magneto', '2024 · #1-4', r(MV + 'X-Men - A Ressurreição de Magneto')),
      ('pos', 'A Ascensão dos Poderes dos X', '2024', None),
      ('tie', 'X-Men: Planetária', '2021 · terraformam Marte depois da Gala', r(MV + 'X-Men - Especiais', n='planet'))],
     antes=['xmen-moderno'], depois=['das-cinzas'])

saga('das-cinzas', 'mv-xmen', 'Das Cinzas → Era da Revelação → Sombras do Amanhã', 'From the Ashes · Age of Revelation · Shadows of Tomorrow', 2024,
     'Depois de Krakoa, Ciclope monta a equipe no Alasca (Jed MacKay). No fim de 2025 a Era da Revelação pula 10 anos no futuro, e em 2026 começam as Sombras do Amanhã.',
     [('main', 'X-Men (2024) #1-18', 'Das Cinzas · Jed MacKay', r(MV + 'X-Men (2024)', 1, 18)),
      ('par', 'Excepcionais X-Men', 'Eve Ewing', r(MV + 'Excepcionais X-Men (2026)')),
      ('par', 'Magia (2025)', '#1-10 · Ashley Allen', r(MV + 'Magia (2025)')),
      ('pre', 'X-Men #19-22', 'prólogo da Era da Revelação', r(MV + 'X-Men (2024)', 19, 22)),
      ('main', 'Era da Revelação: Abertura', 'out. 2025', r(MV + 'X-Men: A era do Revelação (2025)', n='abertura')),
      ('tie', 'Incríveis X-Men', '#1-3 · a equipe do futuro', r(MV + 'X-Men: A era do Revelação (2025)', n='incr')),
      ('tie', 'Binário, Laura Kinney: Dentes-de-Sabre, Vampira Tempestade e outras', '20 minisséries de 3 edições', None),
      ('main', 'Era da Revelação: Final', 'dez. 2025', None),
      ('pos', 'X-Men (2024) #23 em diante', 'Sombras do Amanhã · 2026', r(MV + 'X-Men (2024)', 23, 99)),
      ('pos', 'X-Men Unidos (2026)', 'Sombras do Amanhã · a série central da fase', r(MV + 'X-Men Unidos (2026)')),
      ('pos', 'Ciclope (2026)', 'Sombras do Amanhã', r(MV + 'Ciclope (2026)')),
      ('pos', 'Geração X-23 (2026)', 'Sombras do Amanhã', r(MV + 'Geração X-23 (2026)')),
      ('pos', 'Vampira (2026)', '', r(MV + 'Vampira (2026)')),
      ('pos', 'Magia e Colossus (2026)', '', r(MV + 'Magia e Colossus (2026)')),
      ('pos', 'X-Men: Outback (2026)', '', r(MV + 'X-Men Outback (2026)'))],
     antes=['krakoa'])

# ───────────────────────── Marvel · eventos ─────────────────────────
saga('linha-marvel', 'mv-eventos', 'Linha do tempo dos eventos Marvel', 'Marvel events timeline', 2005,
     'Os grandes eventos da Marvel em sequência, da Dinastia M ao Armagedom. Cada um bagunça o status quo que o próximo herda.',
     [('main', 'Dinastia M', '2005', r(MV + 'Dinastia M')),
      ('main', 'Guerra Civil', '2006-07', None),
      ('main', 'Illuminati', '2006-07 · os segredos por trás de tudo', r(MV + 'Illuminati', n='^2007')),
      ('main', 'Guerra Silenciosa', '2007 · Inumanos', r(MV + 'Guerra Silenciosa (2007)')),
      ('main', 'Invasão Secreta', '2008 · os Skrulls', r(MV + 'Invasão Secreta (2008)')),
      ('main', 'Reinado Sombrio', '2009 · Norman Osborn no comando', r(MV + 'Vingadores Sombrios (2009)')),
      ('main', 'Cerco', '2010', None),
      ('main', 'Terra das Sombras', '2010 · Demolidor', r(MV + 'Terra das Sombras')),
      ('main', 'A Essência do Medo', '2011', r(MV + 'Essência do Medo (2010)')),
      ('main', 'Ilha-Aranha', '2011', r(MV + 'Ilha-Aranha')),
      ('main', 'Vingadores vs. X-Men', '2012', r(MV + 'Vingadores Vs X-Men (2012)')),
      ('main', 'A Era de Ultron', '2013', r(MV + 'Era de Ultron (2013)')),
      ('main', 'Pecado Original', '2014', r(MV + 'Pecado Original')),
      ('main', 'Guerras Secretas', '2015 · o fim do Universo Ultimate', r(MV + 'Guerras Secretas (2015)')),
      ('main', 'Guerra Civil II', '2016', None),
      ('main', 'Guerra dos Reinos', '2019', None),
      ('main', 'Dark Ages', '2021', r(MV + 'Dark Ages (2021)')),
      ('main', 'Darkhold', '2021-22', r(MV + 'Darkhold')),
      ('main', 'V.X.E.: Dia do Julgamento', '2022', r(MV + 'Dia do Julgamento (2022)')),
      ('main', 'Darkweb', '2022-23', r(MV + 'Darkweb')),
      ('main', 'Um Mundo nas Mãos do Destino', '2025', r(MV + 'Um Mundo nas Mãos do Destino (2025)')),
      ('main', 'Vingadores: Armagedom', '2026', r(MV + 'Vingadores - Armageddon (2026)')),
      ('par', 'Invasão Secreta (2022-23)', '#1-5 · Ryan North, Maria Hill contra os Skrulls', r(MV + 'Invasão Secreta Vol. 02'))],
     depois=['armagedom'])

saga('reinado-sombrio', 'mv-eventos', 'Invasão Secreta e Reinado Sombrio', 'Secret Invasion · Dark Reign', 2007,
     'Os Illuminati escondem segredos, os Skrulls se infiltram em tudo, e quem salva o dia é Norman Osborn, que ganha o comando dos heróis e monta os Vingadores Sombrios.',
     [('pre', 'Illuminati', '2007 · #1-5', r(MV + 'Illuminati', n='^2007')),
      ('pre', 'Guerra Silenciosa', '2007 · #1-6, os Inumanos atacam', r(MV + 'Guerra Silenciosa (2007)')),
      ('main', 'Invasão Secreta', '2008 · #1-8', r(MV + 'Invasão Secreta (2008)')),
      ('tie', 'Jovens Vingadores e Fugitivos: Invasão Secreta', '', r(MV + 'Jovens Vingadores', n='invas')),
      ('main', 'Vingadores Sombrios', '2009 · #1-16', r(MV + 'Vingadores Sombrios (2009)')),
      ('tie', 'Reinado Sombrio: Jovens Vingadores', '#1-5', r(MV + 'Jovens Vingadores', n='reinado')),
      ('pos', 'Cerco', '2010 · o fim do Reinado Sombrio', None),
      ('pos', 'Vingadores Sombrios (2012)', '#175-190 · continua Thunderbolts', r(MV + 'Vingadores Sombrios (2012)'))],
     depois=['essencia'])

saga('essencia', 'mv-eventos', 'A Essência do Medo', 'Fear Itself', 2011,
     'A Serpente, irmão de Odin, desperta e entrega martelos mágicos aos Dignos. As edições 7.1 a 7.3 e Os Dignos fecham a história.',
     [('main', 'A Essência do Medo', '#1-7', r(MV + 'Essência do Medo (2010)', n='^cap')),
      ('pos', 'Epílogos 7.1 · 7.2 · 7.3', 'Capitão América, Thor, Homem de Ferro', r(MV + 'Essência do Medo (2010)', n='^7\\.')),
      ('par', 'Os Dignos', '', r(MV + 'Essência do Medo (2010)', n='dignos'))],
     antes=['reinado-sombrio'])

saga('guerras-secretas', 'mv-eventos', 'Guerras Secretas (2015)', 'Secret Wars', 2015,
     'As incursões destroem os universos até sobrar o Mundo Bélico do Doutor Destino. Fim do Universo Ultimate e começo da Marvel atual.',
     [('pre', 'Era de Ultron', '2013', r(MV + 'Era de Ultron (2013)')),
      ('pre', 'Pecado Original', '2014 · #0-8', r(MV + 'Pecado Original')),
      ('pre', 'Vingadores e Novos Vingadores de Hickman', '2012-15', None),
      ('main', 'Guerras Secretas', '#0-9', r(MV + 'Guerras Secretas (2015)')),
      ('par', 'Esquadrão Supremo (2016)', 'o Esquadrão depois das Guerras', r(MV + 'Esquadrão Supremo', n='^2016')),
      ('pos', 'O que Aconteceria se o Universo Ultimate sobrevivesse às Guerras Secretas?', '', r(MV + 'O Que Aconteceria Se')),
      ('tie', 'Kitty Pryde e Senhor das Estrelas', '2015 · #1-3, tie-in', r(MV + 'Senhor Das Estrelas', n='^kitty')),
      ('pos', 'Illuminati (2016)', '#1-7 · o Capuz monta os Illuminati dos vilões', r(MV + 'Illuminati', n='^2016'))],
     junto=['ultimate-classico'])

saga('armagedom', 'mv-eventos', 'Destino → Vingadores: Armagedom', 'One World Under Doom · Avengers: Armageddon', 2025,
     'O Doutor Destino vira o Mago Supremo e governa a Terra. Quando cai, o Hulk Vermelho toma a Latvéria e leva ao Armagedom de Chip Zdarsky, que muda os Vingadores.',
     [('main', 'Um Mundo nas Mãos do Destino', '2025 · #1-9, Ryan North', r(MV + 'Um Mundo nas Mãos do Destino (2025)')),
      ('par', 'Capitão América (2025) #1-5', 'Chip Zdarsky, durante o Destino', r(MV + 'Capitão América (2025)', 1, 5)),
      ('pre', 'A Vontade do Destino', 'dez. 2025', None),
      ('pre', 'Capitão América #6-11', 'prólogo do Armagedom', r(MV + 'Capitão América (2025)', 6, 11)),
      ('pre', 'Wolverine: Armas do Armagedom', '#1-4', None),
      ('main', 'Vingadores: Armagedom #1', 'jun. 2026', r(MV + 'Vingadores - Armageddon (2026)', 1, 1)),
      ('tie', 'Capitão América #12-13', '', r(MV + 'Capitão América (2025)', 12, 13)),
      ('main', 'Vingadores: Armagedom #2', 'jul. 2026', r(MV + 'Vingadores - Armageddon (2026)', 2, 2)),
      ('tie', 'Capitão América #14', '', r(MV + 'Capitão América (2025)', 14, 14)),
      ('main', 'Vingadores: Armagedom #3', 'ago. 2026', r(MV + 'Vingadores - Armageddon (2026)', 3, 3)),
      ('tie', 'Capitão América #15', '', r(MV + 'Capitão América (2025)', 15, 15)),
      ('main', 'Vingadores: Armagedom #4-5', 'set.-out. 2026 · o final', r(MV + 'Vingadores - Armageddon (2026)', 4, 5)),
      ('tie', 'Capitão América #16', '', r(MV + 'Capitão América (2025)', 16, 16)),
      ('par', 'Homem de Ferro (2026)', 'saiu junto', r(MV + 'Homem de Ferro (2026)'))],
     antes=['linha-marvel'])

saga('zumbis', 'mv-eventos', 'Marvel Zumbis', 'Marvel Zombies', 2006,
     'Num universo paralelo, os heróis viram zumbis famintos. Leia em ordem.',
     [('main', 'Marvel Zumbis', '2006 · #1-5', r(MV + 'Marvel Zombies I (2006)')),
      ('main', 'Marvel Zumbis 2', '2007 · #1-5', r(MV + 'Marvel Zombies II (2007)'))])

saga('marvel-dc', 'mv-eventos', 'Encontros Marvel e DC', 'Marvel/DC crossovers', 1981,
     'As vezes em que as duas editoras se encontraram, em ordem de publicação.',
     [('main', 'Batman vs. Hulk', '1981', r(DC + 'Batman/Batman Vs Hulk')),
      ('main', 'Marvel vs. DC', '1996 · #1-4', r(MV + 'Marvel Vs DC')),
      ('main', 'Batman/Deadpool', '2025', r('DC-MARVEL CROSSOVER/Batman-Deadpool')),
      ('main', 'Superman/Homem-Aranha', '2026 · as duas edições', r('DC-MARVEL CROSSOVER/Superman-Homem Aranha'))])

# ───────────────────────── Homem-Aranha ─────────────────────────
saga('aranha', 'mv-aranha', 'Homem-Aranha: ordem de leitura', 'Spider-Man reading order', 1962,
     'A vida do Peter Parker na ordem dos guias de leitura (Comic Book Herald, Marvel.com). Os eventos com tie-ins têm saga própria: Ilha-Aranha, Guerra Sinistra e Darkweb.',
     [('main', 'Amazing Fantasy #15', '1962 · a primeira aparição', r(MV + 'Amazing Fantasy')),
      ('main', 'Perseguição', '1994', r(MV + 'Homem-Aranha: Perseguição (1994)')),
      ('main', 'Espetacular Homem-Aranha (2003)', '#1-27 · Paul Jenkins', r(MV + 'Espetacular Homem-Aranha (2003)')),
      ('main', 'O Amigão da Vizinhança (2005)', 'durante a Guerra Civil', r(MV + 'Homem-Aranha: Amigão da Vizinhança (2005)')),
      ('main', 'Ilha-Aranha', '2011 · Amazing #666-673 com tie-ins', r(MV + 'Ilha-Aranha')),
      ('par', 'Duende Vermelho: Morte Vermelha', '2019 · Norman com o simbionte Carnificina', r(MV + 'Duende Vermelho', n='morte vermelha')),
      ('par', 'Aranha-Fantasma', '2019 · Gwen Stacy da Terra-65', r(MV + 'Aranha-Fantasma (2019)')),
      ('main', 'Guerra Sinistra', '2021 · #1-4, fim da fase de Nick Spencer', r(MV + 'Guerra Sinistra')),
      ('main', 'Duende Dourado', '2022 · Norman tenta se redimir', r(MV + 'Duende Dourado')),
      ('main', 'Darkweb', '2022-23 · Ben Reilly vira Caos', r(MV + 'Darkweb')),
      ('main', 'Duende Vermelho (2023)', 'Normie Osborn com o simbionte', r(MV + 'Duende Vermelho', n='\\(2023\\)')),
      ('main', 'O Espantoso Homem-Aranha (2025)', 'Joe Kelly', r(MV + 'O Espantoso Homem-Aranha (2025)')),
      ('par', 'Superman/Homem-Aranha', '2026', r('DC-MARVEL CROSSOVER/Superman-Homem Aranha'))],
     junto=['simbiontes'])

saga('ilha-aranha', 'mv-aranha', 'Ilha-Aranha', 'Spider-Island', 2011,
     'Todo mundo em Nova York ganha os poderes do Homem-Aranha, e o Chacal está por trás. A pasta já vem na ordem de leitura: as edições principais com os tie-ins intercalados.',
     [('pre', 'Amazing Spider-Man #659-665', 'a preparação, fora do acervo', None),
      ('main', 'Ilha-Aranha completa', 'Amazing #666-673 e tie-ins (Manto & Adaga, Garota-Aranha, Herc, Punhos Mortais, Vingadores, Heróis de Aluguel, Mulher-Aranha, Pantera Negra) na ordem', r(MV + 'Ilha-Aranha'))],
     antes=['aranha'])

saga('darkweb', 'mv-aranha', 'Darkweb', 'Dark Web', 2022,
     'Ben Reilly vira Caos e se une à Madelyne Pryor, a Rainha Duende, para invadir Nova York com demônios do Limbo. Ordem do guia da Marvel.',
     [('main', 'Darkweb #1', 'o começo', r(MV + 'Darkweb', n='^cap')),
      ('tie', 'O Espetacular Homem-Aranha', 'tie-ins', r(MV + 'Darkweb', n='espetacular')),
      ('tie', 'Venom', 'tie-ins', r(MV + 'Darkweb', n='^venom')),
      ('tie', 'X-Men', 'tie-ins', r(MV + 'Darkweb', n='^x-men')),
      ('tie', 'Mary Jane e Gata Negra', '', r(MV + 'Darkweb', n='^mary jane')),
      ('tie', 'Ms. Marvel', '', r(MV + 'Darkweb', n='^ms')),
      ('main', 'Darkweb: Finale', 'o fim', r(MV + 'Darkweb', n='^finale'))],
     junto=['aranha'])

saga('simbiontes', 'mv-aranha', 'Venom e Carnificina', 'Venom · Absolute Carnage · King in Black', 2017,
     'A saga dos simbiontes de Donny Cates: o deus Knull, Carnificina Absoluta e o Rei de Preto, com o que veio depois.',
     [('pre', 'Venom: Protetor Letal', '1993 · #1-5, a primeira série do Venom', r(MV + 'Venom', n='^protetor letal')),
      ('pre', 'Venom (2011)', 'Rick Remender · Flash Thompson como Agente Venom', r(MV + 'Venom', n='^2011')),
      ('pre', 'Venom (2017)', 'Mike Costa · Eddie volta a ser o Venom', r(MV + 'Venom', n='^2017')),
      ('pre', 'Venomverso', '2017 · No Limiar do Venomverso e Venomverso #1-5', [r(MV + 'Venomverse', n='^(?!extremo)'), r(MV + 'Venom', n='limiar')]),
      ('main', 'Venom (2018)', '#1-35 · Donny Cates', r(MV + 'Venom', n='^2018')),
      ('par', 'Venomizados', '2018 · #1-5, os heróis tomados pelos simbiontes', r(MV + 'Venom', n='^venomizados')),
      ('main', 'Carnificina Absoluta', '2019 · #1-5', r(MV + 'Carnificina', n='absoluta')),
      ('main', 'Rei de Preto', '2020-21', None),
      ('main', 'Carnificina Extrema', '2021', r(MV + 'Carnificina', n='extrema')),
      ('pos', 'Venom (2021)', 'Al Ewing e Ram V', r(MV + 'Venom', n='^2021')),
      ('par', 'Carnificina Eternamente', '2022 · especial', r(MV + 'Carnificina', n='eternamente')),
      ('pos', 'Carnificina (2022)', '', r(MV + 'Carnificina', n='\\(2022\\)')),
      ('pos', 'Carnificina Reina: Alpha', '2023', r(MV + 'Carnificina', n='reina')),
      ('pos', 'Culto ao Carnificina', '2023', r(MV + 'Culto ao Carnificina')),
      ('par', 'Extremo Venomverso', '2023', r(MV + 'Venomverse', n='^extremo'))])

# ───────────────────────── Ultimate ─────────────────────────
saga('ultimate-classico', 'mv-ultimate', 'Universo Ultimate (2000-2015)', 'Ultimate Marvel', 2000,
     'O Homem-Aranha recontado do zero por Bendis e Bagley. Depois do Ultimato e da Morte do Homem-Aranha, Miles Morales assume, até as Guerras Secretas levarem Miles para a Terra principal.',
     [('main', 'Ultimate Homem-Aranha', '#1-128 · 2000-08', r(MV + 'Ultimate Homem-Aranha (2000)', 1, 128)),
      ('pre', 'Marcha para o Ultimato', 'Ultimate Origins, Os Supremos e Ultimate X-Men', r(MV + 'Ultimato', n='marcha')),
      ('tie', 'Ultimate Homem-Aranha #129-133', 'tie-ins do Ultimato', r(MV + 'Ultimate Homem-Aranha (2000)', 129, 133)),
      ('main', 'Ultimato', '2008-09 · #1-5', [r(MV + 'Ultimato (2008)'), r(MV + 'Ultimato', n='^cap')], True),
      ('main', 'Ultimate Comics Homem-Aranha', '2009-11 · inclui A Morte do Homem-Aranha (#156-160)', r(MV + 'Ultimate Comics Homem-Aranha (2009)')),
      ('main', 'Ultimate Comics Homem-Aranha (Miles Morales)', '2011-13 · #1-28', [r(MV + 'Ultimate Homem-Aranha Vol.2 (2011)'), r(MV + 'Miles Morales', n='v2 \\(2011\\)')], True),
      ('main', 'Miles Morales: Ultimate Homem-Aranha', '2014-15 · #1-12', [r(MV + 'O Ultimate Homem-Aranha (2015)'), r(MV + 'Miles Morales', n='\\(2014\\)')], True),
      ('main', 'Guerras Secretas', '2015 · o fim do Universo Ultimate', r(MV + 'Guerras Secretas (2015)')),
      ('pos', 'Homem-Aranha (2016)', 'Miles na Terra principal', [r(MV + 'Miles Morales: Homem-Aranha (2016)'), r(MV + 'Miles Morales', n='^homem-aranha \\(2016\\)|2016')], True),
      ('pos', 'Miles Morales: Homem-Aranha (2019)', 'Saladin Ahmed', [r(MV + 'Miles Morales: Homem-Aranha (2019)'), r(MV + 'Miles Morales', n='2019')], True),
      ('pos', 'Miles Morales: Homem-Aranha (2023)', 'Cody Ziglar', [r(MV + 'Miles Morales: Homem-Aranha (2023)'), r(MV + 'Miles Morales', n='^2023')], True),
      ('pos', 'Miles Morales: Homem-Aranha (2026)', '', r(MV + 'Miles Morales: Homem-Aranha (2026)'))],
     depois=['ultimate-novo'])

saga('ultimate-novo', 'mv-ultimate', 'Novo Universo Ultimate (Terra-6160)', 'Ultimate Universe 2023', 2023,
     'O Criador refaz um mundo sem heróis, e Jonathan Hickman reinicia o Ultimate. O relógio do Criador dá dois anos até o fim da linha, em 2026.',
     [('main', 'Invasão Ultimate', '2023 · #1-4', r(MV + 'Ultimate (2024) - Início do Novo Universo', n='invas')),
      ('main', 'Universo Ultimate #1', 'dez. 2023 · forma Os Supremos', r(MV + 'Ultimate (2024) - Início do Novo Universo', n='^(?!.*invas)')),
      ('main', 'Ultimate Homem-Aranha', 'jan. 2024 · Peter casado e com filhos', r(MV + 'Ultimate (2024) - Homem-Aranha')),
      ('par', 'Ultimate Pantera Negra', 'fev. 2024', None),
      ('main', 'Ultimate X-Men', 'mar. 2024 · Peach Momoko', r(MV + 'Ultimate (2024) - X-Men')),
      ('main', 'Os Supremos', 'jun. 2024 · Deniz Camp', r(MV + 'Ultimate (2024) - Os Supremos')),
      ('main', 'Universo Ultimate: Ano 1', 'dez. 2024', r(MV + 'Ultimate (2024) - Universo Ultimate', n='ano 1')),
      ('main', 'Ultimate Wolverine', 'jan. 2025', r(MV + 'Ultimate (2024) - Wolverine')),
      ('main', 'Ultimate Homem-Aranha: Incursão', '2025 · #1-5, Miles do novo Ultimate', r(MV + 'Ultimate (2024) - Incursão Ultimate')),
      ('main', 'Universo Ultimate: Ano 2', 'dez. 2025', r(MV + 'Ultimate (2024) - Universo Ultimate', n='ano 2')),
      ('main', 'Ultimate Endgame', '2026 · #1-5, o fim da linha', None),
      ('pos', 'Renascimento: Impacto Ultimate', 'maio 2026 · o que sobra do Ultimate na Terra principal', r(MV + 'Renascimento - Impacto Ultimate (2026)'))],
     antes=['ultimate-classico'])

# ───────────────────────── heróis ─────────────────────────
saga('demolidor', 'mv-herois', 'Demolidor: ordem de leitura', 'Daredevil reading order', 1979,
     'Do Demolidor de Frank Miller à fase atual. As minisséries especiais estão no ponto em que encaixam melhor.',
     [('main', 'Demolidor por Frank Miller e Klaus Janson', '1979-83 · Elektra e o Tentáculo', r(MV + 'Demolidor por Frank Miller & Klaus Janson')),
      ('main', 'Demolidor: A Queda de Murdock (Renascido)', '1986 · Daredevil #227-233', r(MV + 'Demolidor - Renascido')),
      ('par', 'Demolidor: O Homem Sem Medo', '1993 · origem por Miller', None),
      ('par', 'Demolidor: Ninja', '2000', r(MV + 'Demolidor: Ninja (2000)')),
      ('par', 'Demolidor: Amarelo', '2001 · Loeb e Sale, o começo', r(MV + 'Demolidor: Amarelo (2001)')),
      ('par', 'Demolidor vs. Justiceiro', '2005', r(MV + 'Demolidor vs. Justiceiro (2005)')),
      ('par', 'Demolidor: Redenção', '2005', r(MV + 'Demolidor - Redenção')),
      ('par', 'Demolidor: Jack Batalhador Murdock', '2007 · o pai de Matt', r(MV + 'Demolidor: Jack Batalhador Murdock (2007)')),
      ('main', 'Terra das Sombras', '2010 · Matt possuído pelo Tentáculo', r(MV + 'Terra das Sombras')),
      ('main', 'Demolidor (2011)', 'Mark Waid', r(MV + 'Demolidor (2011-2014)')),
      ('main', 'Demolidor (2014)', 'Mark Waid em São Francisco', r(MV + 'Demolidor (2014-2015)')),
      ('main', 'Demolidor (2015)', 'Charles Soule', r(MV + 'Demolidor (2015-2018)')),
      ('main', 'Demolidor (2019)', 'Chip Zdarsky', r(MV + 'Demolidor (2019-2021)')),
      ('pre', 'O Reinado do Demônio', '2021-22', None),
      ('main', 'Demolidor (2022)', 'Zdarsky, parte 2', r(MV + 'Demolidor (2022-2023)')),
      ('par', 'Demolidor: A Mulher Sem Medo (2022)', 'Elektra, junto com Zdarsky', r(MV + 'Demolidor - A Mulher Sem Medo (2022)')),
      ('main', 'Demolidor (2023)', 'Saladin Ahmed', r(MV + 'Demolidor (2023-2025)')),
      ('tie', 'Demolidor: Guerra de Gangues', '2023-24', r(MV + 'Demolidor - Guerra de Gangues (2023)')),
      ('par', 'Demolidor: A Mulher Sem Medo (2024)', '', r(MV + 'Demolidor - A Mulher Sem Medo (2024)')),
      ('main', 'Demolidor (2026)', '', r(MV + 'Demolidor (2026)')),
      ('par', 'Demolidor 2099', 'futuro alternativo', r(MV + 'Demolidor (2099)'))])

saga('cavaleiro-lua', 'mv-herois', 'Cavaleiro da Lua: ordem de leitura', 'Moon Knight reading order', 1980,
     'Marc Spector e Khonshu do começo até 2026. Na fase de Jed MacKay, depois da morte de Marc no #30, vem A Vingança do Cavaleiro da Lua.',
     [('main', 'Cavaleiro da Lua (1980)', 'Doug Moench e Bill Sienkiewicz', r(MV + 'Cavaleiro da Lua (1980)')),
      ('main', 'Punhos de Khonshu (1985)', '#1-6', r(MV + 'Cavaleiro da Lua: Punhos de Khonshu (1985)')),
      ('main', 'Cavaleiro da Lua (1998)', '#1-4', r(MV + 'Cavaleiro da Lua (1998)')),
      ('main', 'Cavaleiro da Lua (1999)', '#1-4', r(MV + 'Cavaleiro da Lua (1999)')),
      ('main', 'Cavaleiro da Lua (2006)', 'Charlie Huston', r(MV + 'Cavaleiro da Lua (2006)')),
      ('main', 'A Vingança do Cavaleiro da Lua (2009)', '#1-10', r(MV + 'A Vingança do Cavaleiro da Lua (2009)')),
      ('main', 'Cavaleiro da Lua (2011)', 'Bendis e Maleev', r(MV + 'Cavaleiro da Lua (2011)')),
      ('main', 'Cavaleiro da Lua (2014)', 'Warren Ellis e outros', r(MV + 'Cavaleiro da Lua (2014)')),
      ('main', 'Cavaleiro da Lua (2016)', 'Jeff Lemire', r(MV + 'Cavaleiro da Lua (2016)')),
      ('main', 'Cavaleiro da Lua (2021)', '#1-30 · Jed MacKay', r(MV + 'Cavaleiro da Lua (2021)')),
      ('par', 'Cavaleiro da Lua: Preto, Branco e Sangue', '2022 · antologia', r(MV + 'Cavaleiro da Lua - Preto, Branco e Sangue')),
      ('par', 'Cavaleiro da Lua: Cidade dos Mortos', '2023', r(MV + 'Cavaleiro da Lua - Cidade dos Mortos (2023)')),
      ('main', 'A Vingança do Cavaleiro da Lua (2024)', '#1-9 · depois da morte de Marc', r(MV + 'A Vingança do Cavaleiro da Lua (2024)')),
      ('main', 'Cavaleiro da Lua: Punho de Khonshu (2024)', 'Marc volta', r(MV + 'Cavaleiro da Lua: Punhos de Khonshu (2024)')),
      ('par', 'As Fases do Cavaleiro da Lua', '2024', r(MV + 'As Fases do Cavaleiro da Lua (2024)')),
      ('main', 'Marc Spector: Cavaleiro da Lua (2026)', '', r(MV + 'Cavaleiro da Lua (2026)'))])

saga('cosmico', 'mv-herois', 'Guardiões da Galáxia e o lado cósmico', 'Cosmic Marvel', 2007,
     'Depois de Aniquilação, Peter Quill monta os Guardiões modernos. Ordem das fases dos Guardiões e do Senhor das Estrelas.',
     [('pre', 'Aniquilação', '2006', None),
      ('pre', 'Aniquilação: Conquista · Senhor das Estrelas', '2007 · #1-4', r(MV + 'Senhor Das Estrelas', n='^2007')),
      ('main', 'Guardiões da Galáxia (2008)', 'Abnett e Lanning', r(MV + 'Guardiões da Galáxia', n='^2008')),
      ('pos', 'Guerra dos Reis · O Imperativo Thanos', '2009-10', None),
      ('main', 'Guardiões da Galáxia (2013)', 'Brian Michael Bendis', r(MV + 'Guardiões da Galáxia', n='^2013')),
      ('par', 'Senhor das Estrelas (2014)', '', r(MV + 'Senhor Das Estrelas', n='^2014')),
      ('main', 'Guardiões da Galáxia (2015)', '', r(MV + 'Guardiões da Galáxia', n='^2015')),
      ('par', 'Senhor das Estrelas (2015)', '', r(MV + 'Senhor Das Estrelas', n='^2015')),
      ('main', 'Guardiões da Galáxia (2017)', 'Gerry Duggan', r(MV + 'Guardiões da Galáxia', n='^2017')),
      ('main', 'Guardiões da Galáxia (2019)', 'Donny Cates', r(MV + 'Guardiões da Galáxia', n='^2019')),
      ('main', 'Guardiões da Galáxia (2020)', 'Al Ewing', r(MV + 'Guardiões da Galáxia', n='^2020')),
      ('main', 'Guardiões da Galáxia (2023)', 'Collin Kelly e Jackson Lanzing', r(MV + 'Guardiões da Galáxia', n='^2023')),
      ('par', 'Thanos (2019)', 'Tini Howard', r(MV + 'Thanos', n='^2019')),
      ('par', 'Thanos: Um Deus Ouvindo Lá em Cima', '2014 · #1-4', r(MV + 'Thanos', n='^um deus')),
      ('par', 'Thanos: Legado', '2018 · especial', r(MV + 'Thanos', n='^legado')),
      ('par', 'Thanos: Registros Mortais', '2022 · especial', r(MV + 'Thanos', n='^registros'))])

saga('thor', 'mv-herois', 'Thor: ordem de leitura', 'Thor reading order', 1966,
     'As fases do Thor na ordem: Stan Lee e Jack Kirby, J. Michael Straczynski, Matt Fraction, Jason Aaron e Donny Cates.',
     [('main', 'Thor clássico', '#127-139 (1966-67) · Stan Lee e Jack Kirby', r(MV + 'Thor', n='^volume 01')),
      ('par', 'Vingadores Origens: Thor', '2012 · recontando a origem', r(MV + 'Thor', n='vingadores origens')),
      ('main', 'Thor: O Renascer dos Deuses', '2007 · J. Michael Straczynski, Thor volta e reergue Asgard', r(MV + 'Thor', n='^o renascer')),
      ('main', 'Thor: Em Nome do Pai', '2008-09 · Straczynski, continuação', r(MV + 'Thor', n='^em nome do pai')),
      ('par', 'Era do Trovão', '2008', r(MV + 'Thor', n='era do trov')),
      ('par', 'Thor: Por Asgard', '2010 · #1-6, fora da cronologia', r(MV + 'Thor', n='^por asgard')),
      ('par', 'Ultimate Comics Thor', '2010 · #1-4, Jonathan Hickman (Universo Ultimate)', r(MV + 'Thor', n='^ultimate comics')),
      ('main', 'O Poderoso Thor (2011)', 'Matt Fraction', r(MV + 'Thor', n='poderoso thor')),
      ('par', 'Thor: Céus e Terra · Homem de Ferro e Thor', '2011', r(MV + 'Thor', n='c[eé]us e terra|homem de ferro e thor')),
      ('main', 'Thor: Deus do Trovão (2013)', 'Jason Aaron · Gorr, o Carniceiro dos Deuses', r(MV + 'Thor', n='deus do trov')),
      ('pos', 'Thor (2014) e O Poderoso Thor (2015)', 'Jane Foster como Thor', None),
      ('main', 'Thor (2018)', 'Jason Aaron, até a Guerra dos Reinos', r(MV + 'Thor', n='^2018')),
      ('main', 'Rei Thor', '2019 · #1-4, o fim da fase de Jason Aaron', r(MV + 'Thor', n='^2019')),
      ('main', 'Thor (2020)', 'Donny Cates', r(MV + 'Thor', n='^2020'))])

saga('hulk', 'mv-herois', 'Hulk moderno', 'Immortal Hulk and after', 2018,
     'O Imortal Hulk de Al Ewing transformou o Hulk em terror. Infernal Hulk continua o lado sombrio.',
     [('pre', 'Hulk: Cinza', '2003 · Loeb e Sale, o começo do Hulk', r(MV + 'Hulk: Cinza (2003)')),
      ('main', 'Imortal Hulk', '2018-21 · Al Ewing', r(MV + 'Imortal Hulk')),
      ('main', 'Infernal Hulk', '2025 · Phillip Kennedy Johnson', r(MV + 'Infernal Hulk (2025)')),
      ('par', 'Marcha para a Guerra Hulk', '2026 · vs. Wolverine, Homem-Aranha e Quarteto Fantástico; depois de Infernal Hulk #10', r(MV + 'Infernal Hulk - Guerra Hulk (2025)'))])

# ───────────────────────── outras editoras ─────────────────────────
saga('invencivel', 'outros', 'Invencível', 'Invincible', 2003,
     'Mark Grayson descobre que o pai, Omni-Man, não veio à Terra para protegê-la. A série tem 144 edições; os spin-offs estão no ponto em que encaixam.',
     [('main', 'Invencível #1-144', '2003-18 · Robert Kirkman', [r('Image/Invencível (coleção completa)', 0, 144, n='^(?!extras)'), r('Image/Invencível (2003)')], True),
      ('par', 'Invencível Apresenta: Atom Eve', '2007 · a origem da Eve', [r('Image/Invencível Apresenta: Atom Eve (2007)'), r('Image/Invencível (coleção completa)', n='^extras - atom eve - ')], True),
      ('par', 'Invencível Apresenta: Atom Eve e Rex Splode', '2009', [r('Image/Invencível Apresenta: Rex Splode e Atom Eve (2009)'), r('Image/Invencível (coleção completa)', n='^extras - atom eve & rex')], True),
      ('par', 'Science Dog', '2010 · especial', r('Image/Invencível (coleção completa)', n='^extras - science dog')),
      ('par', 'Guardiões do Globo', '2010-11 · #1-6', r('Image/Invencível - Guardiões do Globo (2010)')),
      ('par', 'O Pacto', '2005 · #1-4 · Invencível, Firebreather, ShadowHawk e Zephyr', r('Image/O Pacto (2005)')),
      ('pos', 'Battle Beast', '2026', r('Image/Invencível - Battle Beast (2026)'))])

saga('kickass', 'outros', 'Kick-Ass e Hit-Girl', 'Kick-Ass', 2008,
     'Mark Millar e John Romita Jr. A minissérie da Hit-Girl acontece entre Kick-Ass 1 e Kick-Ass 2.',
     [('main', 'Kick-Ass', '#1-8', r('Icon/Kick-Ass 1 (2007)')),
      ('main', 'Hit-Girl', '#1-5 · entre o 1 e o 2', r('Icon/Hit-Girl (2012)')),
      ('main', 'Kick-Ass 2', '#1-7', r('Icon/Kick-Ass 2 (2010)')),
      ('pos', 'Kick-Ass 3', '', None)])

saga('tmnt', 'outros', 'Tartarugas Ninja (IDW)', 'TMNT', 2011,
     'A fase da IDW de Kevin Eastman e Tom Waltz, e O Último Ronin, o futuro sombrio das tartarugas.',
     [('main', 'Tartarugas Ninja (2011)', '#1-50', r('IDW/Tartarugas Ninjas (2011)')),
      ('par', 'Especiais', 'Prelúdio para Vingança e outros', r('IDW/Tartarugas Ninjas - Especiais')),
      ('main', 'O Último Ronin', '2020-22 · #1-5', r('IDW/O Último Ronin - Anos Perdidos', n='de 05')),
      ('pos', 'O Último Ronin: Anos Perdidos', '2023 · prequência', r('IDW/O Último Ronin - Anos Perdidos', n='anos perdidos')),
      ('par', 'Tartarugas Ninja: Nexo de Batalha', '2026', r('IDW/Tartarugas Ninjas - Nexo de Batalha (2026)'))])

saga('transformers', 'outros', 'Transformers', 'Transformers', 2002,
     'A Guerra Interior mostra Cybertron antes da Terra; A Era das Trevas é a continuação. Transformers (2019) e Transformers (2023) são outras continuidades.',
     [('main', 'A Guerra Interior', '2002 · #0-6', r('IDW/Transformers - A Guerra Interior (2002)')),
      ('main', 'A Era das Trevas', '2003 · continuação', r('IDW/Transformers - A Era das Trevas (2003)')),
      ('par', 'Transformers (2019)', 'outra continuidade · Brian Ruckley', r('IDW/Transformers (2019)')),
      ('par', 'Transformers (2023)', 'Energon Universe (Skybound) · Daniel Warren Johnson', r('Image/Transformers (2023)'))])

saga('alien-predador', 'outros', 'Alien e Predador', 'Alien · Predator · AvP', 1979,
     'Os quadrinhos das duas franquias e os encontros entre elas, em ordem de publicação.',
     [('main', 'Alien: A História Ilustrada', '1979', r('Dark Horse Comics/Alien – A História Ilustrada (1979)')),
      ('main', 'Aliens', '1988 · Mark Verheiden', r('Dark Horse Comics/Aliens (1988)')),
      ('main', 'Predador: Selva de Pedra', '1989', r('Dark Horse Comics/Predador (1989)')),
      ('main', 'Alien vs. Predador: Três Mundos em Guerra', '2010', r('Dark Horse Comics/Alien vs. Predador – Três Mundos em Guerra (2010)')),
      ('main', 'Predador: Vida e Morte', '2016 · parte do crossover Vida e Morte', r('Dark Horse Comics/Predador – Vida e Morte (2016)')),
      ('pos', 'Predador: Sanguinário', '2026 · Marvel', r(MV + 'Predador - Sanguinário (2026)')),
      ('pos', 'Predador vs. Planeta dos Macacos', '2026 · Marvel', r(MV + 'Predador Vs Planeta dos Macacos (2026)'))])

saga('power-rangers', 'outros', 'Power Rangers (BOOM!)', 'Power Rangers', 2017,
     'Go Go Power Rangers se passa nos primeiros dias da equipe, ao lado de Mighty Morphin. Prime e Sem Limites são as fases novas.',
     [('par', 'Mighty Morphin Power Rangers', '2016-', None),
      ('main', "Saban's Go Go Power Rangers", '2017 · o começo da equipe', r('BOOM!/Power Rangers/[2017] Saban\'s Go Go Power Rangers')),
      ('main', 'Power Rangers Prime', '2024-25', r('BOOM!/Power Rangers/[2024] Power Rangers Prime')),
      ('main', 'Power Rangers: Sem Limites', '2026', r('BOOM!/Power Rangers/[2026] Power Rangers: Sem limites'))])

# ───────────────────────── Marvel · personagens ─────────────────────────
saga('jovens-vingadores', 'mv-personagens', 'Jovens Vingadores', 'Young Avengers', 2005,
     'Os adolescentes de Allan Heinberg e Jim Cheung, depois a fase pop de Kieron Gillen e Jamie McKelvie. Os especiais e tie-ins estão onde acontecem.',
     [('main', 'Jovens Vingadores #1-12', '2005-06 · Allan Heinberg e Jim Cheung', r(MV + 'Jovens Vingadores', n='^jovens vingadores #1 ')),
      ('tie', 'Jovens Vingadores e Fugitivos: Guerra Civil', '2006 · #1-4', r(MV + 'Jovens Vingadores', n='fugitivos . guerra civil')),
      ('par', 'Jovens Vingadores Apresentam', '2008 · #1-6, um herói por edição', r(MV + 'Jovens Vingadores', n='^jovens vingadores apresentam')),
      ('tie', 'Jovens Vingadores e Fugitivos: Invasão Secreta', '2008', r(MV + 'Jovens Vingadores', n='fugitivos . invas')),
      ('tie', 'Reinado Sombrio: Jovens Vingadores', '2009 · #1-5', r(MV + 'Jovens Vingadores', n='^reinado sombrio')),
      ('tie', 'O Cerco: Jovens Vingadores', '2010', r(MV + 'Jovens Vingadores', n='^o cerco')),
      ('main', 'Vingadores: A Cruzada das Crianças', '2010-12 · #1-9, Wanda e Wiccano', None),
      ('main', 'Jovens Vingadores (2013)', '#1-15 · Kieron Gillen e Jamie McKelvie', r(MV + 'Jovens Vingadores', n='^jovens vingadores #2 '))],
     junto=['reinado-sombrio'])

saga('loki', 'mv-personagens', 'Loki: ordem de leitura', 'Loki reading order', 2004,
     'O deus da trapaça em quatro fases: a minissérie em que ele toma Asgard, a infância contada por Robert Rodi, o Agente de Asgard de Al Ewing e a campanha para presidente.',
     [('main', 'Loki (2004)', '#1-4 · Robert Rodi e Esad Ribic, Loki governa Asgard (Thor & Loki: Irmãos de Sangue)', r(MV + 'Loki', n='^2004')),
      ('main', 'Thor: As Provações de Loki (2010)', '#1-4 · Rodi, a juventude de Loki', r(MV + 'Loki', n='^2010')),
      ('pre', 'Cerco: Loki · Jornada ao Mistério', '2010-12 · Kid Loki, fora do acervo', None),
      ('pre', 'Jovens Vingadores (2013)', 'Kid Loki vira o Loki adolescente', r(MV + 'Jovens Vingadores', n='^jovens vingadores #2 ')),
      ('main', 'Loki: Agente de Asgard (2014)', '#1-17 · Al Ewing', r(MV + 'Loki', n='^2014')),
      ('main', 'Vote Loki', '2016 · #1-4', r(MV + 'Loki', n='^vote loki')),
      ('par', 'Crocodiloki', 'Infinity Comics, para ler a qualquer hora', r(MV + 'Loki', n='^crocodiloki'))],
     antes=['thor'])

saga('surfista', 'mv-personagens', 'Surfista Prateado', 'Silver Surfer', 1968,
     'Norrin Radd, o arauto de Galactus, da série de Stan Lee e John Buscema até a trilogia moderna de Donny Cates e Ron Marz.',
     [('main', 'Surfista Prateado (1968)', '#1-18 · Stan Lee e John Buscema', r(MV + 'Surfista Prateado', n='\\(1968\\)')),
      ('par', 'Surfista Prateado: Parábola', '1988 · Stan Lee e Moebius', r(MV + 'Surfista Prateado', n='parábola|parabola')),
      ('par', 'Galactus: O Devorador', '1999 · Louise Simonson, a era Starlin', r(MV + 'Galactus', n='devorador')),
      ('par', 'Galactus: A Origem', '', r(MV + 'Galactus', n='^a origem')),
      ('par', 'Galacta: Filha de Galactus', '2009', r(MV + 'Galactus', n='galacta')),
      ('main', 'Surfista Prateado: Réquiem', '2007 · #1-4, J. Michael Straczynski, o fim do Surfista', [r(MV + 'Surfista Prateado - Requiem'), r(MV + 'Surfista Prateado', n='requiem')], True),
      ('main', 'Surfista Prateado Negro', '2019 · #1-5, Donny Cates, depois de Knull', r(MV + 'Surfista Prateado', n='negro')),
      ('main', 'Surfista Prateado Renasce', '2022-23 · #1-5, Ron Marz e Ron Lim', r(MV + 'Surfista Prateado', n='renasce')),
      ('main', 'Surfista Prateado: Luz Fantasma', '2023 · continua Renasce', r(MV + 'Surfista Prateado', n='^luz fantasma'))],
     junto=['simbiontes'])

saga('magneto', 'mv-personagens', 'Magneto', 'Magneto', 2000,
     'O Mestre do Magnetismo sozinho: a infância em Auschwitz, a vida de vilão e a fase de anti-herói de Cullen Bunn.',
     [('main', 'Magneto: Testamento', '2008 · #1-5, a infância de Max Eisenhardt (no acervo está como 2010)', r(MV + 'Magneto', n='^2010')),
      ('main', 'Magneto: Sedução Sombria', '2000 · #1-4', r(MV + 'Magneto', n='^2000')),
      ('main', 'Magneto: Não Sou Herói', '2012 · #1-4', r(MV + 'Magneto', n='^2011')),
      ('main', 'Magneto (2014)', '#1-21 · Cullen Bunn', r(MV + 'Magneto', n='^2014')),
      ('pos', 'X-Men: O Julgamento de Magneto', '2021 · era Krakoa', r(MV + 'X-Men - O Julgamento de Magneto (2022)')),
      ('pos', 'X-Men: A Ressurreição de Magneto', '2024', r(MV + 'X-Men - A Ressurreição de Magneto'))],
     antes=['xmen-classicos'], depois=['krakoa'])

saga('visao', 'mv-personagens', 'Visão', 'Vision', 1989,
     'O androide dos Vingadores: a reconstrução por John Byrne, a minissérie de 2002 e a obra-prima de Tom King, em que o Visão tenta ter uma família.',
     [('pre', 'Vingadores Origens: Visão', '2013', r(MV + 'Visão', n='vingadores origens')),
      ('par', 'Visão e Feiticeira Escarlate: Um Ano na Vida', '1985 · #1-12', None),
      ('main', 'A Busca pelo Visão', '1989 · Vingadores da Costa Oeste #42-50, John Byrne', r(MV + 'Visão', n='busca pelo vis')),
      ('main', 'Visão (1994)', '#1-4 · Bob Harras', r(MV + 'Visão', n='^1994')),
      ('main', 'Visão: Ontem e Amanhã (2002)', '#1-4 · Avengers Icons, Geoff Johns e Ivan Reis', r(MV + 'Visão', n='^2001')),
      ('main', 'Visão (2015)', '#1-12 · Tom King e Gabriel Hernandez Walta', r(MV + 'Visão', n='^2015'))])

saga('dracula', 'mv-personagens', 'A Tumba de Drácula', 'The Tomb of Dracula', 1972,
     'Marv Wolfman e Gene Colan, 70 edições: Drácula contra Quincy Harker, Rachel van Helsing, Frank Drake e Blade, que estreia no #10.',
     [('main', 'A Tumba de Drácula #1-9', '1972-73', r(MV + 'Drácula', 1, 9)),
      ('main', 'A Tumba de Drácula #10-30', 'Blade aparece no #10', r(MV + 'Drácula', 10, 30)),
      ('main', 'A Tumba de Drácula #31-50', '', r(MV + 'Drácula', 31, 50)),
      ('main', 'A Tumba de Drácula #51-70', 'até o fim, 1979', r(MV + 'Drácula', 51, 70))])

saga('motoqueiro', 'mv-personagens', 'Motoqueiro Fantasma', 'Ghost Rider', 2006,
     'Johnny Blaze de volta do Inferno com Daniel Way, e a fase de Benjamin Percy em 2022.',
     [('main', 'Motoqueiro Fantasma (2006)', '#1-35 · Daniel Way, depois Jason Aaron', r(MV + 'Motoqueiro Fantasma (2006)')),
      ('main', 'Motoqueiro Fantasma (2022)', 'Benjamin Percy', r(MV + 'Motoqueiro Fantasma (2022)')),
      ('par', 'Espíritos da Vingança', '2017-18 · #1-5 e Domadora Espiritual (Spirit Rider)', r(MV + 'Espiritos da Vingança'))])

# ───────────────────────── DC · Titãs e Asa Noturna ─────────────────────────
saga('titas', 'dc-equipes', 'Titãs', 'Titans', 2008,
     'Os Titãs originais reunidos por Judd Winick em 2008, a fase de Tom Taylor com Asa Noturna na liderança e os Jovens Titãs de 2026.',
     [('main', 'Titãs (2008)', '#1-38 e anual · Judd Winick (Velhos Amigos, Confinamento)', r(DC + 'Titãs/Titãs (2008)')),
      ('par', 'Novos Titãs: Games', '2011 · Wolfman e Pérez, graphic novel', r(DC + 'Titãs/Titãs (2023)', n='games')),
      ('main', 'Titãs (2023)', 'Tom Taylor · Mundo Fera, Amanhecer DC', [r(DC + 'Titãs/Titãs (2023)', n='^ttns'), r(DC + 'Titãs/Titãs (2023)')], True),
      ('main', 'Jovens Titãs (2026)', '', r(DC + 'Titãs/Jovens Titãs (2026)'))],
     junto=['asa-noturna'])

saga('asa-noturna', 'dc-equipes', 'Asa Noturna', 'Nightwing', 1995,
     'Dick Grayson depois de Robin: a minissérie de 1995, a série de Chuck Dixon em Blüdhaven, Os Novos 52 e a fase do Renascimento até Tom Taylor.',
     [('main', 'Asa Noturna (1995)', 'minissérie #1-4, abre o Asa Noturna vol. 1: Blüdhaven', r(DC + 'Asa Noturna/Asa Noturna (1995)')),
      ('par', 'Asa Noturna: O Retorno de Alfred', '1996', r(DC + 'Asa Noturna/Asa Noturna: O Retorno de Alfred (1996)')),
      ('main', 'Asa Noturna (1996)', 'Chuck Dixon · Blüdhaven', r(DC + 'Asa Noturna/Asa Noturna (1996)')),
      ('main', 'Asa Noturna (Os Novos 52)', '2011-14 · #0-30', r(N52 + 'Asa Noturna')),
      ('main', 'Asa Noturna (2016)', 'Renascimento, depois Tom Taylor', r(DC + 'Asa Noturna/Asa Noturna (2016 - Atualmente)'))],
     junto=['titas'], antes=['batman-classicos'])

# ───────────────────────── Vertigo ─────────────────────────
SDM = 'Vertigo/Sandman (1989)'
saga('sandman', 'vertigo', 'Sandman', 'The Sandman', 1989,
     'Neil Gaiman, 75 edições. Cada arco é um encadernado; Fábulas e Reflexões junta as edições soltas. Leia na ordem dos números.',
     [('pre', 'Sandman: Prelúdio', '2013-15 · Overture, o que veio antes do #1', None),
      ('main', 'Prelúdios e Noturnos', '#1-8 · Morpheus escapa da prisão', r(SDM, 1, 8)),
      ('main', 'A Casa de Bonecas', '#9-16 · o vórtice e o Coríntio', r(SDM, 9, 16)),
      ('main', 'Terra dos Sonhos', '#17-20 · contos, inclui Sonho de Mil Gatos', r(SDM, 17, 20)),
      ('main', 'Estação das Brumas', '#21-28 · a chave do Inferno', r(SDM, 21, 28)),
      ('par', 'Fábulas e Reflexões (parte 1)', '#29-31 · histórias soltas (o encadernado junta #29-31, 38-40, 50 e o Especial)', r(SDM, 29, 31)),
      ('main', 'Um Jogo de Você', '#32-37 · Barbie e a Terra de Sonhos dela', r(SDM, 32, 37)),
      ('par', 'Fábulas e Reflexões (parte 2)', '#38-40', r(SDM, 38, 40)),
      ('main', 'Vidas Breves', '#41-49 · Delírio procura Destruição', r(SDM, 41, 49)),
      ('par', 'Fábulas e Reflexões: Ramadã', '#50', r(SDM, 50, 50)),
      ('main', 'Fim dos Mundos', '#51-56 · histórias numa estalagem', r(SDM, 51, 56)),
      ('main', 'Entes Queridos', '#57-69 · as Fúrias', r(SDM, 57, 69)),
      ('main', 'Despertar (The Wake)', '#70-75 · o velório e os epílogos', r(SDM, 70, 75)),
      ('pos', 'Sandman: Noites sem Fim', '2003 · uma história de cada Perpétuo', None)])

HB = 'Vertigo/Hellblazer (1988)'
saga('hellblazer', 'vertigo', 'Hellblazer: John Constantine', 'Hellblazer', 1988,
     'A série mais longa da Vertigo, 300 edições, em fases de cada roteirista. Depois veio o Constantine dos Novos 52.',
     [('main', 'Jamie Delano', '#1-40 · 1988-91 (Morrison #25-26, Gaiman #27)', r(HB, 1, 40)),
      ('main', 'Garth Ennis', '#41-83 · Hábitos Perigosos, o câncer de John', r(HB, 41, 83)),
      ('main', 'Eddie Campbell', '#84-88 (#84 é do Delano)', r(HB, 84, 88)),
      ('main', 'Paul Jenkins', '#89-128', r(HB, 89, 128)),
      ('main', 'Garth Ennis volta', '#129-133 · Filho do Homem', r(HB, 129, 133)),
      ('main', 'Warren Ellis', '#134-143 · Assombrado', r(HB, 134, 143)),
      ('main', 'Darko Macan', '#144-145', r(HB, 144, 145)),
      ('main', 'Brian Azzarello', '#146-174 · Constantine preso nos EUA', r(HB, 146, 174)),
      ('main', 'Mike Carey', '#175-215', r(HB, 175, 215)),
      ('main', 'Denise Mina', '#216-228', r(HB, 216, 228)),
      ('main', 'Andy Diggle', '#229-249', r(HB, 229, 249)),
      ('main', 'Peter Milligan', '#250-300 · o fim', r(HB, 250, 300)),
      ('pos', 'Constantine (Os Novos 52)', '2013', r(N52 + 'Constantine')),
      ('pos', 'Constantine: O Hellblazer', '2015', r(N52 + 'Constantine O Hellblazer')),
      ('par', 'John Constantine: A Brigada dos Encapotados', '', r(DC + 'John Constantine - A Brigada dos Encapotados'))])

# ───────────────────────── Marvel · mais personagens (pastas sem saga, conferidas nos guias) ─────────────────────────
saga('justiceiro', 'mv-personagens', 'Justiceiro: ordem de leitura', 'Punisher reading order', 1986,
     'Frank Castle: a minissérie de Steven Grant e Mike Zeck, a volta pelo Garth Ennis no selo Marvel Knights e as fases de 2025-26.',
     [('main', 'Justiceiro (1986)', '#1-5 · Steven Grant e Mike Zeck', r(MV + 'Justiceiro (1986)')),
      ('main', 'Justiceiro: Bem-vindo de Volta, Frank', '2000-01 · #1-12, Garth Ennis e Steve Dillon', r(MV + 'Justiceiro (2000)')),
      ('pos', 'Justiceiro MAX', '2004-08 · Ennis, fora do acervo', None),
      ('main', 'Justiceiro (2025)', '', r(MV + 'Justiceiro (2025)')),
      ('main', 'Justiceiro (2026)', '', r(MV + 'Justiceiro (2026)'))])

saga('shang-chi', 'mv-personagens', 'Shang-Chi: ordem de leitura', 'Shang-Chi reading order', 1973,
     'O Mestre do Kung Fu até a fase de Gene Luen Yang, em que Shang-Chi herda a Sociedade dos Cinco Armas e depois os Dez Anéis.',
     [('main', 'Mestre do Kung Fu', 'as histórias clássicas', r(MV + 'Shang-Chi', n='^mestre do kung')),
      ('par', 'Quem Protege Meu Sono?', '', r(MV + 'Shang-Chi', n='^quem protege')),
      ('main', 'Shang-Chi (2020)', '#1-5 · Gene Luen Yang, fora do acervo', None),
      ('par', 'A Lenda de Shang-Chi', '2021 · especial', r(MV + 'Shang-Chi', n='^a lenda')),
      ('main', 'Shang-Chi (2021)', '#1-12 · Yang, Shang-Chi lidera os Cinco Armas', r(MV + 'Shang-Chi', n='\\(2021\\)')),
      ('main', 'Shang-Chi e os Dez Anéis', '2022 · #1-6', r(MV + 'Shang-Chi', n='dez an'))])

saga('estranho', 'mv-personagens', 'Doutor Estranho e o Colégio Estranho', 'Doctor Strange · Strange Academy', 2020,
     'A escola de magia do Estranho e a fase de Jed MacKay depois da Morte do Doutor Estranho.',
     [('main', 'Colégio Estranho', '2020-22 · #1-18, Skottie Young', r(MV + 'Colégio Estranho (2020)')),
      ('pre', 'A Morte do Doutor Estranho', '2021-22 · fora do acervo', None),
      ('main', 'Doutor Estranho (2023)', '#1-18 · Jed MacKay, Stephen volta com Clea', r(MV + 'Doutor Estranho (2023)'))])

saga('sentinela', 'mv-personagens', 'Sentinela', 'The Sentry', 2000,
     'O herói esquecido de Paul Jenkins e Jae Lee, que volta nos Novos Vingadores e vira peça do Reinado Sombrio.',
     [('main', 'Sentinela (2000)', '#1-5 · Jenkins e Jae Lee', None),
      ('main', 'Sentinela (2005)', '#1-8 · Jenkins e John Romita Jr., depois dos Novos Vingadores', r(MV + 'Sentinela')),
      ('pos', 'Reinado Sombrio e Cerco', 'Sentinela nos Vingadores Sombrios', None)],
     junto=['reinado-sombrio'])

saga('esquadrao', 'mv-personagens', 'Esquadrão Supremo', 'Squadron Supreme', 2003,
     'A Liga da Justiça da Marvel. A versão adulta de J. Michael Straczynski (Poder Supremo) e o Esquadrão depois das Guerras Secretas.',
     [('pre', 'Poder Supremo', '2003-05 · #1-18, Straczynski, fora do acervo', None),
      ('main', 'Esquadrão Supremo (2006)', '#1-7 · continua Poder Supremo', r(MV + 'Esquadrão Supremo', n='^2006')),
      ('main', 'Esquadrão Supremo (2008)', 'Howard Chaykin', r(MV + 'Esquadrão Supremo', n='^2008')),
      ('main', 'Esquadrão Supremo (2016)', '#1-15 · James Robinson, depois das Guerras Secretas', r(MV + 'Esquadrão Supremo', n='^2016'))],
     antes=['guerras-secretas'])

saga('inumanos', 'mv-personagens', 'Inumanos', 'Inhumans', 1998,
     'Raio Negro e a família real de Attilan na maxissérie de Paul Jenkins e Jae Lee, a base da Guerra Silenciosa.',
     [('main', 'Inumanos (1998)', '#1-12 · Jenkins e Jae Lee', r(MV + 'Inumanos (1998)')),
      ('pos', 'Guerra Silenciosa', '2007', r(MV + 'Guerra Silenciosa (2007)'))],
     depois=['reinado-sombrio'])

# ───────────────────────── DC · clássicos e personagens ─────────────────────────
saga('liga-classica', 'dc-classicos', 'Liga da Justiça: origens', 'Justice League origins', 1960,
     'A estreia da Liga em 1960, as Origens Secretas e a Liga Sem Limites de Mark Waid, em ordem de publicação.',
     [('main', 'Liga da Justiça da América (1960)', '#1-3 · Gardner Fox e Mike Sekowsky', r(DC + 'Liga da Justiça/LJA Volume 1 (1960)')),
      ('par', 'Origens Secretas (1961)', 'especial gigante', r(DC + 'Origens Secretas/Origens Secretas (1961)')),
      ('par', 'LJA: Origens Secretas', '2002 · Paul Dini e Alex Ross', r(DC + 'Origens Secretas/LJA: Origens Secretas (2002)')),
      ('par', 'Origens Secretas (2014)', 'Os Novos 52', r(DC + 'Origens Secretas/Origens Secretas (2014)')),
      ('main', 'Liga da Justiça Sem Limites (2025)', 'Mark Waid, Tudo ou Nada', r(DC + 'Liga da Justiça/Liga da Justiça Sem Limites (2025)'))],
     depois=['tudo-ou-nada'])

saga('quarto-mundo', 'dc-classicos', 'Quarto Mundo', 'Jack Kirby\'s Fourth World', 1971,
     'Os Novos Deuses de Jack Kirby: Nova Gênese contra Apokolips de Darkseid. Senhor Milagre é parte do Quarto Mundo original, e Novos Deuses (2025) é a fase de Ram V.',
     [('main', 'Senhor Milagre (1971)', 'Jack Kirby', r(DC + 'Senhor Milagre (1971)')),
      ('pre', 'Novos Deuses (1971) · Povo da Eternidade', 'Kirby, fora do acervo', None),
      ('pos', 'Senhor Milagre (2017)', 'Tom King, fora do acervo', None),
      ('main', 'Novos Deuses (2025)', 'Ram V e Evan Cagle', r(DC + 'Novos Deuses (2025)'))])

saga('milestone', 'dc-classicos', 'Milestone: Ícone e Super Choque', 'Milestone Comics', 1993,
     'O selo Milestone, de Dwayne McDuffie: Ícone e Rocket, e Super Choque, que depois entra no Universo DC.',
     [('main', 'Ícone (1993)', '#1-27 · McDuffie e M.D. Bright', r(DC + 'Ícone (1993)')),
      ('main', 'Super Choque: Renascimento do Cool', '2001 · #1-4', r(DC + 'Super Choque (2001)')),
      ('pos', 'Batman do Futuro/Superchoque', '2025-26', r(DC + 'Batman/Batman do Futuro - Batman-Superchoque (2026)'))])

saga('arlequina', 'dc-classicos', 'Arlequina e Hera Venenosa', 'Harley Quinn · Poison Ivy', 2000,
     'A Arlequina da primeira série solo à fase atual, com Harleen (a origem recontada) e a série da Hera.',
     [('main', 'Arlequina (2000)', 'Karl Kesel e Terry Dodson', r(DC + 'Arlequina/Arlequina Vol.1 (2000)')),
      ('main', 'Arlequina (Os Novos 52)', '2014 · Conner e Palmiotti', r(N52 + 'Arlequina')),
      ('par', 'Harleen', '2019 · #1-3, Stjepan Šejić, a origem', r(DC + 'Arlequina/Harleen (2019)')),
      ('main', 'Arlequina (2021)', 'Stephanie Phillips', r(DC + 'Arlequina/Arlequina Vol.4 (2021-Atual)')),
      ('par', 'Hera Venenosa (2022)', 'G. Willow Wilson', r(DC + 'Hera Venenosa (2022)'))])

saga('arqueiro', 'dc-classicos', 'Arqueiro Verde', 'Green Arrow', 1970,
     'Oliver Queen das histórias com o Lanterna Verde até o Dia Mais Claro.',
     [('main', 'Lanterna Verde/Arqueiro Verde', '1970-72 · O\'Neil e Adams', r(DC + 'Lanterna Verde/Lanterna Verde/Arqueiro Verde: Grandes Clássicos')),
      ('main', 'Arqueiro Verde (1983)', '#1-4 · a primeira minissérie solo', r(DC + 'Arqueiro Verde/Arqueiro Verde Vol.1 (1983)')),
      ('main', 'Arqueiro Verde (2010)', '#1-15 · J.T. Krul, tie-in do Dia Mais Claro', r(DC + 'Arqueiro Verde/Arqueiro Verde Vol.4 (2010)')),
      ('par', 'Lanterna Verde/Arqueiro Verde: Melhores do Mundo', '2024 · especial', r(DC + 'Lanterna Verde/Lanterna Verde/Arqueiro Verde: Melhores do Mundo (2024)'))])

saga('charlton', 'dc-classicos', 'Heróis da Charlton e vigilantes dos anos 80', 'Charlton heroes', 1983,
     'Os heróis da Charlton que a DC comprou (Questão, Pacificador) e os vigilantes urbanos dos anos 80. Foram a base de Watchmen.',
     [('main', 'Vigilante (1983)', 'Marv Wolfman', r(DC + 'Vigilante (1983)')),
      ('main', 'Questão (1987)', 'Dennis O\'Neil e Denys Cowan', r(DC + 'Questão (1987)')),
      ('main', 'Pacificador (1988)', '#1-4', r(DC + 'Pacificador/Pacificador (1988)')),
      ('pos', 'Pacificador: Perturbando a Paz', '2022 · especial', r(DC + 'Pacificador/Perturbando a Paz (2022)'))])

saga('next-level', 'dc-hoje', 'DC Next Level', 'DC Next Level', 2026,
     'O segundo ato do Tudo ou Nada, a partir de março de 2026, depois do DC K.O. (DC.com). Lobo, Exterminador e Batwoman abrem a fase; os outros títulos de 2026 do acervo estão como paralelos.',
     [('main', 'Lobo (2026)', 'Skottie Young e Jorge Corona', r(DC + 'Lobo (2026)')),
      ('main', 'Exterminador (2026)', 'Deathstroke, Tony Fleecs', r(DC + 'Exterminador (2026)')),
      ('main', 'Batwoman (2026)', 'Greg Rucka, fora do acervo', None),
      ('par', 'Zatanna (2026)', '', r(DC + 'Zatanna (2026)')),
      ('par', 'A Fúria do Nuclear (2026)', 'Nuclear (Firestorm)', r(DC + 'A Fúria de Nuclear (2026)')),
      ('par', 'Barbara Gordon: Breakout (2026)', '', r(DC + 'Batgirl/Barbara Gordon - Breakout (2026)')),
      ('par', 'Legião dos Super-Heróis (2026)', '', r(DC + 'Legião de Super Heróis (2026)')),
      ('par', 'Patrulha do Destino (2026)', '', r(DC + 'Patrulha do Destino (2026)')),
      ('par', 'Jovens Titãs (2026)', '', r(DC + 'Titãs/Jovens Titãs (2026)')),
      ('par', 'Cara de Barro (2026)', 'Fama Suja', r(DC + 'Cara de Barro (2026)')),
      ('par', 'Batman: Sementes Ruins', '2026', r(DC + 'Batman/Batman: Sementes Ruins (2026)')),
      ('par', 'Batman de Dois Mundos', '2026', r(DC + 'Batman/Batman: Dois Mundos (2026)')),
      ('par', 'Batman: Arcádia', '2025-26', r(DC + 'Batman/Arcádia (2026)')),
      ('par', 'Batman: Arquivos Secretos', 'especiais', r(DC + 'Batman/Batman: Arquivos Secretos')),
      ('par', 'Cavaleiros das Trevas de Aço II', '2026 · Elseworld', r(DC + 'Cavaleiros das Trevas de Aço II'))],
     antes=['dc-ko'])

saga('patrulha', 'vertigo', 'Patrulha do Destino', 'Doom Patrol', 1989,
     'A Patrulha do Destino de Grant Morrison, que virou Vertigo, e a série nova de 2026.',
     [('main', 'Patrulha do Destino de Grant Morrison', '1989-93', r('Vertigo/Patrulha do Destino')),
      ('pos', 'Patrulha do Destino (2026)', 'DC Next Level', r(DC + 'Patrulha do Destino (2026)'))])

saga('preacher', 'vertigo', 'Preacher', 'Preacher', 1995,
     'Garth Ennis e Steve Dillon, 66 edições: o pastor Jesse Custer procura Deus.',
     [('main', 'Preacher', '#1-66 · 1995-2000', r('Vertigo/Preacher (1995)'))])

# ───────────────────────── outras editoras ─────────────────────────
saga('star-wars', 'outros', 'Star Wars: ordem cronológica', 'Star Wars chronology', 2000,
     'Os quadrinhos de Star Wars do acervo na ordem da história da galáxia, não de publicação. Darth Maul e Jedi são do Legends; Legado de Vader é do cânone atual.',
     [('main', 'Star Wars: Darth Maul', '2000 · #1-4, Legends, antes de A Ameaça Fantasma', r(MV + 'Star Wars: Darth Maul (2000)')),
      ('main', 'Star Wars: Jedi', '2003 · Mace Windu, Shaak Ti, Aayla Secura, Conde Dookan, Yoda · Legends, Guerras Clônicas', r(MV + 'Star Wars: Jedi (2003)')),
      ('main', 'Star Wars: O Legado de Vader', '2025 · Charles Soule, Kylo Ren depois de Os Últimos Jedi', r(MV + 'Star Wars: O Legado de Vader')),
      ('main', 'Star Wars: A Queda de Kylo Ren', '2026', r(MV + 'Star Wars: A Queda de Kylo Ren (2026)'))])

saga('spawn', 'outros', 'Universo Spawn', 'Spawn Universe', 1999,
     'O mundo de Todd McFarlane: o guia A Bíblia do Spawn e as séries novas do Universo Spawn.',
     [('pre', 'A Bíblia do Spawn', '1999 · guia dos personagens', r('Image/A Bíblia do Spawn (1999)')),
      ('main', 'Spawn: Rat City', '2024 · um Spawn do futuro', r('Image/Spawn - Rat City (2024)')),
      ('main', 'Spawn: A Idade das Trevas', '2025 · o Spawn medieval', r('Image/Spawn - Idade das Trevas (2025)')),
      ('main', 'Mulher-Spawn', '2026', r('Image/Mulher-Spawn (2026)'))])

saga('hellboy', 'outros', 'Hellboy', 'Hellboy', 1994,
     'Mike Mignola: Sementes da Destruição abre a série. O acervo segue a numeração da edição brasileira.',
     [('main', 'Hellboy: Sementes da Destruição', '1994 · #1-4', r('Dark Horse Comics/Hellboy (1993)', n='sementes')),
      ('main', 'Hellboy', 'edições brasileiras e especial de Natal', r('Dark Horse Comics/Hellboy (1993)', n='^(?!.*sementes)')),
      ('par', 'Hellboy: Apaixonado', '2022', r('Dark Horse Comics/Hellboy – Apaixonado (2022)'))])

HBO = 'Dark Horse Comics/Hellboy e o B.P.D.P. (ordem de leitura)/'
saga('hellboy-ordem', 'outros', 'Hellboy e o B.P.D.P.: ordem de leitura', 'Hellboy Universe reading order', 1994,
     'O Mignolaverso na ordem do acervo: A Profecia Escarlate, os arquivos do B.P.D.P. nos anos 40 e 50, os casos sobrenaturais, Lagosta Johnson, Abe Sapien, a Era dos Sapos, o mundo em ruínas, o Rei Relutante e Hellboy no Inferno.',
     [
      ('main', 'O Despertar do Demônio', 'A Profecia Escarlate', r(HBO + '1 - A Profecia Escarlate/2 - O Despertar do Demônio')),
      ('main', 'O Caixão Acorrentado', 'A Profecia Escarlate', r(HBO + '1 - A Profecia Escarlate/3 - O Caixão Acorrentado')),
      ('main', 'A Mão Direita da Perdição', 'A Profecia Escarlate', r(HBO + '1 - A Profecia Escarlate/4 - A Mão Direita da Perdição')),
      ('main', 'B.P.D.P 1946', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/B.P.D.P 1946')),
      ('main', 'B.P.D.P A Máquina Universal', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/B.P.D.P A Máquina Universal')),
      ('main', 'Hellboy e o B.P.D.P 1952', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P 1952')),
      ('main', 'Hellboy e o B.P.D.P 1953', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P 1953')),
      ('main', 'Hellboy e o B.P.D.P 1957', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P 1957')),
      ('main', 'Hellboy e o B.P.D.P A Longa Noite Na Estação Goloski', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P A Longa Noite Na Estação Goloski')),
      ('main', 'Hellboy e o B.P.D.P A Noite do Ciclope', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P A Noite do Ciclope')),
      ('main', 'Hellboy e o B.P.D.P Clube das Sete Esposas', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P Clube das Sete Esposas')),
      ('main', 'Hellboy e o B.P.D.P Monstro de Vargu', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P Monstro de Vargu')),
      ('main', 'Hellboy e o B.P.D.P O Clube das Lanternas de Prata', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P O Clube das Lanternas de Prata')),
      ('main', 'Hellboy e o B.P.D.P O Retorno de Effie Kolb', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P O Retorno de Effie Kolb')),
      ('main', 'Hellboy e o B.P.D.P O Segredo da Mansão Chesbro', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P O Segredo da Mansão Chesbro')),
      ('main', 'Hellboy e o B.P.D.P Sua Hora Fatal e O Envio', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Hellboy e o B.P.D.P Sua Hora Fatal e O Envio')),
      ('main', 'Ringue da Morte (Hellboy Vs Lagosta Johnson)', 'Arquivos do B.P.D.P', r(HBO + '2 - Arquivos do B.P.D.P/Ringue da Morte (Hellboy Vs Lagosta Johnson)')),
      ('main', 'Máscaras e Monstros', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/1 - Máscaras e Monstros')),
      ('main', 'O Verme Vencedor', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/2 - O Verme Vencedor')),
      ('main', 'Paragens Exóticas', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/3 - Paragens Exóticas')),
      ('main', 'A Capela de Moloch e O Vigarista', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/4 - A Capela de Moloch e O Vigarista')),
      ('main', 'A Feiticeira Troll', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/5 - A Feiticeira Troll')),
      ('main', 'Robô Gigante', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/7 - Robô Gigante')),
      ('main', 'Krampusnacht', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/8 - Krampusnacht')),
      ('main', 'Contos Bizarros', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/9 - Contos Bizarros')),
      ('main', 'Especiais de Inverno', 'Casos Sobrenaturais', r(HBO + '3 - Casos Sobrenaturais/10 - Especiais de Inverno')),
      ('main', 'O Prometeu de Ferro', 'Lagosta Johnson', r(HBO + '4 - Lagosta Johnson/O Prometeu de Ferro')),
      ('main', 'O Afogamento', 'O Abismo de Abe', r(HBO + '5 - O Abismo de Abe/1 - O Afogamento')),
      ('main', 'A Planície Abissal', 'O Abismo de Abe', r(HBO + '5 - O Abismo de Abe/2 - A Planície Abissal')),
      ('main', 'O Diabo Não Brinca', 'O Abismo de Abe', r(HBO + '5 - O Abismo de Abe/3 - O Diabo Não Brinca')),
      ('main', 'O Garoto Fantasma', 'O Abismo de Abe', r(HBO + '5 - O Abismo de Abe/4 - O Garoto Fantasma')),
      ('main', 'Sombrio e Terrível', 'O Abismo de Abe', r(HBO + '5 - O Abismo de Abe/5 - Sombrio e Terrível')),
      ('main', 'Terra Oca', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/1 - Terra Oca')),
      ('main', 'A Alma de Veneza', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/2 - A Alma de Veneza')),
      ('main', 'Águas Escuras', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/3 - Águas Escuras')),
      ('main', 'Praga dos Sapos', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/4 - Praga dos Sapos')),
      ('main', 'O Chama Negra', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/5 - O Chama Negra')),
      ('main', 'A Guerra das Rãs', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/6 - A Guerra das Rãs')),
      ('main', 'O Rei do Medo', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/7 - O Rei do Medo')),
      ('main', 'Trem Noturno', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/8 - Trem Noturno')),
      ('main', 'Tem Algo Debaixo da Minha Cama', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/9 - Tem Algo Debaixo da Minha Cama')),
      ('main', 'Mais Um Dia no Escritório', 'Era dos Sapos', r(HBO + '6 - Era dos Sapos/10 - Mais Um Dia no Escritório')),
      ('main', 'Mundo Novo', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/1 - Mundo Novo')),
      ('main', 'Os Mortos', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/2 - Os Mortos')),
      ('main', 'Renascido', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/3 - Renascido')),
      ('main', 'Jardim das Almas', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/4 - Jardim das Almas')),
      ('main', 'O Tempo é Um Rio', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/5 - O Tempo é Um Rio')),
      ('main', 'Zona Mortífera', 'O Mundo em Ruínas', r(HBO + '7 - O Mundo em Ruínas/6 - Zona Mortífera')),
      ('main', 'O Clamor das Trevas', 'O Rei Relutante', r(HBO + '8 - O Rei Relutante/1 - O Clamor das Trevas')),
      ('main', 'A Caçada Selvagem', 'O Rei Relutante', r(HBO + '8 - O Rei Relutante/2 - A Caçada Selvagem')),
      ('main', 'A Noiva do Demônio', 'O Rei Relutante', r(HBO + '8 - O Rei Relutante/3 - A Noiva do Demônio')),
      ('main', 'Tormenta e Fúria', 'O Rei Relutante', r(HBO + '8 - O Rei Relutante/4 - Tormenta e Fúria')),
      ('main', 'Hellboy no Inferno', 'Além do Inferno', r(HBO + '9 - Além do Inferno/1 - Hellboy no Inferno')),
      ('main', 'A Casa dos Mortos Vivos', 'Além do Inferno', r(HBO + '9 - Além do Inferno/2 - A Casa dos Mortos Vivos')),
      ('main', 'Koschei, O Imortal', 'Além do Inferno', r(HBO + '9 - Além do Inferno/3 - Koschei, O Imortal')),
      ('main', 'A Espada de Hiperbórea', 'Além do Inferno', r(HBO + '9 - Além do Inferno/4 - A Espada de Hiperbórea')),
     ],
     junto=['hellboy'])

saga('sonic', 'outros', 'Sonic', 'Sonic the Hedgehog', 1993,
     'O Sonic da Archie, o crossover com o Mega Man (Mundos Colidem, em 12 partes) e o encontro com a DC.',
     [('main', 'Sonic (1993)', 'Archie Comics', r('Archie Comics/Sonic (1993) Em andamento')),
      ('main', 'Mega Man X Sonic: Mundos Colidem', '2013 · 12 partes entre Mega Man, Sonic e Sonic Universe', r('Archie Comics/Megaman X Sonic')),
      ('par', 'DC x Sonic', '2025 · #1-5', r(DC + 'DC X Sonic'))])

saga('godzilla', 'outros', 'Godzilla nos quadrinhos', 'Godzilla comics', 2023,
     'O Rei dos Monstros na trilogia "Aqui Há..." da IDW (Frank Tieri e Inaki Miranda), monstros em mapas antigos e invasões, e depois esmagando o Universo Marvel.',
     [('main', 'Godzilla: Aqui Há Dragões', '2023 · #1-5 · IDW', r('IDW/Godzilla - Aqui Há Dragões (2023)')),
      ('main', 'Godzilla: Aqui Há Dragões II: Filhos de Gigantes', '2024 · #1-5', None),
      ('main', 'Godzilla: Aqui Há Alienígenas', '#1-5 · fecha a trilogia', r('IDW/Godzilla - Aqui Há Alienígenas (2024)')),
      ('par', 'Godzilla vs. Universo Marvel', '2025 · especiais contra Quarteto, Hulk, Aranha, X-Men, Vingadores e Thor', None),
      ('main', 'Godzilla Destrói o Universo Marvel', '2025 · #1-5', r(MV + 'Godzilla Destrói o Universo Marvel (2025)'))])

saga('games', 'outros', 'Games em quadrinhos', 'Video game comics', 1998,
     'HQs baseadas em jogos, agrupadas por franquia e em ordem de publicação dentro de cada uma.',
     [('main', 'Resident Evil', '1998 · Wildstorm', r('Wildstorm/Resident Evil (1998)')),
      ('main', 'Resident Evil: Code Veronica', '2002', r('Wildstorm/Resident Evil: Code Veronica (2002)')),
      ('main', 'God of War (2010)', '#1-6 · Wildstorm', r('Wildstorm/God of War (2010)')),
      ('main', 'God of War (2018)', '#0-4 · Dark Horse, prelúdio do jogo de 2018', r('Dark Horse Comics/God of War (2018)')),
      ('par', 'Dead Space', '2008 · prelúdio do jogo', r('Image/Dead Space (2008)')),
      ('par', 'Prototype', '2009', r('Wildstorm/Prototype (2009)')),
      ('par', 'Dante\'s Inferno', '2010', r('Wildstorm/Dante’s Inferno (2010)')),
      ('par', 'inFamous', '2011', r(DC + 'InFamous')),
      ('par', 'Fallout: New Vegas', '2011', r('Dark Horse Comics/Fallout New Vegas (2011)')),
      ('par', 'Dark Souls', '2016', r('Titan/Dark Souls (2016)')),
      ('par', 'Outlast: A Operação Murkoff', '2017', r('Red Barrels/Outlast')),
      ('par', 'Bloodborne', '2018 · Canção de Corvos', r('Bloodborne/Canção de Corvos')),
      ('par', 'Mortal Kombat: Sangue e Trovão', '', r(DC + 'Mortal Kombat - Sangue e Trovão')),
      ('par', 'The Witcher: O Urso e a Borboleta', '2025', r('Dark Horse Comics/The Witcher – O Urso e a Borboleta (2025)')),
      ('par', 'Tomb Raider: Artefatos Sagrados', '2026', r('Dark Horse Comics/Tomb Raider – Artefatos Sagrados (2026)')),
      ('par', 'Dead by Daylight: O Caipira', '2026', r('Titan/Dead By Daylight - O Caipira (2026)')),
      ('par', 'Warhammer 40.000', 'Marneus Calgar (2020) e Irmãs de Batalha (2021)', [r(MV + 'Warhammer 40.000 - Marneus Calgar (2020)'), r(MV + 'Warhammer 40.000 - As Irmãs de Batalha (2021)')])])

saga('wildstorm', 'outros', 'Wildstorm e Top Cow', 'Wildstorm · Top Cow', 1996,
     'Os heróis dos anos 90 da Image: The Darkness, Grifter e os WildC.A.T.s (hoje na DC).',
     [('main', 'The Darkness (1996)', 'Garth Ennis e Marc Silvestri', r('Top Cow/The Darkness (1996)')),
      ('main', 'Grifter', '', r('Wildstorm/Grifter')),
      ('pos', 'WildC.A.T.s (2023)', 'Matthew Rosenberg, na DC', r(DC + 'WildC.A.T.s (2023)'))])

saga('mulher-maravilha', 'dc-classicos', 'Mulher-Maravilha', 'Wonder Woman', 2002,
     'Diana nas histórias fechadas recomendadas pelos guias: Hiketeia de Greg Rucka e os especiais da fase de Tom King.',
     [('main', 'Mulher-Maravilha: Hiketeia', '2002 · Greg Rucka e J.G. Jones, Diana contra o Batman', r(DC + 'Mulher Maravilha/Hiketeia (2003)')),
      ('main', 'Mulher-Maravilha (2023)', 'Tom King, Tudo ou Nada · fora do acervo', None),
      ('par', 'Especial Trindade', '2024 · da fase de Tom King', r(DC + 'Mulher Maravilha/Mulher Maravilha (2023) - Especiais'))])

# ───────────────────────── Livros e mangás (26.11·56) ─────────────────────────
# Linhas "livros-*" e "mangas-*" só casam com livros e mangás (as de HQ, só com HQs). Passo sem arquivo (None) aparece como "falta".
linha('livros-fantasia', 'Livros · Mundos de fantasia', 'Livros', '#C9A14A', 'Harry Potter, os semideuses de Rick Riordan e a série dos Mistérios, na ordem de leitura.')
linha('mangas-shonen', 'Mangás · Universos e continuações', 'Mangás', '#E0503A', 'Mangás com continuação, história paralela ou prelúdio: o que ler antes e depois.')

HPF = 'Harry Potter'
saga('mundo-bruxo', 'livros-fantasia', 'Harry Potter e o Mundo Bruxo', 'Wizarding World', 1997,
     'Os sete livros em ordem, a peça que se passa 19 anos depois e os livros extras de Hogwarts.',
     [('main', 'Harry Potter e a Pedra Filosofal', '1997 · livro 1', r(HPF, 1, 1)),
      ('main', 'Harry Potter e a Câmara Secreta', '1998 · livro 2', r(HPF, 2, 2)),
      ('main', 'Harry Potter e o Prisioneiro de Azkaban', '1999 · livro 3', r(HPF, 3, 3)),
      ('main', 'Harry Potter e o Cálice de Fogo', '2000 · livro 4', r(HPF, 4, 4)),
      ('main', 'Harry Potter e a Ordem da Fênix', '2003 · livro 5', r(HPF, 5, 5)),
      ('main', 'Harry Potter e o Enigma do Príncipe', '2005 · livro 6', r(HPF, 6, 6)),
      ('main', 'Harry Potter e as Relíquias da Morte', '2007 · livro 7, o final', r(HPF, 7, 7)),
      ('pos', 'Harry Potter e a Criança Amaldiçoada', '2016 · peça, 19 anos depois', r(HPF, 8, 8)),
      ('par', 'Animais Fantásticos e Onde Habitam', '2001 · livro didático de Hogwarts · fora do acervo', None),
      ('par', 'Quadribol Através dos Séculos', '2001 · fora do acervo', None),
      ('par', 'Os Contos de Beedle, o Bardo', '2008 · contos do mundo bruxo · fora do acervo', None)])

PJF, PJX = 'Percy Jackson e os Olimpianos', 'Percy Jackson - Extras'
saga('semideuses', 'livros-fantasia', 'Percy Jackson e os semideuses', 'Camp Half-Blood', 2005,
     'O mundo dos semideuses de Rick Riordan numa história só: os cinco livros de Percy, os contos que entram entre o 4 e o 5, Os Heróis do Olimpo, As Provações de Apolo e os livros novos de Percy.',
     [('main', 'O Ladrão de Raios', '2005 · Olimpianos, livro 1', r(PJF, 1, 1)),
      ('main', 'O Mar de Monstros', '2006 · Olimpianos, livro 2', r(PJF, 2, 2)),
      ('main', 'A Maldição do Titã', '2007 · Olimpianos, livro 3', r(PJF, 3, 3)),
      ('main', 'A Batalha do Labirinto', '2008 · Olimpianos, livro 4', r(PJF, 4, 4)),
      ('par', 'Os Arquivos do Semideus', '2009 · contos · ler entre o 4 e o 5', r(PJX, n='arquivos')),
      ('main', 'O Último Olimpiano', '2009 · Olimpianos, livro 5', r(PJF, 5, 5)),
      ('par', 'Semideuses e Monstros', '2008 · ensaios sobre a série (não é história)', r(PJX, n='semideuses e monstros')),
      ('main', 'O Herói Perdido', '2010 · Os Heróis do Olimpo, livro 1 · fora do acervo', None),
      ('main', 'O Filho de Netuno', '2011 · Os Heróis do Olimpo, livro 2 · fora do acervo', None),
      ('main', 'A Marca de Atena', '2012 · Os Heróis do Olimpo, livro 3 · fora do acervo', None),
      ('main', 'A Casa de Hades', '2013 · Os Heróis do Olimpo, livro 4 · fora do acervo', None),
      ('par', 'Os Diários do Semideus', '2012 · contos · ler antes de O Sangue do Olimpo · fora do acervo', None),
      ('main', 'O Sangue do Olimpo', '2014 · Os Heróis do Olimpo, livro 5 · fora do acervo', None),
      ('par', 'Semideuses e Magos', '2013-15 · encontro com as Crônicas dos Kane · fora do acervo', None),
      ('par', 'Magnus Chase e os Deuses de Asgard', '2015-17 · 3 livros, mesmo universo (primo de Annabeth) · fora do acervo', None),
      ('main', 'O Oráculo Oculto', '2016 · As Provações de Apolo, livro 1 · fora do acervo', None),
      ('main', 'A Profecia das Sombras', '2017 · As Provações de Apolo, livro 2 · fora do acervo', None),
      ('main', 'O Labirinto de Fogo', '2018 · As Provações de Apolo, livro 3 · fora do acervo', None),
      ('main', 'A Tumba do Tirano', '2019 · As Provações de Apolo, livro 4 · fora do acervo', None),
      ('main', 'A Torre de Nero', '2020 · As Provações de Apolo, livro 5 · fora do acervo', None),
      ('pos', 'O Cálice dos Deuses', '2023 · Percy volta, livro 6 · fora do acervo', None),
      ('pos', 'A Ira da Deusa Tríplice', '2024 · Percy, livro 7 · fora do acervo', None)])

LMF = 'Lord of Mysteries'
saga('misterios', 'livros-fantasia', 'Série dos Mistérios', 'Lord of Mysteries series', 2018,
     'As web novels de Cuttlefish That Loves Diving: Lord of Mysteries (em duas partes) e a continuação Circle of Inevitability.',
     [('main', 'Lord of Mysteries', '2018-20 · livro 1 (partes 1 e 2)', r(LMF, 1, 1)),
      ('main', 'Circle of Inevitability', '2023 · livro 2, seis ou sete anos depois', r(LMF, 2, 2))])

saga('dragon-ball', 'mangas-shonen', 'Dragon Ball', 'Dragon Ball', 1984,
     'Goku da infância à luta contra Majin Boo (no mangá, a parte Z começa no volume 17), e a continuação Super. GT e Daima existem só em anime.',
     [('main', 'Dragon Ball', '1984-88 · vol. 1-16 · Goku criança, Red Ribbon e Piccolo Daimaoh', r('Dragon Ball', 1, 16)),
      ('main', 'Dragon Ball Z', '1988-95 · vol. 17-42 · Saiyajins, Freeza, Cell e Majin Boo', r('Dragon Ball', 17, 42)),
      ('par', 'Dragon Ball Daima', '2024 · só anime, logo depois de Majin Boo · fora do acervo', None),
      ('pos', 'Dragon Ball Super', '2015- · Toyotarou · continua depois de Majin Boo', r('Dragon Ball Super')),
      ('par', 'Dragon Ball GT', '1996-97 · só anime, fora da cronologia do mangá · fora do acervo', None)])

saga('cavaleiros', 'mangas-shonen', 'Os Cavaleiros do Zodíaco', 'Saint Seiya', 1986,
     'A história original de Seiya e a Guerra Santa contra Hades 243 anos antes, em The Lost Canvas.',
     [('main', 'Saint Seiya', '1986-90 · Masami Kurumada', r('Saint Seiya')),
      ('par', 'Saint Seiya: Episode G', '2002-13 · os Cavaleiros de Ouro 7 anos antes · fora do acervo', None),
      ('par', 'Saint Seiya: The Lost Canvas', '2006-11 · a Guerra Santa do século 18 · ler depois da original', r('Saint Seiya - The Lost Canvas')),
      ('par', 'Saint Seiya: Next Dimension', '2008- · Kurumada · fora do acervo', None)])

saga('tokyo-ghoul', 'mangas-shonen', 'Tokyo Ghoul', 'Tokyo Ghoul', 2011,
     'Kaneki em Tokyo Ghoul e a continuação :re; [Jack] é o prelúdio com Arima.',
     [('pre', 'Tokyo Ghoul [Jack]', '2013 · prelúdio · fora do acervo', None),
      ('main', 'Tokyo Ghoul', '2011-14 · 14 volumes', r('Tokyo Ghoul')),
      ('main', 'Tokyo Ghoul:re', '2014-18 · 16 volumes', r('Tokyo Ghoul re'))])

saga('jujutsu', 'mangas-shonen', 'Jujutsu Kaisen', 'Jujutsu Kaisen', 2017,
     'O volume 0 (Yuta Okkotsu) vem antes; depois a série e a continuação Módulo, décadas mais tarde.',
     [('pre', 'Jujutsu Kaisen 0', '2017 · prelúdio com Yuta', r('Jujutsu Kaisen', 0, 0)),
      ('main', 'Jujutsu Kaisen', '2018-24 · 30 volumes', r('Jujutsu Kaisen', 1, 30)),
      ('pos', 'Jujutsu Kaisen Módulo', '2025- · décadas depois', r('Jujutsu Kaisen Módulo'))])

saga('fire-force', 'mangas-shonen', 'Fire Force e Soul Eater', 'Fire Force · Soul Eater', 2015,
     'Fire Force termina ligando o mundo dele ao de Soul Eater, do mesmo autor.',
     [('main', 'Fire Force (Enen no Shouboutai)', '2015-22 · Atsushi Ohkubo', r('Enen no Shouboutai')),
      ('pos', 'Soul Eater', '2004-13 · o mundo que vem depois · fora do acervo', None)])

saga('chainsaw', 'mangas-shonen', 'Chainsaw Man', 'Chainsaw Man', 2018,
     'A Parte 1 (Segurança Pública) vai até o volume 11; a Parte 2 (Escola) começa no 12.',
     [('main', 'Parte 1: Segurança Pública', '2018-20 · vol. 1-11', r('Chainsaw Man', 1, 11)),
      ('main', 'Parte 2: Escola', '2022- · vol. 12 em diante', r('Chainsaw Man', 12, 99))])

saga('re-zero', 'mangas-shonen', 'Re:Zero', 'Re:Zero', 2014,
     'Os mangás de Re:Zero em ordem de arco: Um Dia na Capital, Uma Semana na Mansão e Truth of Zero.',
     [('main', 'Arco 1: Um Dia na Capital', 'vol. 1-2', r('Re Zero', 1, 2)),
      ('main', 'Arco 2: Uma Semana na Mansão', 'vol. 3-6', r('Re Zero', 3, 6)),
      ('main', 'Arco 3: Truth of Zero', 'vol. 7-17', r('Re Zero', 7, 17)),
      ('pos', 'Arco 4: O Santuário e a Bruxa da Ganância', '2019- · fora do acervo', None)])

saga('hero-academia', 'mangas-shonen', 'My Hero Academia', 'Boku no Hero Academia', 2014,
     'Izuku Midoriya e a U.A.; Vigilantes é a história paralela dos heróis sem licença.',
     [('main', 'Boku no Hero Academia', '2014-24 · 42 volumes', r('Boku no Hero Academia')),
      ('par', 'My Hero Academia: Vigilantes', '2016-22 · fora do acervo', None)])

saga('ataque-titas', 'mangas-shonen', 'Attack on Titan', 'Shingeki no Kyojin', 2009,
     'A guerra contra os titãs em 34 volumes; os spin-offs contam o passado de Levi e a época de antes da série.',
     [('pre', 'Attack on Titan: Before the Fall', '2013-19 · 70 anos antes da série · fora do acervo', None),
      ('pre', 'Attack on Titan: No Regrets', '2013-14 · o passado de Levi · fora do acervo', None),
      ('main', 'Attack on Titan', '2009-21 · Hajime Isayama · 34 volumes', r('Attack on Titan (Shingeki no Kyojin)')),
      ('par', 'Attack on Titan: Lost Girls', '2015-16 · Annie e Mikasa · fora do acervo', None)])

saga('bleach', 'mangas-shonen', 'Bleach', 'Bleach', 2001,
     'Ichigo e a Soul Society; depois do fim, o capítulo especial No Breaths From Hell, e Burn the Witch, que se passa no mesmo mundo, em Londres.',
     [('main', 'Bleach', '2001-16 · Tite Kubo', r('Bleach')),
      ('pos', 'Bleach: No Breaths From Hell', '2021 · capítulo especial, 10 anos depois · fora do acervo', None),
      ('par', 'Burn the Witch', '2018-20 · o mesmo mundo, na Soul Society do Oeste · fora do acervo', None)])

saga('death-note', 'mangas-shonen', 'Death Note', 'Death Note', 2003,
     'O duelo de Light e L; depois, as histórias curtas de outros cadernos e o romance que conta o primeiro caso de L.',
     [('pre', 'Death Note: Another Note', '2006 · romance · o caso BB em Los Angeles, antes da série · fora do acervo', None),
      ('main', 'Death Note', '2003-06 · Tsugumi Ohba e Takeshi Obata', r('Death Note')),
      ('pos', 'Death Note: Short Stories', '2008-20 · C-Kira e a-Kira, anos depois · fora do acervo', None)])

saga('tokyo-revengers', 'mangas-shonen', 'Tokyo Revengers', 'Tokyo Revengers', 2017,
     'Takemichi volta no tempo para salvar Hinata; o spin-off conta a fundação da Toman pelos olhos de Baji.',
     [('main', 'Tokyo Revengers', '2017-22 · Ken Wakui · 31 volumes', r('Tokyo Revengers')),
      ('par', 'Tokyo Revengers: Carta de Keisuke Baji', '2021-24 · a Toman antes da série · fora do acervo', None)])

for s in S:
    assert s['linha'] in {l['id'] for l in L}, s['id']
    for k in ('junto', 'antes', 'depois'):
        for x in s.get(k, []): assert x in {t['id'] for t in S}, (s['id'], x)

out = os.path.join(os.path.dirname(__file__), '..', 'sagas.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(dict(v=1, linhas=L, sagas=S), f, ensure_ascii=False, separators=(',', ':'))
print(len(S), 'sagas,', sum(len(s['passos']) for s in S), 'passos')
