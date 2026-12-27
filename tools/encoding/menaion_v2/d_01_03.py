# 01-03.pdf — FOREFEAST OF THE THEOPHANY. COMMEMORATION OF THE HOLY PROPHET MALACHI & THE HOLY
# MARTYR GORDIUS. ONE printed service: one entry, items tagged `saint`. AT COMPLINE two
# Triodia of the forefeast. Three canons at Matins. ODS vol. III has no entry for 3 January.
# Rank: a double commemoration (3 + 3 of two saints), `simple` by the waterfall, step 6.
# Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FF, ML, GO = 'forefeast', 'Malachi', 'Gordius'

def build():
    s = Src('01-03')
    t, r = s.t, s.r
    s.mark(5, 71, 176, 667)
    s.mark(74, 86, 97, 144)                       # the ODE headings of Compline
    for n, text in [(98, 'Triodion I'), (145, 'Triodion I'), (117, 'Triodion II'), (160, 'Triodion II')]:
        assert s.raw(n) == text, (n, s.raw(n))
        s.mark(n)
    s.mark(72, 73, 85)
    s.mark(214, 266, 338, 380, 417, 471, 514, 559)
    labels = {'Canon of the forefeast': [267, 339, 381, 418, 472, 515, 560],
              'Canon of the holy prophet': [279, 354, 394, 430, 487, 533, 585],
              'Canon of the holy martyr': [289, 364, 405, 446, 500, 546, 601]}
    for text, ns in labels.items():
        for n in ns:
            assert s.raw(n) == text, (n, s.raw(n))
        s.mark(*ns)
    s.mark(215, 216, 232, 233, 254, 255)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        # "6 Stichera: 3 of the holy prophet, in Tone VIII" and "3 Stichera of the holy martyr,
        # in Tone VIII".
        'lic_rubric': r(6, 6, 'LIC rubric'),
        'lic': s.seq(8, [10, 13, 17], 'LIC (prophet)', sm=7, label='plain', first={'tone': 8}, saint=ML)
               + s.seq(20, [23, 28, 33], 'LIC (martyr)', sl=18, sm=19, label='plain', first={'tone': 8}, saint=GO),
        # The label runs over two lines: "Glory ..., Both now ..., Doxasticon of the forefeast,
        # the composition of John the / Monk, in Tone IV:".
        'lic_closer': t(36, 39, 'LIC Glory, Both now, of the forefeast', sourceLabel=s.raw(34, 35),
                        type='of_the_feast', saint=FF, composer='John the Monk', tone=4),
        # "these Stichera of the forefeast, in Tone VI".
        'aposticha_rubric': r(41, 41, 'Aposticha rubric'),
        'aposticha': [
            plain(43, 45, 'Aposticha 1', sm=42, tone=6, saint=FF),
            verse(46, 47, 'Aposticha verse 1'),
            plain(48, 50, 'Aposticha 2', sm=42, saint=FF),
            verse(51, 51, 'Aposticha verse 2'),
            plain(52, 54, 'Aposticha 3', sm=42, saint=FF),
        ],
        'aposticha_closer': t(56, 58, 'Aposticha Glory, Both now', sl=55, type='of_the_feast', saint=FF),
        'troparia': [
            t(60, 63, 'Troparion of the holy martyr at Vespers', sl=59, label='plain', saint=GO),
            t(65, 69, 'Troparion of the forefeast at Vespers', sl=64, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
    }
    s.mark(34, 35)

    # COMPLINE. Triodion I (Odes III, VIII, IX; Tone II) and Triodion II (Odes V, VIII, IX;
    # Tone VI) are interleaved in print and stored whole. The title of Triodion I carries its
    # rubric ("the Irmos whereof is chanted twice, with 6 Troparia") and its acrostic.
    triodion_1 = {
        'title': s.raw(72, 73), 'acrostic': 'I chant the fourth', 'tone': 2,
        'odes': {
            3: {'irmos': t(75, 78, 'Triodion I Ode 3 irmos', pre='Irmos: '),
                'items': [plain(79, 81, 'Triodion I Ode 3 troparion 1'), plain(82, 84, 'Triodion I Ode 3 troparion 2')]},
            8: {'irmos': t(99, 103, 'Triodion I Ode 8 irmos', pre='Irmos: '),
                'items': [plain(104, 107, 'Triodion I Ode 8 troparion 1'), plain(109, 112, 'Triodion I Ode 8 troparion 2'),
                          plain(113, 116, 'Triodion I Ode 8 troparion 3')]},
            9: {'irmos': t(146, 148, 'Triodion I Ode 9 irmos', pre='Irmos: '),
                'items': [plain(150, 152, 'Triodion I Ode 9 troparion 1'), plain(153, 155, 'Triodion I Ode 9 troparion 2'),
                          plain(156, 159, 'Triodion I Ode 9 troparion 3')]},
        }}
    assert 'I chant the fourth' in s.raw(72, 73)
    triodion_2 = {
        'title': s.raw(85), 'tone': 6,
        'odes': {
            5: {'irmos': t(87, 90, 'Triodion II Ode 5 irmos', pre='Irmos: '),
                'items': [plain(91, 93, 'Triodion II Ode 5 troparion 1'), plain(94, 96, 'Triodion II Ode 5 troparion 2')]},
            8: {'irmos': t(118, 121, 'Triodion II Ode 8 irmos', pre='Irmos: '),
                'items': [plain(122, 125, 'Triodion II Ode 8 troparion 1'), plain(126, 129, 'Triodion II Ode 8 troparion 2'),
                          plain(130, 133, 'Triodion II Ode 8 troparion 3'), plain(134, 137, 'Triodion II Ode 8 troparion 4'),
                          t(138, 139, 'We praise, we bless', pre='Then: ', label='refrain'),
                          t(140, 143, 'Triodion II Ode 8 irmos, printed again', pre='Irmos: ', label='plain')]},
            9: {'irmos': t(161, 163, 'Triodion II Ode 9 irmos', pre='Irmos: '),
                'items': [plain(164, 166, 'Triodion II Ode 9 troparion 1'), plain(167, 169, 'Triodion II Ode 9 troparion 2'),
                          plain(170, 171, 'Triodion II Ode 9 troparion 3'),
                          t(172, 174, 'Triodion II Ode 9 irmos, printed again', pre='Then, the Irmos: ', label='plain')]},
        }}
    assert same(triodion_2['odes'][8]['irmos'], triodion_2['odes'][8]['items'][5]), 'Triodion II Ode 8: the irmos and its repeat diverge'
    assert same(triodion_2['odes'][9]['irmos'], triodion_2['odes'][9]['items'][3]), 'Triodion II Ode 9: the irmos and its repeat diverge'
    compline = {'order': ['canon', 'canon_2'], 'canon': triodion_1, 'canon_2': triodion_2}

    canon_ff = {'title': s.raw(215, 216), 'composer': 'Joseph', 'tone': 4, 'acrostic': 'the Greek alphabet',
                'odes': {
                    1: s.ode(1, (217, 219), [222, 225, 228, 231]),
                    3: s.ode(3, (268, 270), [272, 275, 278]),
                    4: s.ode(4, (340, 342), [344, 347, 350, 353]),
                    5: s.ode(5, (382, 384), [387, 390, 393]),
                    6: s.ode(6, (419, 421), [424, 427, 429]),
                    7: s.ode(7, (473, 476), [480, 483, 486]),
                    8: s.ode(8, (516, 519), [522, 525, 528, 532]),
                    9: s.ode(9, (561, 564), [568, 572, 576, 580, 584]),
                }}
    canon_ml = {'title': s.raw(232, 233), 'composer': 'Theophanes', 'tone': 8,
                'acrostic': 'Let the glory of Malachi be glorified by me',
                'odes': {
                    1: s.ode(1, (234, 237), [241, 245, 248, 253]),
                    3: s.ode(3, (280, 281), [283, 285, 288]),
                    4: s.ode(4, (355, 356), [358, 360, 362]),
                    5: s.ode(5, (395, 397), [399, 402, 404]),
                    6: s.ode(6, (431, 434), [437, 441, 445]),
                    7: s.ode(7, (488, 490), [493, 496, 499]),
                    8: s.ode(8, (534, 536), [539, 542, 545]),
                    9: s.ode(9, (586, 588), [592, 596, 600]),
                }}
    canon_go = {'title': s.raw(254, 255), 'composer': 'Theophanes', 'tone': 8,
                'acrostic': 'I hymn the martyr Gordius with sweet hymnody',
                'odes': {
                    1: s.ode(1, (256, 257), [259, 261, 263, 265]),
                    3: s.ode(3, (290, 292), [295, 298, 301, 304]),
                    4: s.ode(4, (365, 367), [369, 371, 374, 376, 379]),
                    5: s.ode(5, (406, 408), [410, 412, 414, 416]),
                    6: s.ode(6, (447, 449), [451, 453, 455, 458]),
                    7: s.ode(7, (501, 503), [505, 507, 509, 512]),
                    8: s.ode(8, (547, 548), [550, 553, 555, 558]),
                    9: s.ode(9, (602, 604), [606, 608, 611, 614]),
                }}
    assert 'Let the glory of Malachi be' in s.raw(232, 233) and 'sweet hymnody' in s.raw(254, 255)

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2', 'canon_rubric', 'canons', 'kontakia_ode3',
                  'sessional_ode3', 'kontakia_ode6', 'exapostilarion', 'exapostilarion_closer_rubric',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        # The forefeast's first; Glory, of the martyr; "Both now ..., the Troparion of the
        # forefeast (Once)".
        'troparia': [
            t(178, 182, 'Troparion of the forefeast at God is the Lord', sl=177, label='of_the_feast', saint=FF),
            t(184, 187, 'Troparion of the holy martyr at God is the Lord', sl=183, label='glory', saint=GO),
            rub(188, 188, 'Both now, the Troparion of the forefeast (Once)'),
        ],
        'sessional_1': [
            t(191, 194, 'Sessional 1', sl=189, sm=190, label='plain', saint=FF),
            # "Another Sessional Hymn, in the same melody": Tone III.
            t(196, 199, 'Sessional 1, at Glory, Both now', sl=195, label=['glory', 'both_now'], saint=FF, tone=3),
        ],
        'sessional_2': [
            t(202, 205, 'Sessional 2', sl=200, sm=201, label='plain', saint=FF),
            # "in the same melody": Tone V.
            t(207, 210, 'Sessional 2, at Glory, Both now', sl=206, label=['glory', 'both_now'], saint=FF, tone=5),
        ],
        'canon_rubric': r(211, 212, 'Canon rubric'),
        'canons': [canon_ff, canon_ml, canon_go],
        'kontakia_ode3': [
            t(307, 309, 'Kontakion of the holy prophet (after Ode III)', sl=305, sm=306, label='plain', saint=ML),
            t(312, 315, 'Kontakion of the holy martyr (after Ode III)', sl=310, sm=311, label='plain', saint=GO),
        ],
        'sessional_ode3': [
            t(318, 323, 'Ode III sessional of the holy prophet', sl=316, sm=317, label='plain', saint=ML),
            # "in the same melody": Tone VIII.
            t(326, 331, 'Ode III sessional of the holy martyr', sl=325, label='glory', saint=GO, tone=8),
            t(334, 337, 'Ode III sessional of the forefeast', sl=332, sm=333, type='of_the_feast', saint=FF,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(461, 462, 'Kontakion of the forefeast (after Ode VI)', sl=459, sm=460, label='plain', saint=FF),
            t(463, 470, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FF),
        ],
        'exapostilarion': t(617, 620, 'Exapostilarion of the forefeast', sl=615, sm=616, label='plain', saint=FF),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'exapostilarion_closer_rubric': r(621, 621, 'Glory, Both now: the foregoing is repeated'),
        'praises_rubric': r(622, 622, 'Praises rubric'),
        'praises': s.seq(624, [627, 632, 636, 640], 'Praises', sm=623, label='plain', first={'tone': 6}, saint=FF),
        # "Glory ..., in the same melody" and "Both now ..., in the same melody": Tone VI.
        'praises_glory': t(642, 645, 'Praises Glory', sl=641, saint=FF, tone=6),
        'praises_closer': t(647, 650, 'Praises Both now', sl=646, type='of_the_feast', saint=FF, tone=6),
        # "these Stichera, in Tone II".
        'aposticha_rubric': r(651, 651, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(653, 654, 'Matins Aposticha 1', sm=652, tone=2, saint=FF),
            verse(655, 656, 'Matins Aposticha verse 1'),
            plain(657, 658, 'Matins Aposticha 2', sm=652, saint=FF),
            verse(659, 660, 'Matins Aposticha verse 2'),
            plain(661, 662, 'Matins Aposticha 3', sm=652, saint=FF),
        ],
        # "in the same melody": Tone II.
        'aposticha_closer': t(664, 665, 'Matins Aposticha Glory, Both now', sl=663, type='of_the_feast', saint=FF, tone=2),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimenon', 'prokeimenon_verse',
                  'epistle', 'alleluia', 'alleluia_verse', 'gospel', 'communion_verse'],
        'beatitudes_rubric': r(668, 669, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 670, 671), ('t', 672, 674), ('t', 675, 677), ('t', 678, 680), ('t', 681, 683),
                             ('t', 684, 685)], 'Beatitude'),
        # The two lines "Troparion of the Temple: (Theotokos or Saint)" and "Kontakion of the
        # Temple: (Theotokos or Saint)" are rubrics standing among the hymns, where printed.
        'troparia': [
            t(687, 691, 'Troparion of the forefeast at Liturgy', sl=686, label='of_the_feast', saint=FF),
            rub(692, 692, 'Troparion of the Temple'),
            t(694, 697, 'Troparion of the holy martyr at Liturgy', sl=693, label='plain', saint=GO),
        ],
        'kontakia': [
            t(699, 701, 'Kontakion of the holy prophet at Liturgy', sl=698, label='plain', saint=ML),
            rub(703, 703, 'Kontakion of the Temple'),
            t(705, 708, 'Kontakion of the holy martyr at Liturgy', sl=704, label='glory', saint=GO),
            t(710, 711, 'Kontakion of the forefeast at Liturgy', sl=709, label=['both_now', 'of_the_feast'], saint=FF),
        ],
        'prokeimenon': t(712, 713, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VII: ', tone=7),
        'prokeimenon_verse': verse(714, 714, 'Liturgy Prokeimenon verse'),
        # Printed "EPISTLE OF PAUL TO TIMOTHY §292; (Tim, 2:1-10)": pericope 292 is of the Second
        # Epistle to Timothy.
        'epistle': s.reading(715, 727, 'Epistle', 'EPISTLE OF PAUL TO TIMOTHY', '§292; (Tim, 2:1-10)',
                             {'book': '2 Timothy', 'chapter': 2, 'verses': '1-10', 'pericope_number': 292}),
        'alleluia': t(728, 729, 'Alleluia', pre='Alleluia, in Tone IV: ', tone=4),
        'alleluia_verse': verse(730, 731, 'Alleluia verse'),
        'gospel': s.reading(732, 744, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§36 (10:16-22)',
                            {'book': 'Matthew', 'chapter': 10, 'verses': '16-22', 'pericope_number': 36}),
        'communion_verse': t(745, 746, 'Communion Verse', pre='Communion Verse: '),
    }
    ff3 = canon_ff['odes'][3]['items']; ff6 = canon_ff['odes'][6]['items']
    for i in range(3):
        assert same(liturgy['beatitudes'][i], ff3[i]), ('Beatitude differs from Ode III of the forefeast', i)
        assert same(liturgy['beatitudes'][3 + i], ff6[i]), ('Beatitude differs from Ode VI of the forefeast', i)
    assert same(vespers['troparia'][1], matins['troparia'][0], liturgy['troparia'][0]), 'troparion of the forefeast: sites diverge'
    assert same(vespers['troparia'][0], matins['troparia'][1], liturgy['troparia'][2]), 'troparion of the martyr: sites diverge'
    assert same(matins['kontakia_ode3'][0], liturgy['kontakia'][0]), 'kontakion of the prophet: sites diverge'
    # The kontakion of the martyr is printed "O most glorious Gordius" at Matins and "O all-glorious
    # Gordius" at Liturgy; each site is stored as printed.
    assert not same(matins['kontakia_ode3'][1], liturgy['kontakia'][2]) and 'all-glorious Gordius' in liturgy['kontakia'][2]['text']
    assert same(matins['kontakia_ode6'][0], liturgy['kontakia'][3]), 'kontakion of the forefeast: sites diverge'

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'theophany',
        'name': 'the holy Prophet Malachi and the holy Martyr Gordius',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('The forefeast of Theophany with the Prophet Malachi and the Martyr Gordius: one entry, items tagged '
                 'with `saint`. Rank by the encoding_rule_v2.md 1.1 waterfall, step 6: a DOUBLE COMMEMORATION, three '
                 'stichera for each of two saints and none of the forefeast at "Lord, I have cried", no doxology, so '
                 '`simple`; the page\'s Beatitudes rubric agrees (six troparia, all of the forefeast, where a six-stichera '
                 'service takes four from the saint). The ruling of 14 Nov 2026 (3 of the forefeast + 3 of a saint is '
                 '`six_stichera`) is not this case. Fekula 2G1. ODS vol. III has no entry for 3 January. Vespers: 3 stichera '
                 'of the prophet and 3 of the martyr, both Tone VIII; Glory, Both now of the forefeast by John the Monk; '
                 'the troparion of the martyr and of the forefeast (no troparion of the prophet is printed). AT COMPLINE '
                 'two Triodia of the forefeast: Triodion I (Odes III, VIII, IX; Tone II; "the Irmos whereof is chanted '
                 'twice, with 6 Troparia", two or three printed) and Triodion II (Odes V, VIII, IX; Tone VI; the irmos '
                 'printed again after Odes VIII and IX); stored in `compline` (`canon`, `canon_2`); no service of the '
                 'tool uses Compline. Matins: three canons, the forefeast\'s by Joseph in Tone IV "with 6 Troparia, '
                 'including the Irmos" and the two saints\' by Theophanes in Tone VIII "with 8"; the kontakia of both '
                 'saints after Ode III with three sessional hymns; the kontakion and ikos of the forefeast after Ode VI; '
                 'the exapostilarion of the forefeast with "the foregoing is repeated"; stichera on the Praises and an '
                 'aposticha, no Great Doxology. At Liturgy two rubric lines "of the Temple: (Theotokos or Saint)" stand '
                 'among the troparia and kontakia; the Epistle heading prints "TO TIMOTHY §292; (Tim, 2:1-10)" without '
                 'saying which epistle (pericope 292 is 2 Timothy).'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
