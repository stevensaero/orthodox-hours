# 12-20.pdf — FOREFEAST OF THE NATIVITY IN THE FLESH OF OUR LORD, GOD & SAVIOR JESUS
# CHRIST; COMMEMORATION OF THE HOLY HIEROMARTYR IGNATIUS THE GOD-BEARER (20 pages).
# ONE printed service: one entry, items tagged `saint` (the forefeast, or Ignatius).
# AT COMPLINE a Triodion and a Diodion of the forefeast. Two canons at Matins,
# interleaved in print, stored whole. Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, IG = 'forefeast', 'Ignatius'

def build():
    s = Src('12-20')
    t, r = s.t, s.r
    s.mark(6, 108, 186, 625)
    s.mark(113, 130, 163)   # the ODE headings of Compline
    s.mark(224, 255, 325, 365, 395, 441, 474, 509)
    fe_labels = [256, 326, 366, 396, 442, 475, 510]
    ig_labels = [270, 341, 378, 408, 457, 488, 523]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in ig_labels:
        assert s.raw(n) == 'Canon of the holy hieromartyr', (n, s.raw(n))
    s.mark(*fe_labels, *ig_labels)
    s.mark(112, 143, 225, 226, 237)

    fe_sites = [t(102, 106, 'a'), t(188, 192, 'b'), t(648, 652, 'c')]
    for x in fe_sites:
        x.pop('repeat', None)
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(96, 100, 'a'), t(194, 198, 'b'), t(654, 658, 'c')), 'troparion of the hieromartyr: sites diverge'
    assert same(t(127, 129, 'a'), t(293, 295, 'b'), t(666, 668, 'c')), 'kontakion of the forefeast: sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'lic_closer_rubric',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer', 'troparia'],
        # "6 Stichera: 3 of the forefeast, the composition of Anatolius, in Tone I:" then
        # "And 3 Stichera of the holy hieromartyr, in Tone IV:".
        'lic_rubric': r(7, 8, 'LIC rubric'),
        'lic': s.seq(9, [14, 21, 27], 'LIC', label='plain', first={'tone': 1, 'composer': 'Anatolius'}, saint=FE) + [
            t(30, 35, 'LIC 4', sl=28, sm=29, label='plain', saint=IG),
            t(36, 40, 'LIC 5', sm=29, label='plain', saint=IG),
            t(42, 47, 'LIC 6', sm=29, label='plain', saint=IG),
        ],
        'lic_glory': t(49, 53, 'LIC Glory', sl=48, saint=IG),
        # Printed "Both now ..., in Tone VIII:" with no type; it is of the forefeast.
        'lic_closer': t(55, 59, 'LIC Both now', sl=54, type='of_the_feast', saint=FE),
        # "If this forefeast ... fall on a Saturday, at Friday vespers the dogmatic Theotokion
        # of the tone ..."
        'lic_closer_rubric': r(60, 61, 'If the forefeast fall on a Saturday'),
        # "On the Aposticha, these Stichera, the composition of Cyprian, in Tone III:"
        'aposticha_rubric': r(62, 62, 'Aposticha rubric'),
        'aposticha': [
            t(63, 67, 'Aposticha 1', label='plain', tone=3, composer='Cyprian', saint=FE),
            t(68, 69, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(70, 72, 'Aposticha 2', label='plain', saint=FE),
            t(73, 74, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(75, 78, 'Aposticha 3', pre='The composition of Andrew Pyrrhus: ', composer='Andrew Pyrrhus',
              label='plain', saint=FE),
        ],
        'aposticha_glory': t(81, 86, 'Aposticha Glory', sl=80, saint=IG),
        # "in the same tone": Tone I.
        'aposticha_closer': t(88, 94, 'Aposticha Both now', sl=87, type='of_the_feast', saint=FE, tone=1),
        'troparia': [
            t(96, 100, 'Troparion of the holy hieromartyr', sl=95, label='plain', saint=IG),
            t(102, 106, 'Troparion of the forefeast', sl=101, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    # COMPLINE. The Triodion (Odes I, VIII, IX) and the Diodion (Odes VIII, IX) are
    # interleaved in print and stored whole. Refrains, the repeated irmoi and the
    # prostration rubrics stand in the odes where they are printed.
    def plain(a, b, d):
        return t(a, b, d, label='plain')
    triodion = {
        'title': s.raw(112), 'acrostic': 'To the second', 'tone': 2,
        'odes': {
            1: {'irmos': t(114, 116, 'Triodion Ode 1 irmos', pre='Irmos: '),
                'items': [t(117, 117, 'Triodion refrain', pre='Refrain: ', label='refrain'),
                          plain(118, 120, 'Triodion Ode 1 troparion 1'), plain(121, 123, 'Triodion Ode 1 troparion 2')]},
            8: {'irmos': t(131, 134, 'Triodion Ode 8 irmos', pre='Irmos: '),
                'items': [plain(135, 138, 'Triodion Ode 8 troparion 1'), plain(139, 142, 'Triodion Ode 8 troparion 2')]},
            9: {'irmos': t(164, 167, 'Triodion Ode 9 irmos', pre='Irmos: '),
                'items': [t(168, 168, 'Prostration rubric', device=False, label='rubric'),
                          plain(169, 171, 'Triodion Ode 9 troparion 1'), plain(172, 175, 'Triodion Ode 9 troparion 2')]},
        }}
    diodion = {
        'title': s.raw(143), 'acrostic': 'Of the third', 'tone': 2,
        'odes': {
            8: {'irmos': t(144, 146, 'Diodion Ode 8 irmos', pre='Irmos: '),
                'items': [plain(148, 150, 'Diodion Ode 8 troparion 1'), plain(151, 153, 'Diodion Ode 8 troparion 2'),
                          plain(154, 156, 'Diodion Ode 8 troparion 3'),
                          t(157, 158, 'We praise, we bless', pre='Verse: ', label='refrain'),
                          t(159, 159, 'Irmos again, and a prostration', device=False, label='rubric'),
                          t(160, 162, 'Diodion Ode 8 irmos, printed again', pre='Irmos: ', label='plain')]},
            9: {'irmos': t(176, 178, 'Diodion Ode 9 irmos', pre='Irmos: '),
                'items': [plain(179, 180, 'Diodion Ode 9 troparion 1'), plain(181, 182, 'Diodion Ode 9 troparion 2'),
                          t(183, 184, 'Irmos again, and a prostration', device=False, label='rubric')]},
        }}
    assert same(diodion['odes'][8]['irmos'], diodion['odes'][8]['items'][5]), 'the Diodion irmos and its repeat diverge'
    compline = {
        'order': ['frame_rubric', 'canon', 'kontakion_rubric', 'kontakion', 'canon_2'],
        'frame_rubric': r(109, 111, 'We chant a Triodion'),
        'canon': triodion,
        # After Ode I of the Triodion.
        'kontakion_rubric': r(124, 124, 'Lord, have mercy! (Thrice). Glory, Both now'),
        'kontakion': t(127, 129, 'Kontakion of the forefeast at Compline', sl=125, sm=126, saint=FE),
        'canon_2': diodion,
    }

    canon_fe = {'title': s.raw(225, 226), 'composer': 'Joseph', 'tone': 1,
                'acrostic': 'Chanted are these hymns of the forefeast',
                'odes': {
                    1: s.ode(1, (227, 229), [232, 234, 236]),
                    3: s.ode(3, (257, 259), [262, 266, 269]),
                    4: s.ode(4, (327, 330), [333, 336, 339]),
                    5: s.ode(5, (367, 369), [373, 376]),
                    6: s.ode(6, (397, 399), [401, 404, 407]),
                    7: s.ode(7, (443, 446), [449, 452, 455]),
                    8: s.ode(8, (476, 478), [481, 484, 487]),
                    9: s.ode(9, (511, 513), [516, 519, 522]),
                }}
    # p10, Ode V: two troparia are run together in print with no break ("... in an earthen
    # cave. O ye divine prophets of God, leap up! ..."); 12-20A prints the same two apart.
    five = canon_fe['odes'][5]['items'][0]
    assert 'in an earthen cave. O ye divine prophets of God, leap up!' in five['text'], five['text'][:120]
    five['provenance_note'] = ('TWO troparia run together in print, with no paragraph break between "in an earthen '
                               'cave." and "O ye divine prophets of God" (p10). Stored as printed, as one item.')
    # The canon of the hieromartyr uses the forefeast irmoi; each is printed abbreviated
    # ("Irmos: ... ...,"). "in the same tone": Tone I.
    canon_ig = {'title': s.raw(237), 'composer': 'Andrew of Crete', 'tone': 1,
                'odes': {
                    1: s.ode(1, (238, 238), [240, 243, 246, 248, 251, 254]),
                    3: s.ode(3, (271, 271), [274, 277, 281, 284, 287, 290]),
                    4: s.ode(4, (342, 342), [345, 349, 353, 357, 360, 364]),
                    5: s.ode(5, (379, 379), [382, 384, 386, 389, 391, 394]),
                    6: s.ode(6, (409, 409), [412, 415, 419, 422, 425, 428]),
                    7: s.ode(7, (458, 458), [461, 464, 467, 470, 473]),
                    8: s.ode(8, (489, 489), [492, 495, 499, 502, 505, 508]),
                    9: s.ode(9, (524, 524), [527, 530, 533, 537, 540, 544]),
                }}

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer'],
        'god_is_lord_rubric': r(187, 187, 'God is the Lord rubric'),
        'troparia': [
            t(188, 192, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(187).rstrip(':')),
            t(194, 198, 'Troparion of the holy hieromartyr at God is the Lord', sl=193, label='glory', saint=IG),
        ],
        'troparia_closing_rubric': r(199, 199, 'Both now, that of the forefeast'),
        'sessional_1': [
            t(202, 204, 'Sessional 1', sl=200, sm=201, label='plain', saint=FE),
            t(206, 209, 'Sessional 1, at Glory, Both now', sl=205, label=['glory', 'both_now'], saint=FE),
        ],
        'sessional_2': [
            t(212, 215, 'Sessional 2', sl=210, sm=211, label='plain', saint=FE),
            t(217, 220, 'Sessional 2, at Glory, Both now', sl=216, label=['glory', 'both_now'], saint=FE),
        ],
        'canon_rubric': r(221, 222, 'Canon rubric'),
        'canons': [canon_fe, canon_ig],
        # After Ode III the kontakion and ikos of the forefeast, then the sessional hymns;
        # after Ode VI the kontakion and ikos of the hieromartyr.
        'kontakia_ode3': [
            t(293, 295, 'Kontakion of the forefeast (after Ode III)', sl=291, sm=292, label='plain', saint=FE),
            t(296, 301, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(305, 308, 'Ode III sessional', sl=303, sm=304, label='plain', saint=IG),
            t(311, 316, 'Ode III sessional, another, at Glory', sl=309, sm=310, label='glory', saint=IG),
            # "in the same melody": Tone VIII.
            t(318, 324, 'Ode III sessional, of the forefeast', sl=317, type='of_the_feast', saint=FE, tone=8,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(431, 434, 'Kontakion of the holy hieromartyr (after Ode VI)', sl=429, sm=430, label='plain', saint=IG),
            t(435, 440, 'Ikos of the holy hieromartyr', pre='Ikos: ', label='plain', saint=IG),
        ],
        'exapostilarion': t(547, 550, 'Exapostilarion of the holy hieromartyr', sl=545, sm=546, label='plain', saint=IG),
        'exapostilarion_closer': t(553, 556, 'Exapostilarion of the forefeast', sl=551, sm=552,
                                   type='of_the_feast', saint=FE),
        # "On the Praises, 4 Stichera of the forefeast, the acrostic whereof is the (Greek)
        # alphabet, the composition of Romanus the Melodist, in Tone VI:"
        'praises_rubric': r(557, 558, 'Praises rubric'),
        'praises': s.seq(559, [562, 566, 570, 575], 'Praises', label='plain',
                         first={'tone': 6, 'composer': 'Romanus the Melodist'}, saint=FE),
        'praises_glory': t(577, 580, 'Praises Glory', sl=576, saint=FE),
        'praises_closer': t(582, 585, 'Praises Both now', sl=581, type='of_the_feast', saint=FE),
        # "On the Aposticha, these Stichera of the forefeast, in Tone IV:"
        'aposticha_rubric': r(586, 586, 'Matins Aposticha rubric'),
        'aposticha': [
            t(587, 591, 'Matins Aposticha 1', label='plain', tone=4, saint=FE),
            t(592, 593, 'Matins Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(594, 600, 'Matins Aposticha 2', label='plain', saint=FE),
            t(601, 602, 'Matins Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(603, 607, 'Matins Aposticha 3', label='plain', saint=FE),
        ],
        'aposticha_glory': t(610, 615, 'Matins Aposticha Glory', sl=609, saint=IG),
        'aposticha_closer': t(617, 623, 'Matins Aposticha Both now, of the forefeast', sl=616,
                              type='of_the_feast', saint=FE),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(626, 627, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 628, 631), ('t', 632, 634), ('t', 635, 637), ('t', 638, 640), ('t', 641, 643),
                             ('theot', 644, 646)], 'Beatitude'),
        'troparia': [
            t(648, 652, 'Troparion of the forefeast at Liturgy', sl=647, label='plain', saint=FE),
            t(654, 658, 'Troparion of the holy hieromartyr at Liturgy', sl=653, label='plain', saint=IG),
        ],
        'kontakia': [
            t(660, 663, 'Kontakion of the holy hieromartyr at Liturgy', sl=659, label='plain', saint=IG),
            t(666, 668, 'Kontakion of the forefeast at Liturgy', sl=665, label='plain', saint=FE),
        ],
        'prokeimenon': t(669, 670, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VII: '),
        'prokeimenon_verse': t(671, 671, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(672, 685, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§311 (4: 14-5: 6)',
                             {'book': 'Hebrews', 'chapter': 4, 'verses': '4:14-5:6', 'pericope_number': 311}),
        'alleluia': t(686, 687, 'Alleluia', pre='Alleluia, in Tone IV: '),
        'alleluia_verse': t(688, 689, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(690, 705, 'Gospel', 'GOSPEL ACCORDING TO ST. MARK,', '§41 (9: 33-41)',
                            {'book': 'Mark', 'chapter': 9, 'verses': '33-41', 'pericope_number': 41}),
        'communion_verse': t(706, 707, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        # Hand-entered: how the dismissal names the day's saint. From the title lines.
        'name': 'the holy Hieromartyr Ignatius the God-bearer',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE FIRST DAY OF THE FOREFEAST OF THE NATIVITY. One printed service for the forefeast and the '
                 'Hieromartyr Ignatius: one entry, items tagged with `saint`. Rank word by Bill\'s ruling of 14 Nov '
                 '2026: a forefeast day with 3 + 3 stichera and no doxology is `six_stichera`; Fekula 2G1 (a weekday '
                 'in a forefeast), by the encoding_rule_v2.md 1.1 waterfall. ODS vol. III has no fixed 12-20 entry '
                 '(its 20 to 23 December entries are the movable Sunday before the Nativity; not read). Lord I have '
                 'cried: 3 of the forefeast by Anatolius and 3 of the hieromartyr; "if this forefeast fall on a '
                 'Saturday" a rubric on the dogmatic Theotokion at Friday Vespers. AT COMPLINE "we chant a '
                 'Triodion": a Triodion (Odes I, VIII, IX) and a Diodion (Odes VIII, IX), both Tone II, with a '
                 'refrain, the kontakion of the forefeast after Ode I, the irmoi chanted again and prostrations; '
                 'stored in `compline` (`canon`, `canon_2`); no service of the tool uses Compline. Matins: God is the '
                 'Lord with the troparion of the forefeast Twice; two canons, the forefeast\'s by Joseph "with 8 '
                 'Troparia, including the Irmos" and the hieromartyr\'s by Andrew of Crete "with 6", on the same irmoi '
                 '(printed abbreviated); in Ode V of the forefeast canon two troparia are run together in print; the '
                 'kontakion and ikos of the forefeast after Ode III, of the hieromartyr after Ode VI; stichera on '
                 'the Praises by Romanus AND an aposticha with a Glory of the hieromartyr; no Great Doxology is '
                 'appointed. At Liturgy the rubric appoints 8 Beatitude troparia; two of the forefeast, each Twice, '
                 'and three with a Theotokion from Ode VI of the hieromartyr\'s canon are printed.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
